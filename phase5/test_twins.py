"""Small exhaustive and adversarial checks of constructive capacity witnesses."""
from itertools import combinations_with_replacement, product
import unittest

from phase5.twins import (
    _branches, _count, _moves, audit, construct, next_capacity, replay, triangular,
)


class Witnesses(unittest.TestCase):
    def test_inverse(self):
        for h in range(1, 200):
            n = next_capacity(2**h, h)
            limit = triangular(2**h) + (1 << (h - 1))
            self.assertLessEqual(triangular(n), limit)
            self.assertGreater(triangular(n+1), limit)

    def test_paths(self):
        evidence = audit(10)
        self.assertEqual([x["width"] for x in evidence.values()],
                         [1, 1, 2, 3, 4, 6, 9, 14, 21, 30, 43])
        for h, row in evidence.items():
            self.assertLessEqual(max(row["leaves"]), h)
            self.assertEqual(sum(row["leaves"].values()), triangular(row["width"]))

    def test_corruption(self):
        plan = construct({7: 14})
        for invalid in [(0,), (15,), (-1,), (True,), (14,), ()]:
            plan[(1,), (14,), 7] = invalid
            with self.assertRaises((ValueError, KeyError)):
                replay(plan, 14, 7)

    def test_small_quotients(self):
        # Every symmetric three-class adjacency pattern with loops allowed.
        weights = (2, 3, 2)
        points = [(i, j) for i, size in enumerate(weights) for j in range(size)]
        for code in range(64):
            rows = [0]*3
            for bit, (i, j) in enumerate(combinations_with_replacement(range(3), 2)):
                if code >> bit & 1:
                    rows[i] |= 1 << j
                    rows[j] |= 1 << i
            edges = [(u, v) for u, v in combinations_with_replacement(points, 2)
                     if rows[u[0]] >> v[0] & 1]
            self.assertEqual(_count(rows, weights), len(edges))
            expected = set()
            for query in product(*(range(w+1) for w in weights)):
                yes = sum(a < query[i] and b < query[j] for (i, a), (j, b) in edges)
                left, right = _branches(rows, weights, query)
                self.assertEqual(_count(*left), yes)
                self.assertEqual(_count(*right), len(edges)-yes)
                splits = sum(0 < x < w for x, w in zip(query, weights))
                if splits <= 2 and 0 < yes < len(edges) and max(yes, len(edges)-yes) <= 8:
                    expected.add(query)
            self.assertEqual(set(_moves(rows, weights, len(edges), 8)), expected)
