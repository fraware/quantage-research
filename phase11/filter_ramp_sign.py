"""Contract row interpolants before squaring to certify archived ramp signs."""
from fractions import Fraction as F
from itertools import product
from math import lcm, isqrt

import numpy as np

from phase10.campaign import RUN
from phase10.robust import SCALE, bernstein, mult, sqrt_upper
from phase11.filter_sign import INPUT_ERROR, TRUNC, _budget


def _transform(k):
    """Integer-scaled Bernstein map on products of univariate basis functions."""
    matrix = []
    for j in range(k-1):
        p = []
        for i in range(k):
            term = [F(1)]
            for a in range(k):
                if a != i:
                    term = mult(term,[F(j-a,i-a),F(1,i-a)])
            p.append(term)
        matrix.extend(zip(*(bernstein(mult(x,y)) for x,y in product(p,p))))
    den = lcm(*(x.denominator for row in matrix for x in row))
    return np.array([[int(x*den) for x in row] for row in matrix],dtype=object),den


def _bounds(psi, rows, transform, epsilon, filter_bias):
    """Bound the interpolated squared sector amplitudes with exact integers."""
    if not np.isfinite(psi).all():
        raise ValueError("invalid input state")
    x = [int(float(z.real)*TRUNC) for z in psi]
    y = [int(float(z.imag)*TRUNC) for z in psi]
    norm2 = sum(t*t for t in x+y)
    if not TRUNC**2//4 <= norm2 <= 4*TRUNC**2:
        raise ValueError("input norm outside bounds")
    data = []
    for r,s,_ in rows:
        a,b = [0]*9,[0]*9
        for i in range(256):
            a[i.bit_count()] += r[i]*x[i]-s[i]*y[i]
            b[i.bit_count()] += r[i]*y[i]+s[i]*x[i]
        data.append(a+b)
    # Node order is (start,stop). Regroup the two starts and the two stops.
    sectors = np.array(data,dtype=object)
    gram = sectors @ sectors.T
    matrix,den = transform
    k = isqrt(matrix.shape[1])
    pairs = gram.reshape(k,k,k,k).transpose(0,2,1,3).reshape(k*k,k*k)
    net = matrix @ pairs @ matrix.T
    divisor = norm2*SCALE**2*den**2
    hi,lo = F(net.max(),divisor),F(net.min(),divisor)
    cost = 2*sqrt_upper(hi)*epsilon + epsilon**2 + INPUT_ERROR + filter_bias
    return max(F(0),lo-cost),min(F(1),hi+cost)


def report(rows,basis,lens,filter_bias):
    """Per-shot endpoint freedom, using a telescoping row remainder."""
    k = len(basis)+1
    max_error = max(row[2] for row in rows)
    costs = []
    for (_,mx,lx),(_,my,ly) in product(basis,basis):
        rx,ry = mx*(lens[0]/2)**k,my*(lens[1]/2)**k
        costs.append(min(rx+lx*ry,ry+ly*rx) + lx*ly*max_error)
    epsilon = max(costs)
    transform = _transform(k)
    with np.load(RUN / "amplitudes.npz",allow_pickle=False) as archive:
        states = archive["state"][2,:,:,0,:2].reshape(48,2,256)
    means = []
    for arm in range(2):
        data = [_bounds(psi,rows,transform,epsilon,filter_bias) for psi in states[:,arm]]
        means.append([sum(x)/48 for x in zip(*data)])
    (sl,sh),(pl,ph) = means
    gap = sl-ph
    if gap <= 0:
        raise ArithmeticError("ramp sign unresolved")
    return dict(row_remainder=float(epsilon),
                signed=[float(sl),float(sh)], periodic=[float(pl),float(ph)],
                conditional_mean_contrast=[float(pl-sh),float(-gap)],
                ideal=_budget(gap,sh+ph,False),
                corrected=_budget(gap,sh+ph,True))
