"""Generate distinguishing experiments from candidate histogram semantics.

Only conditional predictions. Input widths and text come from the curator.
Probe design uses a finite catalogue and deterministic splits, followed
by out-of-design checks. A match never certifies a whole implementation.
"""
import ast
import json
import math
from pathlib import Path
import re
import sys
from phase10.functional import identify
from phase11.physical import falsify, scale_test
from phase11.interpreter import Trace, maps, ERRORS


def family(n):
    z,o="0"*n,"1"*n
    x,y="0"*(n-1)+"1","1"*(n-1)+"0"
    words=[z,o,x,y,"0"*(n-2)+"11"]
    menu=[{w:1.} for w in dict.fromkeys(words)]
    menu += [{z:.5,o:.5},{z:.25,o:.25,x:.5},{x:.5,y:.5}]
    return menu


def hypotheses(p,q,n):
    z,o="0"*n,"1"*n
    a,b=p.get(z,0),p.get(o,0)
    even=sum(v for k,v in p.items() if k.count("1")%2==0)
    match=sum(math.sqrt(v*q.get(k,0)) for k,v in p.items())
    return {"endpoint mass":a+b,"first endpoint":a,"last endpoint":b,
            "endpoint imbalance":a-b,"signed parity":2*even-1,
            "even fraction":even,"odd fraction":1-even,"leakage":1-a-b,
            "half mass":(a+b)/2,"classical cat overlap":(a+b)/2+math.sqrt(a*b),
            "root cat overlap":(math.sqrt(a)+math.sqrt(b))/math.sqrt(2),
            "overlap coefficient":match,"squared overlap":match**2,
            "total variation":sum(abs(p.get(k,0)-q.get(k,0)) for k in p.keys()|q.keys())/2,
            "collision":sum(v*q.get(k,0) for k,v in p.items())}


def simulation(fn,n,args,binding):
    menu=family(n)
    pairs=[(p,menu[(i+2)%len(menu)]) for i,p in enumerate(menu)]
    if len(args)==2:
        pairs.extend([(menu[5],menu[5]),(menu[0],menu[5]),(menu[6],menu[5])])
    ref=[hypotheses(p,q,n) for p,q in pairs]
    labels=list(ref[0])[:11 if len(args)==1 else None]
    pool=set(range(len(ref)))
    survivors=None
    order=[]
    def run(i,shots):
        inputs={key:{w:v*(1 if unit=="probability" else shots) for w,v in hist.items()}
                for key,unit,hist in zip(args,binding,pairs[i])}
        return Trace().trace(fn,inputs,n,shots)
    while pool:
        # Maximize pairwise disagreement within live version spaces.
        def score(i):
            spaces=survivors.values() if survivors else [labels]
            return sum(abs(ref[i][a]-ref[i][b])>1e-8 for space in spaces
                       for a in space for b in space if a<b),-i
        i=max(pool,key=score)
        pool.remove(i)
        order.append(i)
        row=run(i,64)
        if survivors is None:
            survivors={key:labels for key in row}
        survivors={key:[h for h in hs if abs(ref[i][h]-row[key])<1e-9]
                   for key,hs in survivors.items() if key in row}
        survivors={key:hs for key,hs in survivors.items() if hs}
        if not survivors or all(len(s)==1 for s in survivors.values()):
            break
    design=order.copy()
    # Test all remaining cases and double the sample size, including previous probes.
    for i,t in [(j,64) for j in sorted(pool)]+[(j,128) for j in range(len(ref))]:
        if not survivors:
            break
        row=run(i,t)
        survivors={key:[h for h in hs if abs(ref[i][h]-row[key])<1e-9]
                   for key,hs in survivors.items() if key in row}
        survivors={key:hs for key,hs in survivors.items() if hs}
    return survivors,design,2*len(ref)


def aliases(n):
    """Same Z histogram, physical facts from two-dimensional pure states."""
    return dict(words=["0"*n,"1"*n], Z=[.5,.5],
                scenarios=[dict(relative_phase=phase,F_plus=f,x_parity=x)
                           for phase,f,x in [("0",1,1),("pi",0,-1)]],
                mixture=dict(F_plus=.5,x_parity=0))


