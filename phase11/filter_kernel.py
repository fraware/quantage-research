"""Fixed-point Gaussian filter for the readout certificate. See FILTER.md."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import accumulate

from phase11.filter_native import DURATION, IDLE, N, RISE, UNIT

Q = 10**12
S = 10**40
SAMPLE_ERROR = F(2, Q)


def _atan_recip(n):
    return sum(F((-1)**i, (2*i+1)*n**(2*i+1)) for i in range(40))


PI = int(S * (16*_atan_recip(5) - 4*_atan_recip(239)))
LOG2 = int(S * sum(F(2, (2*i+1)*3**(2*i+1)) for i in range(50)))


def _cos(j, m):
    x = 2*PI*min(j, m-j)//m
    r = S
    for i in range(34, 0, -1):
        r = S - x*x*r//(S*S*(2*i)*(2*i-1))
    return r


def _weight(j, m):
    y = (LOG2*31250*j*j)//(128*m*m)
    r = S
    for i in range(42, 0, -1):
        r = S - y*r//(S*i)
    for _ in range(7):
        r = r*r//S
    return r


@lru_cache(maxsize=2)
def _prefix(m):
    """Prefix of two kernel periods. Truncation below 2^-96 is analytic."""
    cos = [_cos(j, m) for j in range(m)]
    weights = [(j, _weight(j, m)) for j in range(1, m//2)
               if 31250*j*j < 96*m*m]
    k = [(S*S + 2*sum(w*cos[j*lag % m] for j,w in weights))//(m*S)
         for lag in range(m)]
    return list(accumulate(k+k, initial=0))


def samples(reverse):
    """Rounded amplitude and detuning in 10^-12 rad/us with a terminal zero."""
    if len(reverse) != 54 or not all(type(a) is int and type(d) is int and
                                    0 < a <= 12550000000 and abs(d) <= 48000000000
                                    for a,d in reverse):
        raise ValueError("invalid command")
    if (N, RISE, IDLE, DURATION, UNIT) != (4852, 85, 352, 80, 10**9):
        raise ValueError("unexpected filter parameters")
    result = []
    for i in range(2):
        m = N + 2*RISE*(1+i)
        p = _prefix(m)
        blocks = [(m-RISE-IDLE-j*DURATION+1, cmd[i])
                  for j,cmd in enumerate(reversed(reverse))]
        result.append([sum(value*(p[t+b]-p[t+b-DURATION]) for b,value in blocks)
                       * (Q//UNIT)//S for t in range(N)] + [0])
    return list(zip(*result, strict=True))


def _second(values):
    """Integer second derivatives at knots. Verify the residual explicitly."""
    d = [0]+[l-2*m+r for l,m,r in zip(values, values[1:], values[2:])]+[0]
    s = d
    for _ in range(60):
        inner = [(6*x-l-r)//4 for x,l,r in zip(d[2:-2],s[1:],s[3:])]
        s = [0,d[1],*inner,d[-2],0]
    if any(abs(s[i-1]+4*s[i]+s[i+1]-6*d[i]) > 6 for i in range(2,N-1)):
        raise ArithmeticError("spline residual too large")
    s[0],s[-1] = 2*s[1]-s[2],2*s[-2]-s[-3]
    return s


def cubic(reverse):
    """Reverse-time cubics on each nanosecond interval. Denominator 6Q."""
    result = []
    for values in zip(*samples(reverse)):
        s = _second(values)
        result.append([(6*values[i], 6*(values[i-1]-values[i])-2*s[i]-s[i-1],
                        3*s[i], s[i-1]-s[i]) for i in range(N,0,-1)])
    return list(zip(*result, strict=True))
