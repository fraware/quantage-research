"""Reconstruct disputed predicates independently of the extractor."""
from fractions import Fraction as F
import json
from itertools import product
from math import cos, sin, pi


def concurrence(a,b):
    # Apply Ry to each plus state, CX, then local Rz (determinant magnitude invariant).
    def pair(x):
        return cos(x/2)-sin(x/2),cos(x/2)+sin(x/2)
    u,v=pair(a)
    w,z=pair(b)
    aa,ab,ba,bb=u*w/2,u*z/2,v*z/2,v*w/2
    return 2*abs(aa*bb-ab*ba)


def audit():
    # Matrix amplitudes are read from the hand-checked circuit fragments.
    grid=[k*pi/8 for k in range(-16,17)]
    for a,b in product(grid,repeat=2):
        if abs(concurrence(a,b)-abs(cos(a)*sin(b)))>1e-12:
            raise ArithmeticError('angle map')
    rows = []
    for n in range(2,9):
        # G07. Two output words with equal positive amplitudes. Keep first two wires.
        words=['0'*n,'1'*n]
        fidelity=sum(F(1,4) for x,y in product(words,repeat=2) if x[2:]==y[2:])
        # H05. Unnormalized plus product. Use an explicit permutation then H update.
        amplitudes=[1]*(2**n)
        for k in range(n-1):
            t=1<<(k+1)
            tmp=[amplitudes[i^t] if i&(1<<k) else amplitudes[i] for i in range(2**n)]
            amplitudes=[tmp[i & ~t]+(-1 if i&t else 1)*tmp[i|t] for i in range(2**n)]
        support=[i for i,c in enumerate(amplitudes) if c]
        if support!=[0,1] or amplitudes[0]!=amplitudes[1] or fidelity!=(1 if n==2 else F(1,2)):
            raise ArithmeticError('state reconstruction')
        rows.append(dict(width=n,H05_support=support,G07_pair_fidelity=str(fidelity)))
    return dict(angle_tests=len(grid)**2,zero=concurrence(0,0),maximal=round(concurrence(0,pi/2),12),
                circuits=rows)


if __name__=='__main__':
    print(json.dumps(audit(),indent=2))
