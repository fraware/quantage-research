"""Reproduce the reassessment on exact synthetic binary means at fixed shot budgets."""
from fractions import Fraction as F
import json
from math import sqrt
from phase17.profiles import design


def plans():
    x = [(1,1),(5,1),(7,3)]
    y = [(1,1),(3,3),(5,5)]
    for label,pts,nums in [('original',x,[13,4,-5]),('reweighted',x,[2,1,-1]),
                           ('linear',[y[0],y[-1]],[5,-1]),('quadratic',y,[15,-10,3])]:
        yield label,[(pt,F(a,sum(nums))) for pt,a in zip(pts,nums,strict=True)]
    for label,sym in [('six',False),('seven',True)]:
        yield label,[(pt,w) for pt,w,_ in design(2,sym)]


def assess(rows,u,budget):
    total = sum(abs(w) for x,w in rows)
    bias,variance,exposures = F(-1),F(0),0
    shots = []
    for (a,b),w in rows:
        n = budget*abs(w)/total
        if n.denominator!=1:
            raise ValueError('nonintegral budget')
        mean = (1-u)**a*(1-3*u)**b
        bias+=w*mean
        variance+=w*w*(1-mean**2)/n
        exposures+=int(n)*(a+b)
        shots.append(int(n))
    if sum(shots)!=budget:
        raise ArithmeticError
    return dict(shots=shots,layer_copies=exposures,bias=float(bias),variance=float(variance),
                rmse=sqrt(bias*bias+variance))


def run():
    data = []
    for m in (1,2,4,8):
        for budget in (18480,1848000):
            results = {k:assess(rows,F(m,1000),budget) for k,rows in plans()}
            data.append(dict(per_thousand=m,budget=budget,results=results,
                             winner=min(results,key=lambda k:results[k]['rmse'])))
    return data


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
