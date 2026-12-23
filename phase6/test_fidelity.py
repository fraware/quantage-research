from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from phase6.fidelity import score_bound, two_settings


class Coherence(TestCase):
    def test_population(self):
        for n in (4,8,12):
            losses = []
            for s in product((-1,1), repeat=n):
                value = F(sum(s)**2 + sum(x*s[(i+n//2)%n] for i,x in enumerate(s)),n)
                if abs(sum(s)) < n:
                    losses.append(n+1-value)
            self.assertEqual(min(losses),4)
            self.assertEqual(score_bound(n,n+1),0)
            self.assertEqual(score_bound(n,n+1,minus_upper=0),1)
            self.assertEqual(score_bound(n,n-1,minus_upper=0,cyclic_invariant=True),F(1,2))
            self.assertLess(score_bound(n,n-1,minus_upper=0), F(1,2))

    def test_counts(self):
        z = {"01"*6: 500, "10"*6: 500}
        self.assertTrue(F(894,1000) < two_settings(12,z,{"0"*12:1000}) < F(895,1000))
        self.assertEqual(two_settings(12,z,{"1"+"0"*11:1000}),0)
        self.assertLess(two_settings(12,z,{"0"*12:500,"1"+"0"*11:500}),F(1,2))
        for bad in ({}, {"x"*12:1}, {"0"*12:True}, {"1"*12:-1}):
            with self.assertRaises(ValueError):
                two_settings(12,z,bad)
