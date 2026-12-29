"""Cross-check group testing by direct evaluation of positive conjunctions."""
from itertools import combinations
import unittest

from phase3.separable import family, signatures, solve


def direct(n, d, probes):
    return [tuple(all(not (row >> i) & 1 for i in sites) for row in probes)
            for k in range(1, d + 1) for sites in combinations(range(n), k)]


def separates(n, d, probes):
    outcomes = direct(n, d, probes)
    return len(set(outcomes)) == len(outcomes)


class SeparatorTests(unittest.TestCase):
    def test_unpruned_small(self):
        for n in range(1, 5):
            for d in range(1, n + 1):
                best = next(k for k in range(n + 1)
                            if any(separates(n, d, rows)
                                   for rows in combinations(range(1 << n), k)))
                result = solve(n, d)
                self.assertEqual(result.status, "optimal")
                self.assertEqual((result.lower_bound, result.upper_bound), (best, best))
                self.assertTrue(separates(n, d, result.probes))

    def test_pairs_beyond_four(self):
        for n in (5, 6):
            result = solve(n, 2)
            self.assertEqual(result.status, "optimal")
            self.assertEqual(result.lower_bound, n)
            self.assertEqual(result.upper_bound, n)
            self.assertTrue(separates(n, 2, result.probes))
        # Unpruned 5-site check at the counting bound.
        self.assertFalse(any(separates(5, 2, rows)
                             for rows in combinations(range(1, 31), 4)))

    def test_constructive_savings(self):
        self.assertEqual(solve(5, 1).upper_bound, 3)
        for n in (10, 11, 12):
            result = solve(n, 2, max_nodes=0)
            self.assertEqual((result.status, result.upper_bound), ("limit", 9))
            self.assertTrue(separates(n, 2, result.probes))
            targets = family(n, 2)
            answer = signatures(n, 2, result.probes)
            for target, values in zip(targets, direct(n, 2, result.probes), strict=True):
                expected = sum(1 << i for i, bit in enumerate(values) if not bit)
                self.assertEqual(answer[target], expected)

    def test_exhaustion_and_input(self):
        result = solve(6, 2, max_nodes=1)
        self.assertEqual((result.status, result.nodes), ("limit", 1))
        self.assertEqual((result.lower_bound, result.upper_bound), (5, 6))
        for args in [(0, 1), (13, 1), (3, 0), (3, 4), (True, 1)]:
            with self.assertRaises(ValueError):
                solve(*args)
        for cap in (-1, 1_000_001, True):
            with self.assertRaises(ValueError):
                solve(5, 2, max_nodes=cap)
        with self.assertRaises(ValueError):
            signatures(3, 2, (8,))
