"""Archived sign test via random phase per shot, including calibrated flips."""
from fractions import Fraction as F
from math import ceil

import numpy as np

from phase10.campaign import RUN
from phase10.robust import SCALE

TRUNC = 2**50
# Upper bound on the Euclidean error between normalized input vectors.
INPUT_ERROR = F(92,TRUNC)


def _values(psi, rows):
    """Integer contractions against the normalized truncated state."""
    if not np.isfinite(psi).all():
        raise ValueError("invalid input state")
    x = [int(float(z.real)*TRUNC) for z in psi]
    y = [int(float(z.imag)*TRUNC) for z in psi]
    norm2 = sum(t*t for t in x+y)
    if not TRUNC**2//4 <= norm2 <= 4*TRUNC**2:
        raise ValueError("input norm outside bounds")
    target = F((x[85]+x[170])**2 + (y[85]+y[170])**2, 2*norm2)
    values = []
    for r,s,_ in rows:
        a,b = [0]*9,[0]*9
        for i in range(256):
            a[i.bit_count()] += r[i]*x[i]-s[i]*y[i]
            b[i.bit_count()] += r[i]*y[i]+s[i]*x[i]
        values.append(F(sum(t*t for t in a+b), norm2*SCALE**2))
    return target,values


def _range(psi, rows, intervals, filter_bias):
    target,values = _values(psi,rows)
    lo,hi = F(1),F(0)
    for _,prop,rem,basis in intervals:
        coeff = [sum(x*y for x,y in zip(values,b,strict=True)) for b in basis]
        error = prop + rem + filter_bias + INPUT_ERROR
        lo,hi = min(lo,min(coeff)-error), max(hi,max(coeff)+error)
    return target,max(F(0),lo),min(F(1),hi)


def _budget(gap, upper, calibrated):
    """Freedman bound for a one-sided sign mistake, log(20) < 3."""
    if calibrated:
        v0 = F(99*95**2+5**2, 100*94**2)
        v1 = F(5*95**2+95*5**2, 100*94**2)
        span = F(95,94)**7*F(100,94)
    else:
        v0,v1,span = F(1),F(0),F(1)
    # Mean conditional second moment summed across two arms.
    variance = upper*v0**8 + (2-upper)*v1*v0**7
    m = ceil(6*(variance + span*gap/3)/(48*gap**2))
    return dict(range=float(span), second_moment_pair_upper=float(variance),
                shots_per_selection=m,total_shots=96*m)


def report(rows,intervals,filter_bias):
    """Two arm contrast for 48 frozen pairs. Includes repeated selections."""
    with np.load(RUN / "amplitudes.npz",allow_pickle=False) as archive:
        states = archive["state"][2,:,:,0,:2].reshape(48,2,256)
    means = []
    for arm in range(2):
        data = [_range(psi,rows,intervals,filter_bias) for psi in states[:,arm]]
        means.append([sum(x)/48 for x in zip(*data)])
    (s,sl,sh),(p,pl,ph) = means
    gap = sl-ph
    if gap <= 0 or p-s+2*INPUT_ERROR >= 0:
        raise ArithmeticError("sign unresolved")
    return dict(contrast_upper=float(p-s+2*INPUT_ERROR),
                signed=[float(sl),float(sh)], periodic=[float(pl),float(ph)],
                conditional_mean_contrast=[float(pl-sh),float(-gap)],
                ideal=_budget(gap,sh+ph,False),
                corrected=_budget(gap,sh+ph,True))
