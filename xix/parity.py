"""Reproduce the marginal readout bounds and verify six channels exactly."""
from fractions import Fraction
for fp, fn, widths in [(28,151,[3,5,6]), (54,4,[3,17,18])]:
    for n in widths:
        tv = max(Fraction(0), (1 - n*Fraction(fp+fn,1000))/2)
        print(n, float(tv), float((1-tv)/2))

from fractions import Fraction as F
from itertools import product
from math import prod

def verify(pairs):
    rates = [(F(a,10), F(b,10)) for a,b in pairs]
    n = len(rates)
    words = list(product(range(2),repeat=n))
    s = list(map(sum,rates))
    S = sum(s)
    def kernel(x,y):
        changed = [i for i in range(n) if x[i] != y[i]]
        if S <= 1:
            if not changed:
                return 1 - sum(row[bit] for row,bit in zip(rates,x))
            return rates[changed[0]][x[changed[0]]] if len(changed)==1 else F(0)
        def term(i):
            def factor(j):
                if j == i:
                    return rates[i][1-y[i]]/s[i]
                e = rates[j][x[j]]*(S-1)/(S-s[j])
                return e if x[j]!=y[j] else 1-e
            return s[i]/S*prod(factor(j) for j in range(n))
        return sum(term(i) for i in range(n) if s[i])
    signed = [F(0)]*len(words)
    for x in words:
        row = [kernel(x,y) for y in words]
        assert min(row)>=0 and sum(row)==1
        for i in range(n):
            assert sum(p for p,y in zip(row,words) if x[i]!=y[i]) == rates[i][x[i]]
        for k,p in enumerate(row):
            signed[k] += (-1)**sum(x)*p
    assert sum(map(abs,signed))/2**(n+1)==max(0,1-S)/2

for rates in [[(0,0),(0,0)],[(1,2),(0,1),(3,1)],[(0,0),(6,4)],
              [(2,4),(1,3)],[(7,2),(0,0),(2,2)],[(9,1),(0,10)]]:
    verify(rates)
