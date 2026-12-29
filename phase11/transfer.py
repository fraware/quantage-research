"""Second, exploratory freeze. Interprocedural statistical probes with falsifiers.

The fragment assumes unshadowed library names and unique local definitions.
A conditional witness describes a question for review, never a defect verdict.
"""
import ast
import json
import math
from pathlib import Path
import sys
from phase11.interpreter import Trace, WIDTHS, TOTALS, ERRORS, arguments, maps, check
from phase11.reason import family, hypotheses, reason, identify


class Local(Trace):
    """Interpret a bounded acyclic subset of plain local function applications."""

    def __init__(self,defs,stack=()):
        super().__init__()
        self.defs=defs
        self.stack=stack

    def expr(self,e,env):
        if isinstance(e,ast.BinOp) and isinstance(e.op,(ast.BitAnd,ast.BitOr)):
            a,b=self.expr(e.left,env),self.expr(e.right,env)
            if isinstance(a,type({}.keys())):
                a=set(a)
            if isinstance(b,type({}.keys())):
                b=set(b)
            return a & b if isinstance(e.op,ast.BitAnd) else a | b
        if isinstance(e,ast.Call) and not e.keywords:
            f=ast.unparse(e.func)
            if f=="isinstance" and len(e.args)==2:
                kind={"dict":dict,"int":int,"str":str,"bool":bool,"float":float}[ast.unparse(e.args[1])]
                return isinstance(self.expr(e.args[0],env),kind)
            if isinstance(e.func,ast.Attribute) and e.func.attr in {"union","intersection"}:
                a=self.expr(e.func.value,env)
                check(isinstance(a,set))
                b,=e.args
                b=self.expr(b,env)
                return a.union(b) if e.func.attr=="union" else a.intersection(b)
            if f in self.defs:
                check(f not in self.stack and len(self.stack)<4)
                fn=self.defs[f]
                check(not fn.args.kwonlyargs and not fn.args.vararg and not fn.args.kwarg)
                params=arguments(fn)
                if f.startswith("self."):
                    check(params[0]=="self")
                    params=params[1:]
                local=dict(zip(params,[self.expr(x,env) for x in e.args],strict=True))
                other=Local(self.defs,(*self.stack,f))
                other.fuel=self.fuel
                check(other.block(fn.body,local))
                self.fuel=other.fuel
                return next(value for (_,k),value in other.values.items() if k=="return")
        return super().expr(e,env)


def catalogue(n):
    z,o="0"*n,"1"*n
    x="0"*(n-1)+"1"
    base=family(n)
    pairs=[(p,base[(i+2)%len(base)]) for i,p in enumerate(base)]
    # Include probability laws where B² and overlap by minima separate.
    for p,q in [({z:.5,o:.5},{z:.75,o:.25}),({z:.875,o:.125},{z:.125,o:.875}),
                ({z:.5,x:.25,o:.25},{z:.25,x:.625,o:.125}),({z:.5,o:.5},{z:.5,o:.5})]:
        pairs.extend([(p,q),(q,p)])
    return pairs


def simulate(fn,defs,n,args,units):
    trace=[]
    pairs=catalogue(n)
    for a,b in [(64,64),(128,128),(64,128)]:
        for i,(p,q) in enumerate(pairs):
            inputs={k:{w:(int(t*v) if u=="counts" else v) for w,v in law.items()}
                    for k,u,t,law in zip(args,units,(a,b),(p,q))}
            raw=Local(defs).trace(fn,inputs,n,a)
            out={k:v for (_,k),v in raw.items() if k.startswith("return")}
            if not out:
                return []
            ref=hypotheses(p,q,n)
            if len(args)==1:
                ref={k:ref[k] for k in list(ref)[:11]}
                ref["accepted endpoint shots"]=a*ref["endpoint mass"]
            else:
                ref["intersection mass"]=sum(min(v,q.get(k,0)) for k,v in p.items())
                ref["Hellinger distance"]=math.sqrt(max(0.,1.-ref["overlap coefficient"]))
                ref["squared Hellinger distance"]=1-ref["overlap coefficient"]
            trace.append((out,ref,a,b,i))
    rows=[]
    for field in sorted(set.intersection(*(set(x[0]) for x in trace))):
        def match(items):
            return [k for k in trace[0][1] if all(abs(row[field]-ref[k])<1e-8 for row,ref,*_ in items)]
        equal=match(trace[:2*len(pairs)])
        if not equal:
            continue
        all_tests=match(trace)
        result=dict(function=fn.name,line=fn.lineno,field=field,inputs=dict(zip(args,units)),
                    equal=equal,all_tests=all_tests,tests=len(trace))
        if not all_tests:
            for row,ref,a,b,i in trace:
                if all(abs(row[field]-ref[k])>1e-8 for k in equal):
                    result["conditional_scale_failure"]=dict(totals=[a,b],p=pairs[i][0],q=pairs[i][1],
                                                            value=row[field],reference=ref[equal[0]])
                    break
        if len(args)==2 and len(equal)==1:
            k=equal[0]
            options=["squared overlap","overlap coefficient","intersection mass"]
            alternatives=[h for h in options if h!=k]
            def margin(t):
                ref=t[1]
                return min(abs(ref[k]-ref[h]) for h in alternatives)
            row,ref,a,b,i=max(trace[:len(pairs)],key=margin)
            result["distinguish"]=dict(p=pairs[i][0],q=pairs[i][1],value=row[field],
                                        alternatives={h:ref[h] for h in alternatives})
        rows.append(result)
    return rows


def analyze(case):
    n=case["n"]
    check(2<=n<=16 and len(case["source"])<=50000)
    tree=ast.parse(case["source"])
    defs={}
    for s in tree.body:
        if isinstance(s,ast.FunctionDef):
            defs[s.name]=s
        elif isinstance(s,ast.ClassDef):
            defs.update({"self."+f.name:f for f in s.body if isinstance(f,ast.FunctionDef)})
    results=[]
    for fn in list(defs.values())[:24]:
        args=maps(fn)
        if len(args) not in (1,2):
            continue
        for units in [("counts",)*len(args),("probability",)*len(args)]:
            results.extend(simulate(fn,defs,n,args,units))
    return dict(id=case["id"],outputs=results)


def baseline(case):
    old=identify(dict(case,target=None))
    return dict(id=case["id"],lexical=old["lexical"],matches=old["functional_probes"])


def report(case):
    return dict(prior=baseline(case),first=reason(case),second=analyze(case))


if __name__=="__main__":
    print(json.dumps([report(c) for c in json.loads(Path(sys.argv[1]).read_text())],indent=2,
                     ensure_ascii=False,allow_nan=False))
