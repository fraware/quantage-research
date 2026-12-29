"""Bounds, a scalable interval policy, and a complete finite minimax decision."""
from functools import lru_cache

from phase5.twins import _branches, _count, next_capacity, triangular


def _check(n):
    if type(n) is not int or n < 1:
        raise ValueError("positive integer width required")


def weight(n):
    """Sum of least powers of two >= j, over j=1..n."""
    if not n:
        return 0
    p = 1 << (n.bit_length()-1)
    return (2*p*p+1)//3 + 2*p*(n-p)


def inverse_weight(v):
    """Last integer with weight <= v, using the affine dyadic pieces."""
    if v < 1:
        return 0
    p = 1 << ((((3*v-1)//2).bit_length()-1)//2)
    return p + (v-weight(p))//(2*p)


def bounds(n):
    """Return rigorous lower and upper depths without constructing a tree."""
    _check(n)
    depth, width = 0, 1
    while width < n:
        depth += 1
        width = next_capacity(width, depth)
    return depth, (weight(n)-1).bit_length()


def identify(n, contained):
    """Recover (minimum, maximum) with inclusive interval containment queries.

    A repeated index represents a singleton. The callback takes two zero-based
    indices and returns a Boolean. Correctness requires a promised oracle.
    """
    _check(n)

    def ask(i, j):
        outcome = contained(i, j)
        if type(outcome) is not bool:
            raise TypeError("expected a Boolean")
        return outcome

    total = weight(n)
    start, stop = 0, 1 << (total-1).bit_length()
    lo, hi = 0, n-1
    while lo < hi:
        mid = (start+stop)//2
        # The dyadic boundary cannot split a codeword at this depth.
        a = n-inverse_weight(total-mid)
        if a == lo or (a <= hi and ask(a, n-1)):
            lo, start = a, mid
        else:
            hi, stop = a-1, mid
    first = lo
    hi = n-1
    while lo < hi:
        mid = (lo+hi)//2
        if ask(first, mid):
            hi = mid
        else:
            lo = mid+1
    return first, lo


class SearchLimit(RuntimeError):
    """No conclusion can be drawn from exhaustion of the search budget."""


def exact(n, *, moves=100_000):
    """Return D(n) or raise SearchLimit. None removes the query-vector cap.

    Exhaustive twin multiplicities with no split restriction. Exponential time
    and memory in the worst case. Use bounds for very large registers.
    """
    low, high = bounds(n)
    if moves is not None and (type(moves) is not int or moves < 0):
        raise ValueError("nonnegative move cap or None required")
    if low == high:
        return low

    @lru_cache(None)
    def feasible(rows, sizes, d):
        nonlocal moves
        total = _count(rows, sizes)
        if total <= 1:
            return True
        if total > 1 << d:
            return False
        # Unlike itertools.product(range(...)), do not allocate huge pools.
        def vectors(i, prefix):
            if i == len(sizes):
                yield prefix
                return
            size = sizes[i]
            for j in range(size+1):
                x = size//2 + ((j+1)//2 if j % 2 else -j//2)
                yield from vectors(i+1, prefix+(x,))
        for selected in vectors(0, ()):
            if moves is not None:
                if not moves:
                    raise SearchLimit("unresolved depth")
                moves -= 1
            count = _count(rows, selected)
            if count in (0, total) or max(count, total-count) > 1 << (d-1):
                continue
            left, right = _branches(rows, sizes, selected)
            if feasible(*left, d-1) and feasible(*right, d-1):
                return True
        return False

    return low if feasible((1,), (n,), low) else high
