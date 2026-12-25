from itertools import combinations_with_replacement
import unittest

from phase5.general import SearchLimit, bounds, exact, identify, weight
from phase5.twins import triangular


class General(unittest.TestCase):
    def test_scaling(self):
        for n in range(1, 2047):
            self.assertEqual(weight(n)-weight(n-1), 1 << (n-1).bit_length())
            k = (triangular(n)-1).bit_length()
            lo, hi = bounds(n)
            self.assertTrue(k <= lo <= hi <= k+1)
        for m in range(3, 100):
            self.assertEqual(bounds((1 << m)-1), (2*m, 2*m))
            self.assertEqual(bounds(1 << m), (2*m, 2*m))

    def test_implementation(self):
        for n in range(1, 51):
            worst = 0
            for i, j in combinations_with_replacement(range(n), 2):
                calls = []
                def ask(a, b):
                    self.assertTrue(0 <= a <= b < n)
                    calls.append((a, b))
                    return a <= i and j <= b
                self.assertEqual(identify(n, ask), (i, j))
                worst = max(worst, len(calls))
            self.assertEqual(worst, bounds(n)[1])
        n = 2**128 + 37
        self.assertEqual(identify(n, lambda a, b: a <= 12 and n-3 <= b), (12, n-3))

    def test_exact(self):
        with self.assertRaises(SearchLimit):
            exact(14, moves=0)
        self.assertEqual(exact(14), 7)
        for n in range(1, 14):
            self.assertEqual(exact(n), bounds(n)[0])
        with self.assertRaises(TypeError):
            identify(5, lambda i, j: 1)

    def test_lift(self):
        from phase5.lift import locate, seed
        for n in range(1, 36):
            for i, j in combinations_with_replacement(range(n), 2):
                calls = []
                def ask(ranges):
                    calls.append(ranges)
                    return all(any(a <= v < b for a, b in ranges) for v in (i, j))
                self.assertEqual(locate(n, ask), (i, j))
                self.assertLessEqual(len(calls), seed(n)[0])
        for n in range(1, 2047):
            lo, hi = bounds(n)
            depth = seed(n)[0]
            self.assertTrue(lo <= depth <= hi)
            if n <= 2044:
                self.assertEqual(depth, lo)
        for k in range(1, 100):
            self.assertEqual(seed(510 << k)[0], 17+2*k)
            self.assertEqual(seed(722 << k)[0], 18+2*k)
