"""Finite bridge for the exact R(5,b) criterion. Search failure is an error."""
from functools import lru_cache
import json

from phase5.twins import _branches
from phase6.check import child, count
from phase6.search import moves


@lru_cache(None)
def witness(rows, sizes, d):
    """Build a tree on compressed rows using the earlier candidate ordering."""
    total = count(rows,sizes)
    if total == 1:
        return ()
    if total > 1 << d:
        return None
    for q in moves(rows,sizes,total,1 << (d-1)):
        yes,no = _branches(rows,sizes,q)
        left = witness(*yes,d-1)
        if left is not None:
            right = witness(*no,d-1)
            if right is not None:
                return q,left,right
    return None


def replay(rows, sizes, d, tree):
    """Check all cuts using a separate transition implementation."""
    if tree is None:
        raise ValueError("no witness")
    if not tree:
        if count(rows,sizes) != 1:
            raise ValueError("invalid leaf")
        return 0
    q,left,right = tree
    if d <= 0 or not all(type(a) is int and 0 <= a <= b
                         for a,b in zip(q,sizes,strict=True)):
        raise ValueError("invalid cut")
    return 1+max(replay(*child(rows,sizes,q,answer),d-1,subtree)
                 for answer,subtree in ((True,left),(False,right)))


def audit():
    for h in range(5,10):
        b = ((1 << h)-15)//5 - int(h == 8)
        args = (3,1),(5,b),h
        tree = witness(*args)
        if replay(*args,tree) != h:
            raise ValueError("unexpected height")
        yield dict(h=h,b=b,first=tree[0])


if __name__ == "__main__":
    print(json.dumps(list(audit()),indent=2))
