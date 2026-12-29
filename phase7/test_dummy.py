"""Cross-checks without symmetry reduction or the one-extra-question theorem."""
from functools import lru_cache
from itertools import combinations, product
import unittest

from phase7.dummy import CASES, audit, classify, height, instance, optimal_test


@lru_cache(None)
def brute(edges, fixed):
    """Minimax on four labels with no capacity pruning."""
    if len(edges) == 1:
        return 0
    best = len(edges)
    for mask in range(16):
        if fixed is not None and not (mask >> fixed & 1):
            continue
        yes = frozenset((i, j) for i, j in edges if (mask >> i) & (mask >> j) & 1)
        if yes and yes != edges:
            best = min(best, 1 + max(brute(yes, fixed), brute(edges - yes, fixed)))
    return best


def mass(case, sizes):
    _, _, diag, joins = case
    x, *parts = sizes
    value = x * (x + 1) // 2 + x * sum(parts)
    value += sum(n * (n - 1) // 2 for n, flag in zip(parts, diag) if flag)
    return value + sum(i * j for (i, j), flag in zip(combinations(parts, 2), joins) if flag)


@lru_cache(None)
def chain(case, sizes, h):
    """Check the affirmative chain by integer group counts alone."""
    m = mass(case, sizes)
    if m == 1:
        return True
    if h == 0:
        return False
    half = 1 << (h - 1)
    for sub in product(*(range(n + 1) for n in sizes)):
        t = mass(case, sub)
        if 0 < t < m and max(t, m - t) <= half and chain(case, sub, h - 1):
            return True
    return False


class DummyTest(unittest.TestCase):
    def test_all_graphs_four_labels(self):
        universe = tuple(combinations(range(4), 2))
        for bits in range(1, 64):
            edges = frozenset(e for i, e in enumerate(universe) if bits >> i & 1)
            for d in range(4):
                self.assertEqual(classify(edges, d), (brute(edges, None), brute(edges, d)))
                tree = optimal_test(edges, d)
                if tree is not None:
                    self.assertEqual(height(edges, tree, d), brute(edges, d))

    def test_separations(self):
        rows = audit()
        self.assertEqual([r['supports'] for r in rows], [31, 61, 121, 124, 247, 64, 64, 64])
        for case, row in zip(CASES, rows, strict=True):
            sizes = (case[0], *case[1])
            self.assertEqual(mass(case, sizes), row['supports'])
            self.assertFalse(chain(case, sizes, row['classical']))
            self.assertEqual(classify(*instance(case)), (row['classical'], row['protected']))

    def test_unrestricted_balance_insufficient(self):
        edges, d = instance((8, (4, 5, 0), (0, 0, 0), (1, 0, 0)))
        self.assertEqual(len(edges), 128)
        self.assertEqual(classify(edges, d), (8, 8))

    def test_illegal(self):
        with self.assertRaises(ValueError):
            optimal_test([])
        with self.assertRaises(ValueError):
            optimal_test([(2, 1)])
        for tree in [(), (3,), (7,), (5, 5)]:
            with self.assertRaises(ValueError):
                height([(0, 1), (0, 2)], tree, 2)
