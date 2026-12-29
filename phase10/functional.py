"""Exploratory numeric lowering of aggregate expressions over ideal binary records.

This is a closed arithmetic interpreter. No calls to functions in input
files. Bounded program size, data domains and evaluation fuel. Results
describe conditional probes, not universal program equivalence.
"""
import ast
import json
from pathlib import Path
import sys
import numpy as np
from phase10.discover import analyze,name
from phase10.infer import examine

WIDTH = {"n","nq","num_qubits","n_qubits","nqubits","num_qubit","num_bits","num_bits_measured","qubit_count","num_wires","num_nodes"}
TOTAL = {"total","n_shots","shots","num_shots","total_shots","shot_count","nshots","num_samples","samples_count","tot"}


class Table:
    def __init__(self,n,probs,total):
        self.n,self.probs,self.total = n,probs,total
        self.fuel = 50000

    def expr(self,e,env):
        self.fuel -= 1
        if self.fuel<0:
            raise ValueError("budget")
        def get(a):
            return self.expr(a,env)
        if isinstance(e,ast.Name):
            if e.id in env:
                return env[e.id]
            if e.id.lower() in WIDTH:
                return self.n
            if e.id.lower() in TOTAL:
                return self.total
        if isinstance(e,ast.Constant) and type(e.value) in (str,int,float):
            if isinstance(e.value,str) and len(e.value)<=128:
                return e.value
            if not isinstance(e.value,str) and abs(e.value)<=1e10:
                return e.value
        if isinstance(e,ast.UnaryOp) and isinstance(e.op,ast.USub):
            return -get(e.operand)
        if isinstance(e,ast.BinOp):
            x,y=get(e.left),get(e.right)
            if isinstance(x,str) or isinstance(y,str):
                if isinstance(e.op,ast.Mult):
                    s,k=(x,y) if isinstance(x,str) else (y,x)
                    if isinstance(k,int) and 0<=k<=128 and len(s)*k<=128:
                        return s*k
                if isinstance(e.op,ast.Add) and len(x)+len(y)<=128:
                    return x+y
                raise ValueError("string operation")
            if max(abs(x),abs(y))>1e10:
                raise ValueError("operand")
            if isinstance(e.op,ast.Add):
                return x+y
            if isinstance(e.op,ast.Sub):
                return x-y
            if isinstance(e.op,ast.Mult):
                return x*y
            if isinstance(e.op,ast.Div):
                return x/y
            if isinstance(e.op,ast.Mod):
                return x%y
            if isinstance(e.op,ast.BitAnd):
                return x&y
            if isinstance(e.op,ast.LShift) and 0<=y<=12:
                return x<<y
            if isinstance(e.op,ast.Pow) and 0<=y<=12:
                return x**y
        if isinstance(e,ast.Compare) and len(e.ops)==1:
            a,b=get(e.left),get(e.comparators[0])
            if isinstance(e.ops[0],ast.Eq):
                return a==b
            if isinstance(e.ops[0],ast.NotEq):
                return a!=b
        if isinstance(e,ast.IfExp):
            return get(e.body if get(e.test) else e.orelse)
        if isinstance(e,ast.Subscript):
            return self.lookup(e.value,get(e.slice))
        if isinstance(e,ast.Call) and not e.keywords:
            op=name(e.func)
            if isinstance(e.func,ast.Attribute):
                obj=e.func.value
                if op=="get" and len(e.args) in (1,2):
                    return self.lookup(obj,get(e.args[0]))
                if op=="count" and len(e.args)==1:
                    return get(obj).count(get(e.args[0]))
                if op=="replace" and len(e.args)==2 and [get(x) for x in e.args]==[" ",""]:
                    return get(obj).replace(" ","")
                if op=="bit_count" and not e.args:
                    return get(obj).bit_count()
            if op in ("int","float","abs","round","len") and len(e.args)==1:
                return {"int":int,"float":float,"abs":abs,"round":round,"len":len}[op](get(e.args[0]))
            if op=="sum" and len(e.args)==1:
                arg=e.args[0]
                if isinstance(arg,ast.Call) and isinstance(arg.func,ast.Attribute) and arg.func.attr=="values":
                    return self.factor(arg.func.value)
                if isinstance(arg,(ast.GeneratorExp,ast.ListComp)) and len(arg.generators)==1:
                    g=arg.generators[0]
                    if isinstance(g.iter,ast.Call) and isinstance(g.iter.func,ast.Attribute) and g.iter.func.attr=="items":
                        first,second=g.target.elts
                        scale=self.factor(g.iter.func.value)
                        result=0
                        for word,p in self.probs.items():
                            local={**env,first.id:word,second.id:p*scale}
                            if all(self.expr(cond,local) for cond in g.ifs):
                                result+=self.expr(arg.elt,local)
                        return result
        raise ValueError("unsupported")

    def factor(self,obj):
        return 1 if any(s in name(obj).lower() for s in ("prob","dist","freq")) or name(obj)=="p" else self.total

    def lookup(self,obj,key):
        if type(key) is int and 0<=key<2**self.n:
            key=format(key,f"0{self.n}b")
        if type(key)!=str or len(key)!=self.n or set(key)-set("01"):
            raise ValueError("key")
        return self.factor(obj)*self.probs.get(key,0.)

    def expressions(self,tree):
        out={}
        for block in ast.walk(tree):
            body=getattr(block,"body",None)
            if not isinstance(body,list):
                continue
            env={}
            for stmt in body:
                if isinstance(stmt,ast.Assign) and len(stmt.targets)==1 and isinstance(stmt.targets[0],ast.Name):
                    key=stmt.targets[0].id
                elif isinstance(stmt,ast.Return):
                    key="return"
                else:
                    if not isinstance(stmt,ast.Expr):
                        env.clear()
                    continue
                try:
                    value=self.expr(stmt.value,env)
                    env[key]=value
                    if type(value) in (float,int) and abs(value)<1e10:
                        out[(stmt.lineno,key)]=value
                except (ValueError,TypeError,ArithmeticError,AttributeError,RecursionError):
                    env.pop(key,None)
        return out


