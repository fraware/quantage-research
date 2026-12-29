"""Sharp full Z histogram plus X parity bounds. Exact rational outer rounding."""
from fractions import Fraction as F
from math import isqrt
import json


def root_bounds(x, scale=10**14):
    y = isqrt(x.numerator*scale**2//x.denominator)
    low = F(y,scale)
    return low, low if low**2==x else F(y+1,scale)


def full_z(populations, parity):
    """Population statements only. Frequencies need simultaneous intervals first."""
    if type(parity) not in (int,F) or abs(parity)>1:
        raise ValueError('invalid parity')
    if not isinstance(populations,dict) or not populations:
        raise ValueError('empty distribution')
    n = len(next(iter(populations)))
    if n<2 or any(type(k)!=str or len(k)!=n or set(k)-{'0','1'} or
                  type(v) not in (int,F) or v<0 for k,v in populations.items()):
        raise ValueError('invalid word or mass')
    if sum(populations.values())!=1:
        raise ValueError('unnormalized distribution')
    zero,one = '0'*n,'1'*n
    p = F(populations.get(zero,0)+populations.get(one,0))
    def cap(key):
        other = key.translate(str.maketrans('01','10'))
        return root_bounds(F(4*populations.get(key,0)*populations.get(other,0)))
    a,b = cap(zero)
    for k in populations:
        if k[0]=='0' and k!=zero:
            l,u = cap(k)
            a+=l
            b+=u
    if b<abs(parity):
        raise ValueError('incompatible populations and parity')
    if a<abs(parity):
        raise ArithmeticError('increase square root precision before certifying feasibility')
    endpoint = cap(zero)[1]
    leakage = b-endpoint
    r = abs(parity)
    return max(p,2*p+r-1,p+r-leakage)/2,min(2*p,1+r,p+endpoint,p+r+leakage)/2


def run():
    # Identical extreme mass and parity, distinct nonconstant-word support.
    z = {'000':F(2,5),'111':F(2,5),'001':F(1,5)}
    y = dict(z,**{'001':F(1,10),'110':F(1,10)})
    narrow, wide = [full_z(hist,F(3,10)) for hist in (z,y)]
    if narrow!=(F(11,20),)*2 or wide!=(F(9,20),F(13,20)):
        raise ValueError('fixture')
    try:
        full_z(z,1)
    except ValueError:
        return dict(unpaired=narrow,paired=wide,infeasible='rejected')
    raise ValueError('missed impossibility')


if __name__=='__main__':
    print(json.dumps(run(),default=str,indent=2))
