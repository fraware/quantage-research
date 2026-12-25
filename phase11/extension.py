"""One extra Pauli basis after Z, validated against every local product option.

Enumerations are intentionally small. Construct the binary stabilizer by
backward propagation, then solve the diagonal consistency equations over F2.
"""
from itertools import product
import json
from pathlib import Path
from phase11.circuits import visible, diagnose

SRC=Path(__file__).parent


def parity(x):
    return x.bit_count() & 1


def solve(equations):
    """Eliminate rows by highest bit and choose zero for every free bit."""
    pivot={}
    for mask,value in equations:
        while mask:
            i=mask.bit_length()-1
            if i not in pivot:
                pivot[i]=mask,value
                break
            prev,bit=pivot[i]
            mask,value=mask^prev,value^bit
        if not mask and value:
            return None
    d=0
    for i,(mask,value) in sorted(pivot.items()):
        d|=(parity(mask&d)^value)<<i
    return d


def completion(n,gates):
    if not 2<=n<=6:
        raise ValueError("enumeration budget")
    group=[(x,z) for x,z in product(range(1<<n),repeat=2) if visible(gates,x,z)[0]]
    if len(group)!=1<<n:
        raise ArithmeticError("invalid stabilizer")
    support=dict(group)
    d=solve((x&y,parity(z&y)) for x,z in support.items() for y in support)
    successes=[]
    for basis in product("XYZ",repeat=n):
        mx,my,mz=[sum(1<<i for i,b in enumerate(basis) if b==axis) for axis in "XYZ"]
        obtained={x for x,z in group if not ((x&mz)|(z&mx)|((x^z)&my))}
        if len(obtained)==len(support):
            successes.append("".join(basis))
    extra=None if d is None else "".join("Y" if (d>>i)&1 else "X" for i in range(n))
    if (extra is None)!= (not successes) or (extra and extra not in successes):
        raise ArithmeticError("diagonal criterion disagrees with enumeration")
    return dict(n=n,extra=extra,already_complete=len(support)==1,
                successful_bases=len(successes),total_bases=3**n,
                nontrivial_syndromes_invisible_in_Z=len(support)-1)


def report():
    out={}
    for name in ("fresh","gates"):
        for case in json.loads((SRC/(name+".json")).read_text()):
            for j,item in enumerate(diagnose(case)["cases"]):
                out[case["id"]+"_"+str(j)]=completion(case["n"],item["gates"])
    for n in range(2,7):
        path=[("h",i) for i in range(n)]+[("cz",i,i+1) for i in range(n-1)]
        out["path_"+str(n)]=completion(n,path)
        out["phased_"+str(n)]=completion(n,[("h",0)]+[("cx",0,i) for i in range(1,n)]+[("s",0)])
    return out


if __name__=="__main__":
    print(json.dumps(report(),indent=2))
