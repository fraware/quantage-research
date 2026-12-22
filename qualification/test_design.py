"""Independent recurrence checks for the prospective planning arithmetic."""
from fractions import Fraction
import unittest

from qualification.design import plan, weights


class DesignTests(unittest.TestCase):
    def test_tail_weights(self):
        for rate in (0, 1, 5, 15, 50, 70, 100):
            row = [1]
            for _ in range(200):
                row = [(100-rate)*a + rate*b
                       for a, b in zip(row+[0], [0]+row, strict=True)]
            self.assertEqual(weights(200, rate), row)
            self.assertEqual(sum(row), 100**200)

    def test_boundary_and_power(self):
        self.assertIsNone(plan(79)[0][1])
        self.assertEqual(plan(80)[0][1], 0)
        limits, power = plan(200)
        self.assertEqual(limits, (18, 3, 116))
        self.assertLess(Fraction(85359, 100000), power)
        self.assertLess(power, Fraction(85360, 100000))
        self.assertGreater(plan(200, 15, 0, 85)[1], power)

    def test_invalid_design(self):
        for args in [(0,), (True,), (1, 20, 1, 80), (20, -1, 0, 10)]:
            with self.assertRaises(ValueError):
                plan(*args)