def identify(case):
    result=examine(case)
    n=case["n"]
    result["functional_probes"]=[]
    if not 2<=n<=12 or len(case["source"])>50000:
        return result
    tree=ast.parse(case["source"])
    # All words for small widths, deterministic representatives otherwise.
    idx=sorted({0,2**n-1,*range(min(2**n,64))})
    labels=[format(i,f"0{n}b") for i in idx]
    probes=[{label:1.} for label in labels]
    probes.extend([{labels[0]:.5,labels[-1]:.5},{labels[0]:.25,labels[1]:.5,labels[-1]:.25}])
    rows=[Table(n,p,t).expressions(tree) for t in (64,128) for p in probes]
    mass=np.array([p.get(labels[0],0)+p.get(labels[-1],0) for p in probes]*2)
    par=np.array([sum(v*(-1)**k.count("1") for k,v in p.items()) for p in probes]*2)
    patterns={"endpoint mass":mass,"signed parity":par,"even fraction":(1+par)/2,
              "odd fraction":(1-par)/2,"first endpoint":np.array([p.get(labels[0],0) for p in probes]*2),
              "last endpoint":np.array([p.get(labels[-1],0) for p in probes]*2)}
    for key in sorted(set.intersection(*(set(r) for r in rows))):
        y=np.array([r[key] for r in rows])
        for kind,ref in patterns.items():
            if np.allclose(y,ref,rtol=0,atol=1e-10):
                result["functional_probes"].append(dict(line=key[0],field=key[1],matches=kind,tests=len(y)))
    return result


if __name__=="__main__":
    print(json.dumps([identify(c) for c in json.loads(Path(sys.argv[1]).read_text())],indent=2))
