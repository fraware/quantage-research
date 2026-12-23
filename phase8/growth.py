"""Audit the local inequalities in the growing-clique and six-site proofs."""
from collections import Counter
import json
from math import isqrt


def mass(a, b):
    """Count surviving singletons and pairs in R(a,b)."""
    return a*(a+1)//2+a*b


def require(condition):
    if not condition:
        raise ArithmeticError("completion bound failed")


def step(a, b, h):
    """Return a sufficient cut and the remaining R children needing induction."""
    if min(a,b,h) < 0 or mass(a,b)+3*a*h > 1 << h:
        raise ValueError("outside reserve criterion")
    if mass(a,b) <= 1:
        return "leaf", None, ()
    half = 1 << (h-1)
    if 2*mass(a,0) <= half:
        y = max(0,b-half//a)
        require(a*(b-y) <= half)
        kind,cut = "rectangle",(a,y)
        children = ((a,y),) if y else ()
    else:
        offset = 1+2*b+6*(h-1)
        x = min(a,(isqrt(offset**2+8*half)-offset)//2)
        require(0 <= x <= a)
        kind,cut = "clique",(x,b)
        children = ((x,b),(a-x,b+x))
    for r,s in children:
        require(mass(r,s)+3*r*(h-1) <= half)
    return kind,cut,children


def six(h):
    """Verify the padded construction and all impossible root sizes at depth h."""
    if h < 5:
        raise ValueError("R(6,b) has at least 21 targets")
    p = 1 << h
    b = (p-23)//6
    y = p//8-3
    d = p//4
    m = b-y
    s = m+1
    leaves = min(y,d-5*s)
    require(0 <= leaves <= y <= b)
    require(6*s <= d and mass(4,y) == 2*d-2)
    yes = 5*s+leaves
    no = 2*(y-leaves+1)+4+m+leaves
    require(yes+no+mass(4,y) == mass(6,b) and max(yes,no) <= d)
    assigned = min(leaves,d//2-2*s)
    require(0 <= assigned <= leaves)
    require(max(2*s+assigned,3*s+leaves-assigned) <= d//2)
    maximum = (p-21)//6
    require(maximum == b+int(h%2 == 0))
    if maximum != b:
        require(mass(6,maximum) == p-1)
        for x in range(1,7):
            for target in (p//2-1,p//2):
                k,rem = divmod(target-mass(x,0),x)
                require(rem or not 0 <= k <= maximum)
    return b


def audit():
    """Check all admissible a and extreme b at modest depths, then large integers."""
    calls = Counter()
    for h in range(1,29):
        for a in range(1,isqrt(2 << h)+1):
            b = ((1 << h)-mass(a,0)-3*a*h)//a
            if b < 0:
                break
            for n in {0,b,b//2}:
                calls[step(a,n,h)[0]] += 1
    for h in range(5,4097):
        six(h)
    return dict(local_cuts=calls,six_depths=[5,4096])


if __name__ == "__main__":
    print(json.dumps(audit(),sort_keys=True))
