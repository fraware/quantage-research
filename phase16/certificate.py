"""Fixed-point 5 MHz reference and readout bounds for the chosen schedule."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import accumulate
import json
from pathlib import Path
from phase10.robust import SCALE, sqrt_upper, inner
from phase11.filter_kernel import _cos, _second, S, Q, LOG2
from phase11.filter_certificate import propagate
from phase16.search import N, READ_START, CUT


def weight(j,m):
    y=LOG2*80000*j*j//(128*m*m)
    r=S
    for i in range(42,0,-1):
        r=S-y*r//(S*i)
    for _ in range(7):
        r=r*r//S
    return r


@lru_cache(maxsize=2)
def prefix(m):
    cosine=[_cos(j,m) for j in range(m)]
    w=[(j,weight(j,m)) for j in range(1,m//2) if 80000*j*j<96*m*m]
    k=[(S*S+2*sum(v*cosine[j*t%m] for j,v in w))//(m*S) for t in range(m)]
    return list(accumulate(k+k,initial=0))


def samples(prep,i):
    file='prep.json' if prep else 'read.json'
    data=json.loads(Path(__file__).with_name(file).read_text(),parse_float=F)['commands']
    m=N+272*(i+1)
    p=prefix(m)
    width,start,size=(20,0,60) if prep else (80,READ_START,48)
    if len(data)!=size or (prep and data[0][1]):
        raise ValueError('schedule')
    blocks=[]
    for j,cmd in enumerate(data):
        value=cmd[i]*10**6
        if value.denominator!=1 or not F(8,25)<=cmd[0]<=F(251,20) or abs(cmd[1])>60:
            raise ValueError('limits')
        blocks.append((m-136-start-j*width+1,value.numerator))
    return [sum(v*(p[t+b]-p[t+b-width]) for b,v in blocks)*(Q//10**6)//S
            for t in range(N)]+[0]


def spline(y,reverse=False):
    if reverse:
        y=y[::-1]
    s=_second(y)
    if (s[1]!=y[0]-2*y[1]+y[2] or s[-2]!=y[-3]-2*y[-2]+y[-1]
            or s[0]!=2*s[1]-s[2] or s[-1]!=2*s[-2]-s[-3]):
        raise ArithmeticError('endpoint')
    for t in range(2,N-1):
        if abs(s[t-1]+4*s[t]+s[t+1]-6*(y[t-1]-2*y[t]+y[t+1]))>6:
            raise ArithmeticError('residual')
    return [(6*y[i],6*(y[i+1]-y[i])-2*s[i]-s[i+1],3*s[i],s[i+1]-s[i])
            for i in range(N)]


def area(y,early):
    coeff=spline(y)
    intervals=coeff[:CUT] if early else coeff[CUT:]
    n=len(intervals)
    return F(sum(12*abs(x)+6*abs(y)+4*abs(z)+3*abs(w)
                 for x,y,z,w in intervals),12*6000*Q)+F(8*n,1000*Q)


def certify():
    a,d=samples(True,0),samples(True,1)
    b,f=samples(False,0),samples(False,1)
    prep=list(zip(spline(a),spline(d),strict=True))[:CUT]
    read=list(zip(spline(b,True),spline(f,True),strict=True))[:N-CUT]
    x,y,e=propagate(4,prep)
    score=F((x[85]+x[170])**2+(y[85]+y[170])**2,2*SCALE**2)
    tol=e*(2+e)+F(12*8*CUT,1000*Q)
    r=propagate(4,read)
    op=sqrt_upper(inner(r,r))+r[2]*(2+r[2])+F(12*8*(N-CUT),1000*Q)

    def left(u):
        return u[:READ_START]+[0]*(len(u)-READ_START)
    def right(u):
        return [0]*READ_START+u[READ_START:]

    first=4*(2*area(right(a),True)+area(left(b),True)+area(right(b),True))+8*area(f,True)
    last=4*(area(left(a),False)+area(right(a),False)+2*area(left(b),False))+8*area(d,False)
    bias=op+first+last
    scale=10**12
    floor=lambda x: int(x*scale//1)
    ceil=lambda x: -floor(-x)
    return dict(scale=scale,reference=[floor(score-tol),ceil(score+tol)],
                read_error_upper=ceil(op),prefix_error_upper=ceil(first),
                suffix_error_upper=ceil(last),bias_upper=ceil(bias),
                nominal_zero_lower=floor(score-tol-bias))


if __name__=='__main__':
    print(json.dumps(certify(),indent=2))
