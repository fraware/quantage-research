"""Finite lower bounds for nonempty conjunctions of all orders up to d."""
from functools import lru_cache
from itertools import combinations
from math import comb

from phase3.pair_certificate import certificate


def triple_exclusion(star):
    """Exclude 12 linear triples on 11 points with distinct unions up to 3.

    A row through at least four columns is relabelled 0, with its incident
    columns normalized to disjoint pairs of other points plus point 0.
    """
    if star not in (4, 5):
        raise ValueError("the two possible high degrees are 4 and 5")
    prefix = [1 | (3 << (2*i+1)) for i in range(star)]
    choices = [sum(1 << j for j in c) for c in combinations(range(1, 11), 3)]
    nodes = [0]*13

    def search(cols, options):
        nodes[len(cols)] += 1
        if len(cols) == 12:
            raise AssertionError(f"exclusion refuted by {cols}")
        prior = {x | y for x, y in combinations(cols+[0], 2)} | {0}
        used = prior | {a | b | c for a, b, c in combinations(cols, 3)}
        if len(used) != sum(comb(len(cols), i) for i in range(4)):
            raise AssertionError("invalid prefix")
        viable = []
        for x in options:
            if any((x & c).bit_count() > 1 for c in cols):
                continue
            new = {x | y for y in prior}
            if len(new) == len(prior) and new.isdisjoint(used):
                viable.append(x)
        for i in range(len(viable)-(12-len(cols))+1):
            search(cols+[viable[i]], viable[i+1:])

    search(prefix, choices)
    return nodes


def lower_table(limit=24):
    """Combine valid bounds. Recompute the small exclusions before using them."""
    if type(limit) is not int or not 12 <= limit <= 100:
        raise ValueError("limit must lie in 12..100")
    pair = certificate()["designs"]
    exclusions = {k: triple_exclusion(k) for k in (4, 5)}

    @lru_cache(None)
    def bound(n, d):
        if d == 1:
            return (n-1).bit_length()
        if d >= n:
            return n
        if d == 2 and n <= 12:
            return len(pair[n])
        total = sum(comb(n, k) for k in range(1, d+1))
        private = 1 + bound(n-1, d)
        nonprivate = d + bound(n-1, d-1)
        value = max((total-1).bit_length(), min(private, nonprivate),
                    bound(n-1, d), bound(n, d-1))
        if (n, d) == (12, 3):
            if private != 12 or nonprivate != 11:
                raise AssertionError("star reduction premises changed")
            return 12
        return value

    return {"star_prefix_nodes": exclusions,
            "lower": {n: [bound(n, d) for d in range(1, min(n, 6)+1)]
                      for n in range(2, limit+1)}}


if __name__ == "__main__":
    import json
    print(json.dumps(lower_table(), indent=2))
