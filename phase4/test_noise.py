from fractions import Fraction as F
from itertools import combinations, product
import unittest

from phase4.noise import decode, gap, precision_bits, trials


def vectors(n, density, weighted):
    result = {}
    for mask in range(1, 1 << n):
        result[mask] = [F(not (mask & (1 << i))) for i in range(n)]
    if density:
        result["density"] = [F(n-1, n)] * n
    if weighted:
        return {k: [sum(v * 2**i for i, v in enumerate(row)) / (2**n-1)]
                for k, row in result.items()}
    return result


def distance(x, y):
    return max(abs(a-b) for a, b in zip(x, y, strict=True))


class NoiseTests(unittest.TestCase):
    def test_exact_gap_and_midpoint(self):
        for n, d, w in product(range(2, 7), (False, True), (False, True)):
            code = vectors(n, d, w)
            h, a, b = min((distance(x, y), x, y)
                          for x, y in combinations(code.values(), 2))
            self.assertEqual(h, gap(n, d, w))
            midpoint = [(x+y)/2 for x, y in zip(a, b)]
            self.assertIsNone(decode(n, midpoint, h/2, d, w))
            bits = precision_bits(h)
            self.assertLess(F(1, 2**bits), h)
            self.assertGreaterEqual(F(2, 2**bits), h)
            for key, word in code.items():
                rounded = [F(round(v * 2**bits), 2**bits) for v in word]
                self.assertEqual(decode(n, rounded, F(1, 2 << bits), d, w), key)

    def test_brute_compatibility(self):
        for d, w in product((False, True), repeat=2):
            code = vectors(3, d, w)
            for point in product([F(j, 4) for j in range(5)], repeat=1 if w else 3):
                for radius in (0, F(1, 7), F(1, 2), 1):
                    matches = [k for k, row in code.items() if distance(point, row) <= radius]
                    expected = matches[0] if len(matches) == 1 else None
                    self.assertEqual(decode(3, point, radius, d, w), expected)

    def test_confidence(self):
        s = gap(8, True, False)
        n, r = trials(s, 800, F(1, 100), F(1, 20), 8)
        self.assertLess(r, s/2)
        epsilon = r - F(1, 20) - F(1, 512)
        self.assertGreaterEqual(2*n*epsilon**2, F(7*18, 10))
        self.assertGreater(2**18, 160000)
        for args in [(s, 1, 0), (s, 0, F(1, 2)), (s, 1, F(1, 2), s/2),
                     (s, 1, F(1, 2), 0, 0)]:
            with self.assertRaises(ValueError):
                trials(*args)
        for v in [True, 0.1, -1, 2]:
            with self.assertRaises(ValueError):
                decode(3, [v], 0)
