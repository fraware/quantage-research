"""Numerical LP independent of the proposed attaining channel, and design checks."""
from fractions import Fraction as F
import json
from pathlib import Path
from scipy.optimize import linprog
from phase15.physical import require,P,Q,ZERO
from phase15.design import decide


def distance(a,b,d):
    # Variables are S0,R0,C0,S1,R1,C1,t. Each hypothesis projects to
    # an interval at fixed response C of the true vacuum.
    A=[
        [1,0,-P,0,0,0,0],
        [0,0,0,-1,0,Q,0],
        [0,0,0,1,0,-1,0],
    ]
    limits=[(1-P)*b,0,0]
    for i,j,radius in [(1,2,d),(4,5,d),(0,3,None),(1,4,None)]:
        for sign in (-1,1):
            row=[0]*7
            row[i],row[j]=sign,-sign
            if radius is None:
                row[6]=-1
            A.append(row)
            limits.append(radius or 0)
    result=linprog([0]*6+[1],A_ub=A,b_ub=limits,
                   bounds=[(0,1),(0,1),(a,1)]*2+[(0,1)])
    require(result.success,'linear program failed')
    return result.fun


def run():
    plans=json.loads(Path(__file__).with_name('design.json').read_text())
    for item in plans:
        a,b,d=[F(item[k]) for k in ('floor','leakage','drift')]
        require(abs(distance(a,b,d)-F(item['margin']['distance']))<1e-10,'distance')
        n,m=item['science'],item['reference']
        require(decide({ZERO:n},{ZERO:m},a,b,d)=='alternative','high')
        require(decide({'1'*8:n},{ZERO:m},a,b,d)=='null','low')
        try:
            decide({ZERO:n+1},{ZERO:m},a,b,d)
        except ValueError:
            pass
        else:
            raise AssertionError('optional extension accepted')
    require(distance(.8,.1,.017)<1e-10,'overlap')


if __name__=='__main__':
    run()
