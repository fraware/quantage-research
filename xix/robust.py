"""Finite four-copy decisions under preparation replacement and common flips.

Rows have a common integer denominator. Optimize nominally and then evaluate
the selected policy against independent conditional TV balls at each node.
"""
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations_with_replacement, combinations
import json
from core.decision import TABLE


def channel(settings, replace, flip):
    """Replace with D before measurement, then complement all bits together."""
    if not settings or not (0 <= replace <= 1 and 0 <= flip <= 1):
        raise ValueError('invalid channel')
    a,b = replace.as_integer_ratio()
    c,d = flip.as_integer_ratio()
    den = 8*b*d
    def transform(row):
        return [(b-a)*r+a*row[3] for r in row]
    table = {}
    for s in settings:
        raw = list(map(transform,TABLE[s]))
        table[s] = [tuple((d-c)*x+c*y for x,y in zip(r,t,strict=True))
                    for r,t in zip(raw,reversed(raw),strict=True)]
        if list(map(sum,zip(*table[s]))) != [den]*4:
            raise ArithmeticError('invalid row')
    return table,den


def adverse(weights, costs, budget):
    """Move mass from cheapest entries to one cost maximizer."""
    maximum = max(costs)
    result = sum(w*v for w,v in zip(weights,costs,strict=True))
    for v,w in sorted(zip(costs,weights,strict=True)):
        moved = min(w,budget)
        result += moved*(maximum-v)
        budget -= moved
    return result


def solve(menu, prior, replace=F(0), flip=F(0), radius=F(1,256), h=4):
    if len(prior)!=4 or min(prior)<=0 or not 0<=radius<=1 or h<1:
        raise ValueError('invalid experiment')
    rows,d = channel(menu,replace,flip)
    scale = radius.denominator
    drift = d*radius.numerator

    def post(p,setting):
        return [tuple(x*y for x,y in zip(p,r,strict=True)) for r in rows[setting]]

    @lru_cache(None)
    def best(p,left):
        if not left:
            return sum(p)-max(p),p.index(max(p))
        return min((sum(best(q,left-1)[0] for q in post(p,s)),s) for s in rows)

    @lru_cache(None)
    def fixed(p,seq):
        if not seq:
            return sum(p)-max(p)
        return sum(fixed(q,seq[1:]) for q in post(p,seq[0]))

    @lru_cache(None)
    def replay(p,left):
        _,decision = best(p,left)
        if not left:
            return tuple(int(i!=decision) for i in range(4))
        # Include every branch, even those null for every nominal hypothesis.
        children = [replay(q,left-1) for q in post(p,decision)]
        return tuple(adverse([r[i]*scale for r in rows[decision]],
                             [v[i] for v in children],drift) for i in range(4))

    a,s = best(prior,h)
    f,seq = min((fixed(prior,t),t) for t in combinations_with_replacement(rows,h))
    unit = sum(prior)*d**h
    nominal,static = F(a,unit),F(f,unit)
    worst = F(sum(p*v for p,v in zip(prior,replay(prior,h))),unit*scale**h)
    if not nominal<=static or not nominal<=worst<=min(1,nominal+1-(1-radius)**h):
        raise ArithmeticError('nominal or coupling check failed')
    gap = min(max(F(sum(abs(r[i]-r[j]) for r in rows[s]),2*d) for s in menu)
              for i,j in combinations(range(4),2))
    return dict(menu=list(menu),prior=prior,replace=str(replace),flip=str(flip),h=h,
                nominal=str(nominal),first=s,fixed=str(static),schedule=seq,
                radius=str(radius),worst_for_selected=str(worst),
                advantage_certified=worst<static,consistency_threshold=str(gap/2))


def run():
    full=tuple(TABLE)
    pair=('XXX','XZZ')
    equal=(1,1,1,1)
    skew=(4,2,1,1)
    cases=[solve(full,equal),solve(pair,equal),solve(full,skew),
           solve(full,skew,F(1,10),F(1,20)),solve(pair,skew,F(1,10),F(1,20)),
           solve(('XXX','ZZZ'),skew,F(1,10),F(1,20)),
           solve(('ZZZ',),skew,F(1,10),F(1,20)),solve(pair,equal,radius=F(1,16))]
    if cases[0]['nominal']!='63/1024' or cases[0]['fixed']!='27/256':
        raise ArithmeticError('ideal control')
    return cases


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
