"""Exact certificates for limiting minimax risk under conditional TV uncertainty.

HiGHS proposes primal and dual vectors. Reconstruct only solutions that
satisfy all primal and dual inequalities exactly with identical objectives.
"""
from functools import lru_cache
from fractions import Fraction as F
import json
from itertools import combinations
from scipy.optimize import linprog
from xix.robust import channel, TABLE


def rational(x):
    return F(float(x)).limit_denominator(10**7)


def subsets(items):
    for n in range(1,len(items)+1):
        yield from combinations(items,n)


@lru_cache(None)
def center(rows):
    # TV(p,q) = max_A p(A)-q(A). Last coordinate is the common radius.
    d = len(rows[0])
    events = tuple(subsets(tuple(range(d))))
    matrix = [[-int(i in event) for i in range(d)]+[-1] for event in events]
    lower = [max(sum(p[i] for i in event) for p in rows) for event in events]
    result = linprog([0]*d+[1],A_ub=matrix,b_ub=list(map(float,[-x for x in lower])),
                     bounds=[(0,None)]*d+[(None,None)],A_eq=[[1]*d+[0]],b_eq=[1])
    if not result.success:
        raise ArithmeticError(result.message)
    q = list(map(rational,result.x[:-1]))
    dual = list(map(rational,-result.ineqlin.marginals))
    if min(q+dual)<0 or sum(q)!=1 or sum(dual)!=1:
        raise ArithmeticError('not probability vectors')
    ub = max(sum(abs(x-y) for x,y in zip(p,q,strict=True))/2 for p in rows)
    lb = sum(x*y for x,y in zip(dual,lower,strict=True))-max(
        sum(x for x,event in zip(dual,events,strict=True) if i in event) for i in range(d))
    if ub!=lb:
        raise ArithmeticError(('center gap',ub,lb))
    return ub,dict(row=list(map(str,q)),events={str(i+1):str(v) for i,v in enumerate(dual) if v})


def packing(edges,prior):
    matrix = [[int(i in edge) for i in range(4)] for edge in edges]
    result = linprog([-p for p in prior],A_ub=matrix,b_ub=[1]*len(edges))
    if not result.success:
        raise ArithmeticError(result.message)
    x = list(map(rational,result.x))
    w = list(map(rational,-result.ineqlin.marginals))
    if (min(x+w)<0 or any(sum(x[i] for i in edge)>1 for edge in edges)
        or any(sum(v for v,e in zip(w,edges,strict=True) if i in e)<prior[i] for i in range(4))
        or sum(w)!=sum(a*b for a,b in zip(prior,x,strict=True))):
        raise ArithmeticError('invalid packing certificate')
    return dict(error=str(1-sum(w)/sum(prior)),success=list(map(str,x)),
                cover={''.join(map(str,e)):str(v) for e,v in zip(edges,w,strict=True) if v})


def analyze(menu,prior,replace=F(0),flip=F(0)):
    rows,d = channel(menu,replace,flip)
    radii, proofs = {},{}
    for edge in subsets(range(4)):
        parts = {}
        for s in menu:
            laws = tuple(sorted(set(tuple(F(r[i],d) for r in rows[s]) for i in edge)))
            rad,proof = center(laws)
            parts[s] = dict(radius=str(rad),**proof)
            radii[edge] = max(radii.get(edge,F(0)),rad)
        proofs[''.join(map(str,edge))] = parts
    curve = {}
    for eps in sorted(set(radii.values())):
        edges = [e for e,r in radii.items() if r<=eps]
        curve[str(eps)] = packing(edges,prior)
    return dict(menu=list(menu),prior=prior,replace=str(replace),flip=str(flip),
                curve=curve,centers=proofs)


def run():
    full=tuple(TABLE)
    equal=(1,1,1,1)
    cases=[analyze(full,equal),analyze(('XXX','XZZ'),equal),
           analyze(full,(4,2,1,1),F(1,10),F(1,20)),
           analyze(('XXX','ZZZ'),(4,2,1,1),F(1,10),F(1,20))]
    for case in cases[:2]:
        if {k:v['error'] for k,v in case['curve'].items()} != {
                '0':'0','1/4':'1/2','3/8':'5/8','5/12':'3/4'}:
            raise ArithmeticError('analytic control')
    return cases


if __name__=='__main__':
    print(json.dumps(run(),separators=(',',':')))
