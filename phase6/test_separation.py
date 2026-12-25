"""Cross-check reachability and reject invalid tree certificates."""
from itertools import combinations_with_replacement, product
import unittest

from phase6.separation import B, C, CLASSICAL, DUMMY, RESTRICTED, audit, replay, residual


class Residual(unittest.TestCase):
    def test_direct_singletons(self):
        live = {frozenset((i, j)) for i, j in combinations_with_replacement(range(10), 2)
                if all(not {i, j} <= {b, c} for b, c in product(B, C))}
        self.assertEqual(live, {e-{DUMMY} for e in residual()})
        self.assertEqual(len(live), 31)

    def test_separation(self):
        result = audit()
        self.assertEqual(result["classical_depth"], 5)
        self.assertEqual(result["restricted_depth"], 6)
        def choose(n):
            return n*(n-1)//2
        sizes = {choose(x+1) + x*(y+z) + choose(y) + choose(z)
                 for x, y, z in product(range(3), range(5), range(5))}
        self.assertEqual(sorted(sizes), result["restricted_sizes"])

    def test_bad_trees(self):
        for tree in (CLASSICAL, RESTRICTED[:-1], RESTRICTED+(1024,),
                     (2047,)+RESTRICTED[1:], (2048,)+RESTRICTED[1:],
                     (1024,)+RESTRICTED[1:], (True,)+RESTRICTED[1:]):
            with self.assertRaises(ValueError):
                replay(tree, restricted=True)
