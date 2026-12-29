"""Independent finite checks of the cat reduction and the sampling certificate."""
from collections import Counter
import json
from itertools import product
from math import comb


def replay():
    endpoints = points = 0
    for m in range(1,21):
        # Enumerate four populations, independently of the inverse formula.
        achievable = {}
        for p in range(m+1):
            for ep, op in product(range(2*p+1),range(2*(m-p)+1)):
                x = ep+op-m
                achievable.setdefault((p,x),set()).add(max(ep,2*p-ep))
        for (p,x), actual in achievable.items():
            low,high = max(p,2*p+abs(x)-m),min(2*p,m+abs(x))
            if actual != set(range(low,high+1)):
                raise ArithmeticError((m,p,x))
            for f in actual:
                ep = f if x>=0 else 2*p-f
                op = m+x-ep
                if min(ep,2*p-ep,op,2*(m-p)-op)<0:
                    raise ArithmeticError('realization')
            points += len(actual)
            endpoints += 2
        if len(achievable)!=(m+1)*(2*m+1):
            raise ArithmeticError('missing parameters')
    checks = 0
    for n,m in product(range(1,17),range(1,9)):
        for a in range(m+1):
            masses = Counter()
            for k in range(n+1):
                masses[abs(m*k-n*a)] += comb(n,k)*a**k*(m-a)**(n-k)
            total = sum(masses.values())
            if total != m**n:
                raise ArithmeticError('mass')
            for d in range(n*m+1):
                tail = sum(v for t,v in masses.items() if t>d)
                if 4*d*d*tail > total*n*m*m:
                    raise ArithmeticError('tail')
                checks += 1
    return dict(endpoints=endpoints,attainable=points,marginal_tests=checks)


if __name__=='__main__':
    print(json.dumps(replay(),indent=2))
