"""Conservative parity gate for two reference ensembles and one science block.

Counts are never sufficient evidence of transfer. Callers must justify the
bounds on the conditional means and the missing-shot treatment separately.
"""
from fractions import Fraction as F
import json


def gate(blocks, radius, transfer):
    """Bound the probability of a wrong non-abstaining decision by 0.01.

    Use a single predeclared analysis of fixed-size blocks (even, odd,
    science), each represented by (even outcomes, total attempts).
    """
    if len(blocks)!=3 or not (isinstance(radius,F) and isinstance(transfer,F)
                              and 0<radius<1 and 0<=transfer<=1):
        raise ValueError('invalid design')
    values=[]
    for hits,total in blocks:
        if type(hits)!=int or type(total)!=int or not 0<=hits<=total or total<=0:
            raise ValueError('invalid counts')
        if 2*total*radius**2 < 7:
            return 'insufficient'
        values.append(F(hits,total))
    e,o,y=values
    width=2*radius+transfer
    d=(e+o)/2
    if e-d <= 2*width:
        return 'unresolved'
    if abs(y-e)<=width:
        return 'positive GHZ'
    if abs(y-d)<=width:
        return 'mixture'
    return 'outside model'


def controls():
    r,t=F(1,20),F(1,50)
    n=1400
    results={}
    for name,e,o,y,count in [('cat',1200,200,1180,n),('dephased',1200,200,708,n),
                             ('overlap',910,490,850,n),('alien',1200,200,60,n),
                             ('short',1200,200,1180,n-1)]:
        results[name]=gate([(e,count),(o,count),(y,count)],r,t)
    if list(results.values())!=['positive GHZ','mixture','unresolved','outside model','insufficient']:
        raise ArithmeticError('branch coverage')
    return dict(synthetic_only=True,radius=str(r),transfer=str(t),attempts_per_block=n,tests=results)


if __name__=='__main__':
    print(json.dumps(controls(),indent=2))
