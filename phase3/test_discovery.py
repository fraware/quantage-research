from fractions import Fraction as F
import unittest

from phase3.discovery import decode_histogram, discover, interpolate, points


class Designs(unittest.TestCase):
    def test_histograms(self):
        for n in range(2, 11):
            mass = 2**n - 1
            for support in range(1, mass+1):
                hits = sum(2**i for i in range(n) if not support & (1 << i))
                self.assertEqual(decode_histogram(n, F(hits, mass)), support)
            self.assertEqual(decode_histogram(n, F(n-1, n)), "density")
        with self.assertRaises(ValueError):
            decode_histogram(4, 1)

    def test_inversion(self):
        for n in range(7):
            for d in range(n+1):
                coeff = {m: F((-1)**m * (m+1), 7) for m in points(n, d)}
                def evaluate(x):
                    return sum(v for m, v in coeff.items() if m & x == m)
                self.assertEqual(interpolate(n, d, evaluate), coeff)

    def test_degree_boundary(self):
        zero = lambda x: 0
        hidden = lambda x: int(x == 7)
        self.assertEqual(discover(3, zero, hidden, 8, degree=2).status,
                         "equal_under_degree_promise")
        self.assertEqual(discover(3, zero, hidden, 7).status, "inconclusive")
        self.assertEqual(discover(3, zero, hidden, 8).witness, 7)
        with self.assertRaises(TypeError):
            discover(2, zero, lambda x: 0.1, 4)
        with self.assertRaises(ValueError):
            points(17, 17)
