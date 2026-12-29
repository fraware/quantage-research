"""Independently recover the Bellman lower certificates via linear programming.

Floating point selects a candidate only. Acceptance uses exact rational dot
products against every componentwise and coefficient inequality.
"""
from fractions import Fraction as F
import json
import numpy as np
from scipy.optimize import linprog
from core.decision import TABLE


def solve():
    vectors = np.array([[1,1,1,1],[0,1,2,1],[2,1,2,1],[2,1,2,2],
                        [1,1,0,0],[0,0,1,1],[0,1,0,1]])
    a = np.array([4,3,4,5,1,1,0])
    b = np.array([-1,-1,0,0,0,0,1])
    summary = {}
    for i,x in enumerate(vectors):
        if a[i]+b[i]>sum(x)-max(x):
            raise ArithmeticError('base')
        summary[str(i)] = {}
        for label,table in TABLE.items():
            matrix = np.vstack((np.kron(np.eye(8,dtype=int),vectors.T),
                                -np.tile([a,a+b],8)))
            rhs = np.r_[(np.array(table)*x).flatten(),-4*a[i],-4*a[i]-2*b[i]]
            result = linprog(np.ones(56),A_ub=matrix,b_ub=rhs)
            if not result.success:
                raise ArithmeticError('no certificate')
            w = np.array([F(float(z)).limit_denominator(10000) for z in result.x],dtype=object)
            if not all(matrix@w<=rhs) or min(w)<0:
                raise ArithmeticError('invalid rational reconstruction')
            summary[str(i)][label] = [[j//7,j%7,str(v)] for j,v in enumerate(w) if v]
    return summary


if __name__=='__main__':
    print(json.dumps(solve(),separators=(',',':')))
