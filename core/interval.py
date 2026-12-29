"""Finite cross-check of Histogram.lean by enumerating signed contributions."""
from collections import defaultdict
from itertools import product
import json


def physical():
    """Enumerate two-site states exactly, storing 2m times each density matrix."""
    tests = histograms = 0
    for roots in product(range(4), repeat=4):
        q = [k*k for k in roots]
        m = sum(q)
        if not m:
            continue
        histograms += 1
        a, b = 2*roots[0]*roots[3], 2*roots[1]*roots[2]
        for x in range(-a-b, a+b+1):
            for c in range(max(0, abs(x)-b), min(a, abs(x)+b)+1):
                y = -c if x < 0 else c
                matrix = [[0]*4 for _ in range(4)]
                for i in range(4):
                    matrix[i][i] = 2*q[i]
                matrix[0][3] = matrix[3][0] = y
                matrix[1][2] = matrix[2][1] = x-y
                if sum(matrix[i][i] for i in range(4)) != 2*m:
                    raise ArithmeticError('trace')
                for i, j in [(0, 3), (1, 2)]:
                    if matrix[i][i]*matrix[j][j] < matrix[i][j]**2:
                        raise ArithmeticError(('block determinant', roots, x, c))
                if sum(matrix[i][3-i] for i in range(4)) != 2*x:
                    raise ArithmeticError(('X parity', roots, x, c))
                # Each unnormalized cat vector doubles the expectation scale.
                fidelity = max(sum(v[i]*matrix[i][j]*v[j] for i,j in product(range(4), repeat=2))
                               for v in [(1,0,0,1), (1,0,0,-1)])
                if fidelity != 2*(q[0]+q[3]+c):
                    raise ArithmeticError(('fidelity', roots, x, c))
                tests += 1
    return dict(histograms_with_multiplicity=histograms, two_site_matrices=tests)


def replay():
    """Compare support sets from all allocations with the interval and singleton law."""
    states = queries = instances = supports = exact = 0
    for n in range(1, 6):
        for caps in product(range(4), repeat=n):
            cases = defaultdict(set)
            for y in product(*(range(-b, b+1) for b in caps)):
                states += 1
                cases[sum(y)].add(abs(y[0]))
            a, *bs = caps
            b = sum(bs)
            instances += 1
            if set(cases) != set(range(-a-b, a+b+1)):
                raise ArithmeticError(('feasibility', caps))
            for x, actual in cases.items():
                supports += 1
                low = max(0, abs(x)-b)
                high = min(a, abs(x)+b)
                if actual != set(range(low, high+1)):
                    raise ArithmeticError(('attainability', caps, x))
                if (len(actual) == 1) != (a == 0 or b == 0 or abs(x) == a+b):
                    raise ArithmeticError(('uniqueness', caps, x))
                exact += len(actual) == 1
                for c in actual:
                    queries += 1
                    r = x - (-c if x < 0 else c)
                    for cap in bs:
                        r -= min(cap, max(-cap, r))
                    if r:
                        raise ArithmeticError(('allocation', caps, x, c))
    return dict(capacity_vectors=instances, signed_allocations=states,
                compatible_targets=queries, supports=supports, singleton_supports=exact, physical=physical())


if __name__ == '__main__':
    print(json.dumps(replay(), indent=2))
