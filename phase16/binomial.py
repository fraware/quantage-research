"""Exact integer envelope for joint Bernoulli counts in the ideal 5 MHz design."""
from math import comb
from fractions import Fraction as F
import json
from pathlib import Path

N,M=92,38
SCALE=10**9
P,Q=532689,841588


def weights(n,a,b):
    return [comb(n,j)*a**j*(b-a)**(n-j) for j in range(n+1)]


def reject(x,y):
    # S - .485 R >= .1875, with a tie in favor of the alternative.
    return 2000*M*x >= 970*N*y+375*N*M


def assess(science,reference):
    from phase15.physical import frequency,require
    s,n=frequency(science)
    r,m=frequency(reference)
    require((n,m)==(N,M),'fixed shot counts')
    return 'alternative' if reject(int(n*s),int(m*r)) else 'null'


def corner(i,alt):
    lo=800+2*i
    hi=lo+2
    a=Q*lo if alt else P*hi+(10**6-P)*100
    b=hi if alt else lo
    xs=weights(N,a,SCALE)
    ys=weights(M,b,1000)
    total=0
    for y,mass in enumerate(ys):
        total+=mass*sum(v for x,v in enumerate(xs) if reject(x,y)!=alt)
    return total


def replay():
    raw=json.loads(Path(__file__).with_name('bridge.json').read_text())['rows'][0]
    if not (F(raw['P'])<=F(P,10**6) and F(raw['Q'])>=F(Q,10**6)
            and F(raw['drift'])==F(raw['gain'])==0):
        raise ValueError('design prerequisites')
    denominator=SCALE**N*1000**M
    report=dict(science=N,reference=M,boxes=100)
    for alt in (False,True):
        tails=[corner(i,alt) for i in range(100)]
        worst=max(tails)
        if 20*worst>=denominator:
            raise ArithmeticError('risk exceeds bound')
        report['alternative' if alt else 'null']=dict(box=tails.index(worst),
            upper_ppb=(10**9*worst+denominator-1)//denominator)
    return report


if __name__=='__main__':
    print(json.dumps(replay(),indent=2))
