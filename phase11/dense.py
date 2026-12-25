"""Audit inferred gate lists by direct complex state propagation, independent of Pauli transport."""
import json
from pathlib import Path
import sys
import numpy as np

I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
GATES={"h":(X+Z)/np.sqrt(2),"s":np.diag([1,1j]),"sdg":np.diag([1,-1j]),
       "x":X,"y":Y,"z":Z,"id":I}


def apply(state,matrix,axis):
    moved=np.moveaxis(state,axis,0)
    return np.moveaxis((matrix@moved.reshape(2,-1)).reshape(moved.shape),0,axis)


def propagate(n,gates):
    state=np.zeros((2,)*n,complex)
    state.flat[0]=1
    for op,q,*tail in gates:
        a=n-1-q
        if not tail:
            state=apply(state,GATES[op],a)
            continue
        b=n-1-tail[0]
        if op=="swap":
            state=state.swapaxes(a,b)
        else:
            yes=apply(state,np.diag([0,1]),a)
            state=state-yes+apply(yes,{"cx":X,"cnot":X,"cz":Z}[op],b)
    return state


def moment(v,x,z):
    w=v
    for i in range(v.ndim):
        j=2*((x>>i)&1)+((z>>i)&1)
        w=apply(w,(I,Z,X,Y)[j],v.ndim-1-i)
    return float(np.vdot(v,w).real)


def audit(n,case):
    v=propagate(n,case["gates"])
    z=[k for k in range(1,1<<n) if abs(moment(v,0,k))>.5]
    ranks=[np.linalg.matrix_rank(np.moveaxis(v,n-1-i,0).reshape(2,-1),tol=1e-10)
           for i in range(n)]
    if z!=case["nonzero_Z"] or case["pure_sites"]!=[i for i,r in enumerate(ranks) if r==1]:
        raise ArithmeticError("population or factorization mismatch")
    w=case["phase_probe"]
    out=dict(function=case["function"],width=n,ranks=list(map(int,ranks)),
             max_uniform_deviation=float(np.max(abs(abs(v)**2-2.**-n))))
    if w:
        alt=apply(v,Z,n-1-w["flip"])
        p,q=moment(v,w["x"],w["z"]),moment(alt,w["x"],w["z"])
        np.testing.assert_allclose(abs(v)**2,abs(alt)**2,atol=1e-12,rtol=0)
        np.testing.assert_allclose([abs(p),abs(p-q)],[1,2],atol=1e-11,rtol=0)
        out.update(original=p,flipped=q)
    return out


if __name__=="__main__":
    data,results=[json.loads(Path(path).read_text()) for path in sys.argv[1:]]
    print(json.dumps({row["id"]:[audit(src["n"],case) for case in row["cases"]]
                      for src,row in zip(data,results,strict=True)},indent=2))
