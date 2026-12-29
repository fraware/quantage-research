"""Independent finite checks of the capacity arguments."""
import unittest
from fractions import Fraction as F
from math import isqrt
from phase5.twins import next_capacity, replay, triangular
from phase6.search import build
from phase6.check import verify


class Capacity(unittest.TestCase):
    def test_formula(self):
        w = 1
        for h in range(1, 2001):
            w = next_capacity(w,h)
            if h >= 5:
                p = 1 << ((h+1)//2)
                self.assertEqual(w, p-2 if h%2 else (isqrt(8*p*p-12*p+9)-1)//2)

    def test_exponents(self):
        # .52=13/25, .4=2/5, decimal constants are exact.
        self.assertGreater((F(34,100)*F(82,100))**13 * 2**25, 1)
        self.assertLess(2**5 * F(66,100)**2 * F(41,100)**3, 1)
        self.assertLess(2**5 * F(85,100)**26, 1)

    def test_trees(self):
        for d,w,plan in build(13):
            count,height,_ = verify(plan,w,d,{})
            self.assertEqual(count, triangular(w))
            self.assertEqual(height,max(replay(plan,w,d)["leaves"]))
        for bad in ((-1,), (True,), (w+1,), (w,)):
            plan[(1,), (w,), d] = bad
            with self.assertRaises((ValueError, KeyError)):
                verify(plan,w,d,{})

    def test_nonboundary(self):
        for h in range(8,201,4):
            b = ((1<<h)-1)//5 - 3
            self.assertEqual(15+5*b,(1<<h)-1)
            for x in range(1,6):
                for target in ((1<<(h-1))-1,1<<(h-1)):
                    y,r = divmod(target-triangular(x),x)
                    self.assertTrue(r or not 0 <= y <= b)
