"""Certify a phase-correlated gain counterexample using regenerated endpoint rows.

The witness is exploratory. The final state is defined by a normalized
integer vector. Only the search uses floating point eigendecomposition.
"""
from fractions import Fraction as F
import json
from math import factorial
from pathlib import Path
import sys
from phase10.robust import SCALE

RUN = Path("runs/20261225-phase-xi")
DEN = 10**16


def root(k):
    """Approximate exp(-2 pi i k/9), both coordinates within 2/DEN."""
    j = (k+4)%9-4
    x = F(-2*j,9)*F(314159265358979323846,10**20)
    # |x| < 3. Taylor error through degrees 31 and 32 below 3^32/32!.
    assert F(3**32,factorial(32)) < F(1,10**19)
    return tuple(int(DEN*sum((-1)**(t//2)*x**t/factorial(t)
                             for t in range(m,33,2))) for m in (0,1))


def prove(rows,certificate):
    record=json.loads((RUN/"stress.json").read_text())["phase_locked"]
    pattern=record["low_high"]
    if pattern != [1,1,1,1,0,0,0,0,0] or len(rows)!=9:
        raise ValueError("unexpected data")
    # JSON decimals become exact rationals prior to truncation.
    values=json.loads((RUN/"stress.json").read_text(),parse_float=F)["phase_locked"]["witness"]
    x,y=zip(*[(int(a*10**10),int(b*10**10)) for a,b in values],strict=True)
    norm=sum(a*a+b*b for a,b in zip(x,y,strict=True))
    truth=F((x[85]+x[170])**2+(y[85]+y[170])**2, 2*norm)
    if certificate["filter_bias"]>4.68e-10 or max(certificate["node_state_error"])>6e-14:
        raise ArithmeticError("uncertainty bounds changed")
    def score(node,phase):
        r,s,error=rows[node]
        if error>6e-14 or len(r)!=256 or len(s)!=256 or len(x)!=256:
            raise ValueError("row mismatch")
        a=b=0
        roots=[root(phase*k) for k in range(9)]
        for i in range(256):
            c,d=roots[i.bit_count()]
            u,v=r[i]*x[i]-s[i]*y[i],r[i]*y[i]+s[i]*x[i]
            a+=u*c-v*d
            b+=u*d+v*c
        return F(a*a+b*b,norm*SCALE**2*DEN**2)
    grid=[[score(node,k) for k in range(9)] for node in (0,8)]
    locked=sum(grid[g][k] for k,g in enumerate(pattern))/9
    randomized=sum(sum(grid[g]) for g in pattern)/81
    err=F(2,10**9)
    if truth-locked-err<=F(27,1000):
        raise ArithmeticError("counterexample rejected")
    return dict(target=float(truth),locked=float(locked),independent=float(randomized),
                score_uncertainty=float(err),bias_lower=float(truth-locked-err),
                independent_bias_upper=float(abs(truth-randomized)+err))


if __name__=="__main__":
    print(json.dumps(prove(*(json.loads(Path(p).read_text()) for p in sys.argv[1:])),indent=2))
