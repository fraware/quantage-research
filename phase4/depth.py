"""Worst-case paired decision depth for positive singleton/pair conjunctions."""
from collections import Counter
from functools import lru_cache
import json

from phase4.adaptive import compare


def count(n):
    return n*(n+1)//2


@lru_cache(None)
def excluded(n, depth):
    """Necessary capacity on both children plus recursion on the positive child.

    Any query with m ones retains the full problem on m sites after a yes.
    Ignoring further constraints on the no branch only weakens the bound.
    """
    if count(n) > 1 << depth:
        return True
    if n <= 1:
        return False
    return all(count(n)-count(m) > 1 << (depth-1) or excluded(m, depth-1)
               for m in range(n+1))


def depths():
    result = {}
    for n in range(1, 13):
        hist = Counter()
        for support in range(1, 1 << n):
            if support.bit_count() > 2:
                continue

            def value(x):
                return int(x & support == support)

            report = compare(n, value, value, 16, promised=True)
            if report["status"] != "conditional" or report["evidence"] != support:
                raise AssertionError((n, support, report))
            trace = report["trace"]
            # Independent readout using site lists instead of mask containment.
            possible = []
            for i in range(n):
                for j in range(i, n):
                    if all(((x >> i) & (x >> j) & 1) == a == b for x, a, b in trace):
                        possible.append((1 << i) | (1 << j))
            if possible != [support] or report["calls"] != 2*len(trace):
                raise AssertionError((n, support, possible))
            hist[len(trace)] += 1
        worst = max(hist)
        if sum(hist.values()) != count(n) or (worst and not excluded(n, worst-1)):
            raise AssertionError(f"unclosed depth at {n}")
        result[n] = dict(optimum=worst, equal_paths=dict(sorted(hist.items())))
    return result


if __name__ == "__main__":
    print(json.dumps(depths(), indent=2))
