"""Enumerate labelled residuals with a fixed set of surviving singleton sites."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
import json
from phase7.completion import terminal


def audit(n):
    edges = [1 << i for i in range(n)] + [(1 << i)+(1 << j)
                                          for i,j in combinations(range(n),2)]
    masks = [sum(1 << i for i,e in enumerate(edges) if e & q == e)
             for q in range(1 << n)]

    @lru_cache(None)
    def fits(live,d):
        if live.bit_count() <= 1:
            return True
        if live.bit_count() > 1 << d:
            return False
        for mask in masks:
            a = live & mask
            if a and a != live and fits(a,d-1) and fits(live ^ a,d-1):
                return True
        return False

    counts = Counter()
    for a in range(n+1):
        loops = (1 << a)-1
        mandatory = sum(1 << i for i,e in enumerate(edges) if e & loops)
        free = [i for i,e in enumerate(edges) if e & loops == 0 and i >= n]
        for bits in range(1 << len(free)):
            live = mandatory | sum(1 << i for j,i in enumerate(free) if bits >> j & 1)
            if not live:
                continue
            counts['tested'] += 1
            rows = [0]*n
            for i,e in enumerate(edges):
                if live >> i & 1:
                    for j in range(n):
                        if e >> j & 1:
                            rows[j] |= e ^ (1 << j) if i >= n else e
            groups = Counter(r for r in rows if r)
            reps = [rows.index(r) for r in groups]
            quotient = tuple(sum(((r >> v) & 1) << j for j,v in enumerate(reps))
                             for r in groups)
            d = (live.bit_count()-1).bit_length()
            kind = terminal(quotient,tuple(groups.values()),d)
            if kind:
                counts[kind] += 1
                if not fits(live,d):
                    raise AssertionError((n,a,bits,kind))
    return counts


if __name__ == "__main__":
    print(json.dumps({n:audit(n) for n in range(1,7)},indent=2))