def call_units(tree):
    """Only direct straight-line backend shot propagation, no alias assumptions."""
    findings=[]
    defs={f.name:f for f in ast.walk(tree) if isinstance(f,ast.FunctionDef)}
    for parent in ast.walk(tree):
        if not isinstance(parent,(ast.Module,ast.FunctionDef)):
            continue
        totals={}
        for stmt in parent.body:
            value=getattr(stmt,"value",None)
            if not isinstance(value,ast.AST):
                totals.clear()
                continue
            def size(e):
                if isinstance(e,ast.Constant) and type(e.value)==int and e.value>0:
                    return e.value
                return totals.get(ast.unparse(e))
            for call in ast.walk(value):
                if not isinstance(call,ast.Call) or not isinstance(call.func,ast.Name):
                    continue
                fn=defs.get(call.func.id)
                if fn is None or len(maps(fn))!=2 or len(call.args)!=3:
                    continue
                a,b,d=map(size,call.args)
                if a and b and d and (a!=d or b!=d):
                    findings.append(dict(line=call.lineno,totals=[a,b],denominator=d,
                                         question="Do both histograms use this same divisor?"))
            if isinstance(stmt,ast.Assign) and len(stmt.targets)==1:
                k=ast.unparse(stmt.targets[0])
                v=size(value)
                if isinstance(value,ast.Call) and isinstance(value.func,ast.Attribute) and value.func.attr=="get_counts":
                    runs=[e for e in ast.walk(value) if isinstance(e,ast.Call) and
                          isinstance(e.func,ast.Attribute) and e.func.attr=="run"]
                    if len(runs)==1:
                        v=next((size(x.value) for x in runs[0].keywords if x.arg=="shots"),None)
                totals[k]=v
    return findings


def reason(case):
    text,n=case["source"],case["n"]
    if not (type(n)==int and 2<=n<=16 and len(text)<=50000):
        return dict(id=case["id"],decision="outside domain")
    tree=ast.parse(text)
    result=dict(id=case["id"],decision="abstain",traces=[],calls=call_units(tree),physical=[],scale=[])
    for fn in [x for x in ast.walk(tree) if isinstance(x,ast.FunctionDef)][:20]:
        args=maps(fn)
        if len(args) not in (1,2):
            continue
        result["physical"].extend(falsify(fn,args,n))
        result["scale"].extend(scale_test(fn,args,n))
        binding=tuple("probability" if re.search("prob|dist|freq|^p$",k,re.I) else "counts" for k in args)
        for units in dict.fromkeys([binding,("counts",)*len(args),("probability",)*len(args)]):
            matches,design,tests=simulation(fn,n,args,units)
            for (line,key),labels in sorted(matches.items()):
                record=dict(function=fn.name,line=line,field=key,inputs=dict(zip(args,units)),
                            matches=labels,adaptive_probes=design,tests=tests)
                if key.startswith("return") and len(args)==1 and len(labels)==1:
                    if re.search("fidel|ghz|bell|cat_state",ast.get_source_segment(text,fn),re.I):
                        record["question"]="If this histogram is Z-only, does the contract require phase-zero cat fidelity?"
                        record["counterexample"]=aliases(n)
                        result["decision"]="conditional phase ambiguity"
                result["traces"].append(record)
    if result["scale"] or result["physical"]:
        result["decision"]="conditional numerical witness"
    if result["calls"] and result["decision"]=="abstain":
        result["decision"]="conditional normalization question"
    return result


def compare(case):
    try:
        prior=identify(case)
        old=dict(lexical=prior["lexical"],matches=prior["functional_probes"])
    except ERRORS:
        old={"unsupported":True}
    return dict(previous=old,current=reason(case))


if __name__=="__main__":
    print(json.dumps([compare(case) for case in json.loads(Path(sys.argv[1]).read_text())],
                     ensure_ascii=False,indent=2,allow_nan=False))
