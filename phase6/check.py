"""Reconstruct every reachable transition independently of the search routines."""
from hashlib import sha256
import json

from phase6.search import build


def count(rows, sizes):
    edges = 0
    for i, size in enumerate(sizes):
        if rows[i] & (1 << i):
            edges += size*(size+1)//2
        for j in range(i):
            if rows[i] & (1 << j):
                edges += size*sizes[j]
    return edges


def child(rows, sizes, query, answer):
    pieces = [(i, side, q if side else w-q)
              for side in (True, False) for i, (q,w) in enumerate(zip(query,sizes,strict=True))
              if (q if side else w-q)]
    groups = {}
    for i, side, size in pieces:
        neighbors = tuple(bool(rows[i] & (1 << j)) and ((side and other) == answer)
                          for j, other, _ in pieces)
        if any(neighbors):
            groups.setdefault(neighbors, []).append(size)
    # Index by the first representative of each complete neighborhood.
    reps = []
    for index,(i,side,_) in enumerate(pieces):
        if any(key[index] for key in groups) and not any(
                all(key[index] == key[p] for key in groups) for p in reps):
            reps.append(index)
    if len(reps) != len(groups):
        raise ValueError("invalid quotient")
    result = tuple(sum(1 << j for j,p in enumerate(reps) if key[p]) for key in groups)
    return result, tuple(sum(ws) for ws in groups.values())


def verify(plan, width, depth, cache):
    """Use a fresh cache per plan. Only append-only plan extensions may share it."""
    def walk(rows, sizes, h):
        key = rows, sizes, h
        if key in cache:
            return cache[key]
        m = len(rows)
        if len(sizes) != m or not m or any(type(v) is not int or v < 1 for v in sizes):
            raise ValueError("empty or malformed classes")
        for i,r in enumerate(rows):
            if not 0 < r < 1<<m or any((r>>j & 1) != (s>>i & 1) for j,s in enumerate(rows)):
                raise ValueError("invalid adjacency")
        n = count(rows,sizes)
        if not 1 <= n <= 1<<h:
            raise ValueError("impossible leaf count")
        record = [rows,sizes,h]
        if n == 1:
            result = 1,0
        else:
            q = plan[key]
            if any(type(x) is not int or not 0 <= x <= w for x,w in zip(q,sizes,strict=True)):
                raise ValueError("invalid multiplicity")
            a,b = (walk(*child(rows,sizes,q,v),h-1) for v in (True,False))
            if a[0]+b[0] != n:
                raise ValueError("edge count mismatch")
            result = n,1+max(a[1],b[1])
            record.extend((q,a[2],b[2]))
        digest = sha256(json.dumps(record,separators=(',',':')).encode()).hexdigest()
        cache[key] = (*result,digest)
        return cache[key]
    return walk((1,),(width,),depth)


def audit(limit=28):
    cache = {}
    reports = {}
    last = 1
    for h,w,plan in build(limit):
        if not w*(w+1) <= last*(last+1)+(1<<h) < (w+1)*(w+2):
            raise ValueError("wrong threshold")
        leaves, height, digest = verify(plan,w,h,cache)
        reports[h] = dict(width=w, leaves=leaves, height=height, digest=digest,
                          cumulative_states=len(cache))
        last = w
    return reports


if __name__ == "__main__":
    print(json.dumps(audit(),indent=2))
