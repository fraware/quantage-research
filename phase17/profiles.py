"""Exact retrospective design for quadratic extrapolation along a layer contrast."""
from fractions import Fraction as F
from itertools import combinations
import json

# mean scale, signed contrast, numerator of interpolation weight / 48
SEVEN = ((1,0,90),(3,2,-30),(3,-2,-30),(5,2,2),(5,-2,2),(5,4,7),(5,-4,7))
SIX = ((1,0,90),(3,2,-30),(3,-2,-30),(5,2,4),(5,4,6),(5,-4,8))


def design(layers, symmetric=False):
    """Return unique positive odd profiles, signed weights and allocation units."""
    if type(layers)!=int or layers<1:
        raise ValueError('positive layer count required')
    h = layers//2
    v = [1]*h+[0]*(layers%2)+[-1]*h
    rows = {}
    for s,t,w in SEVEN if symmetric else SIX:
        x = tuple(s+t*z for z in v)
        rows[x] = rows.get(x,0)+w
    return [(x,F(w,48),abs(w)) for x,w in rows.items()]


def extrapolate(rows, estimates):
    """Compute an exact weighted mean of supplied per-profile estimates."""
    if set(estimates)!={x for x,w,n in rows}:
        raise ValueError('incomplete or unexpected profiles')
    return sum(w*F(estimates[x]) for x,w,n in rows)


def replay():
    checks = 0
    for layers in range(1,33):
        for symmetric in (False,True):
            rows = design(layers,symmetric)
            if sum(n for x,w,n in rows)!=168 or sum(w for x,w,n in rows)!=1:
                raise ArithmeticError('normalization')
            for x,w,n in rows:
                if not all(t>0 and t%2 for t in x) or not layers<=sum(x)<=5*layers:
                    raise ArithmeticError('invalid scale')
            for i in range(layers):
                for j in range(i,layers+1):
                    values = {x:x[i]*(x[j] if j<layers else 1) for x,w,n in rows}
                    if extrapolate(rows,values)!=0:
                        raise ArithmeticError('nonzero moment')
                    checks+=1
    # Distinct signed contrasts allowed at mean five under odd positive scales.
    pairs = [-a*b for a,b in combinations((-4,-2,2,4),2) if a*b<0]
    if F(40,3) in pairs:
        raise ArithmeticError('two-point obstruction')
    original = [((1,1),F(13,12)),((5,1),F(1,3)),((7,3),F(-5,12))]
    leakage = [sum(w*x[j] for x,w in original) for j in (0,1)]
    if leakage!=[F(-1,6),F(1,6)]:
        raise ArithmeticError('baseline')
    # Synthetic gate-local depolarization, fixed state, observable initially +1.
    trials = []
    for scale in [1,2,4,8]:
        def signal(x):
            return F(1000-scale,1000)**x[0]*F(1000-3*scale,1000)**x[1]
        trial = dict(scale=scale, original=float(sum(w*signal(x) for x,w in original)-1))
        trial['uniform_quadratic'] = float(sum(F(w,8)*signal((s,s)) for s,w in [(1,15),(3,-10),(5,3)])-1)
        for name,sym in [('six',False),('seven',True)]:
            rows = design(2,sym)
            trial[name] = float(extrapolate(rows,{x:signal(x) for x,w,n in rows})-1)
        trials.append(trial)
    return dict(moment_checks=checks,original_linear_response=leakage,
                absolute_weight=F(7,2),two_point_variances=sorted(set(pairs)),
                six=design(2),seven=design(2,True),synthetic_bias=trials)


if __name__=='__main__':
    print(json.dumps(replay(),default=str,indent=2))
