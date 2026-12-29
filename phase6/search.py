"""Find compressed capacity witnesses. Failure is inconclusive."""
from functools import lru_cache
from itertools import combinations, product
from math import isqrt
from phase5.twins import _branches, _count, next_capacity


def inverse(v, degree, loop):
    """Greatest x with degree*x + loop*T(x) <= v. Caller handles constant rows."""
    if v < 0:
        return -1
    if loop:
        b = 2*degree+1
        return (isqrt(b*b+8*v)-b)//2
    return v//degree if degree else v+1


def moves(rows, sizes, total, cap):
    """Prefer a simple split. Enumerate only in a narrow band near half."""
    idx = range(len(rows))
    free = [i for i in idx if sizes[i] > 1]
    lo, hi = max(1, total-cap), min(cap, total-1)
    for k in range(min(2, len(free))+1):
        pool = []
        for parts in combinations(free, k):
            for fixed in product(*((0,) if i in parts else (0, sizes[i]) for i in idx)):
                base = _count(rows, fixed)
                if base > hi:
                    continue
                if k == 0:
                    if lo <= base:
                        pool.append((abs(total-2*base), fixed))
                    continue
                i = parts[-1]
                deg = sum(w for j,w in enumerate(fixed) if rows[i]>>j&1)
                diag = rows[i]>>i&1
                if k == 2:
                    j = parts[0]
                    other = sum(w for a,w in enumerate(fixed) if rows[j]>>a&1)
                    loop = rows[j]>>j&1
                    cross = rows[j]>>i&1
                for x in range(1, sizes[parts[0]]) if k==2 else (0,):
                    start = base + (x*other + loop*x*(x+1)//2 if k==2 else 0)
                    d = deg + (cross*x if k==2 else 0)
                    if start > hi:
                        break
                    if not d and not diag:
                        continue
                    pivot = inverse(total//2-start,d,diag)
                    for y in (pivot, pivot+1):
                        if 0 < y < sizes[i]:
                            value = start + y*d + diag*y*(y+1)//2
                            if lo <= value <= hi:
                                q = list(fixed)
                                if k==2:
                                    q[parts[0]]=x
                                q[i]=y
                                pool.append((abs(total-2*value),tuple(q)))
        for _,q in sorted(pool):
            yield q


def build(limit):
    plan = {}
    @lru_cache(None)
    def visit(rows, sizes, depth):
        n = _count(rows, sizes)
        if n <= 1:
            return True
        if n > 1<<depth:
            return False
        for q in moves(rows,sizes,n,1<<(depth-1)):
            a,b = _branches(rows,sizes,q)
            if visit(*a,depth-1) and visit(*b,depth-1):
                plan[rows,sizes,depth] = q
                return True
        return False

    w = 1
    for h in range(1,limit+1):
        w = next_capacity(w,h)
        if not visit((1,), (w,), h):
            raise RuntimeError(f"unresolved depth {h}")
        yield h,w,plan
