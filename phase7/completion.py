"""Sufficient terminal tests for residual graphs in the phase VI search."""
from collections import Counter
import json
from phase6.check import child, count
from phase6.search import build


def rounded(n):
    return 1 << (n-1).bit_length() if n else 0


def cone(r, s, t, d):
    """Sufficient for a looped universal hub over K(r-1,s-1) plus t leaves."""
    capacity = 1 << d
    if r*s+t > capacity:
        return False
    for a,b in ((r,s),(s,r)):
        q = capacity // (b + (b-1).bit_length())
        if b*rounded(a) <= capacity or (q and a <= q-q.bit_count()+1):
            return True
    return False


def terminal(rows, sizes, d):
    """Recognize bipartite exteriors with zero or one universal loop.

    Input is a reduced phase VI quotient. A failed test is inconclusive.
    """
    loops = [i for i,r in enumerate(rows) if r >> i & 1]
    if len(loops) == 1 and len(rows) <= 2:
        i = loops[0]
        if (sizes[i] <= 4 and rows[i] == (1 << len(rows))-1
                and count(rows,sizes) <= 1 << d):
            return 'small_clique'
    if loops and (len(loops) != 1 or sizes[loops[0]] != 1 or
                  rows[loops[0]] != (1 << len(rows))-1):
        return None
    h = int(bool(loops))
    free = set(range(len(rows))) - set(loops)
    colors = {}
    sides = [[], []]
    for root in sorted(free):
        if root in colors:
            continue
        colors[root] = 0
        stack = [root]
        while stack:
            i = stack.pop()
            neighbors = [j for j in free if rows[i] >> j & 1]
            if not neighbors:
                continue  # private pendants
            sides[colors[i]].append(i)
            for j in neighbors:
                if j not in colors:
                    colors[j] = 1-colors[i]
                    stack.append(j)
                elif colors[j] == colors[i]:
                    return None
    if count(rows,sizes) > 1 << d:
        return None
    for a,b in (sides,sides[::-1]):
        def load(i):
            return h + sum(sizes[j] for j in b if rows[i] >> j & 1)
        n = h + sum(sizes[i] for i in a)
        m = h + sum(sizes[j] for j in b)
        if h and cone(n,m,sum(sizes)-n-m+1,d):
            return 'cone'
        if min(h*rounded(m)+sum(sizes[i]*rounded(load(i)) for i in a),
               m*rounded(n)) <= 1 << d:
            return 'cone' if h else 'bipartite'
    return None


def audit(limit=20):
    """Replay the actual search prefixes, then prune certified subtrees."""
    for depth,n,plan in build(limit):
        if depth < 5:
            continue
        # floor(13/25 log2 n), computed in integers
        level = ((n**13).bit_length()-1)//25
        first = plan[(1,),(n,),depth]
        frontier = [child((1,),(n,),first,False)]
        d = depth-1
        for _ in range(level):
            frontier = [child(r,w,plan[r,w,d],answer)
                        for r,w in frontier for answer in (True,False)]
            d -= 1
        counts = Counter()
        cache = {}

        def finish(r,w,k):
            key = r,w,k
            if key in cache:
                return cache[key]
            total = count(r,w)
            if not 1 <= total <= 1 << k:
                raise ValueError(key)
            kind = terminal(r,w,k)
            if kind:
                counts[kind] += 1
                counts["largest"] = max(total,counts["largest"])
                answer = 0
            else:
                q = plan[key]
                if not all(0 <= x <= y for x,y in zip(q,w,strict=True)):
                    raise ValueError(q)
                counts["cuts"] += 1
                answer = 1 + max(finish(*child(r,w,q,s),k-1) for s in (True,False))
            cache[key] = answer
            return answer

        heights = [finish(r,w,d) for r,w in frontier]
        yield dict(depth=depth,width=n,first=first[0],prefix=level,paths=len(heights),
                   immediate=heights.count(0),remaining=d,max_extra=max(heights),**counts)


if __name__ == "__main__":
    print(json.dumps(list(audit()),indent=2))
