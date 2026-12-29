"""A small experimentally specified falsifier. Inputs are exact dyadic counts."""
import re
from phase11.interpreter import Trace


def records(n):
    zero,one="0"*n,"1"*n
    size=1<<n
    words=[format(i,f"0{n}b") for i in range(size)]
    for label,sign in [("cat+",1),("cat-",-1),("mixture",0)]:
        yield label,{zero:.5,one:.5},{w:(1+sign*(-1)**w.count("1"))/size
                                      for w in words if 1+sign*(-1)**w.count("1")},(1+sign)/2
    for m in range(1,n):
        z={a*m+b*(n-m):.25 for a in "01" for b in "01"}
        x={w:4/size for w in words if w[:m].count("1")%2==w[m:].count("1")%2==0}
        yield f"cat+({m}) tensor cat+({n-m})",z,x,.5


def falsify(fn,args,n):
    if len(args)!=2 or n>9:
        return []
    out=[]
    z=[a for a in args if re.search(r"(^z|_z|countsZ)",a,re.I)]
    x=[a for a in args if re.search(r"(^x|_x|countsX)",a,re.I)]
    if len(z)!=1 or len(x)!=1 or z==x:
        return []
    for label,p,q,truth in records(n):
        shots=1<<(n+2)
        inputs={k:{w:int(v*shots) for w,v in dist.items()} for k,dist in [(z[0],p),(x[0],q)]}
        for (line,key),result in Trace().trace(fn,inputs,n,shots).items():
            if key.startswith("return") and 0<=result<=1 and result>truth+1e-8:
                out.append(dict(function=fn.name,line=line,field=key,Z=z[0],X=x[0],
                                state=label,shots=shots,score=result,fixed_fidelity=truth,
                                question="Is this output claimed as a lower bound for phase-zero fidelity?"))
    return out


def scale_test(fn,args,n):
    if len(args)!=2:
        return []
    word="0"*n
    def trial(a,b):
        return Trace().trace(fn,{args[0]:{word:a},args[1]:{word:b}},n,b)
    equal=trial(64,64)
    doubled=trial(128,64)
    return [dict(function=fn.name,line=line,field=k,word=word,totals=[128,64],shots=64,
                 score=doubled[line,k],equal_score=value,
                 question="Are distinct totals legal for the two inputs to a normalized overlap?")
            for (line,k),value in equal.items() if k.startswith("return") and
            abs(value-1)<1e-9 and doubled.get((line,k),0)>1+1e-9]
