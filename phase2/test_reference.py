"""Reference checks independent of simulator code and candidate observations."""
from fractions import Fraction
from itertools import product
from math import prod
import unittest

from phase2.reference import probability


class ReferenceTests(unittest.TestCase):
    def test_tail_by_complement(self):
        # Zero, one and two successes exhaust the complement of the event.
        complement = 9**8 + 8 * 9**7 + (8 * 7 // 2) * 9**6
        tail = probability(8, Fraction(1, 10), 3)
        self.assertEqual(tail, Fraction(10**8 - complement, 10**8))
        self.assertEqual(tail, Fraction(3809179, 100000000))

    def test_uniform_support(self):
        # Every individual 10-bit string must be possible.
        p = Fraction(1, 2)
        self.assertEqual(probability(10, p, 10), Fraction(1, 1024))
        self.assertEqual(probability(10, p, 0), 1)

    def test_direct_product_measure(self):
        for n in range(7):
            for p in (Fraction(0), Fraction(1), Fraction(1, 10), Fraction(2, 3)):
                mass = [Fraction(0)] * (n + 1)
                for bits in product((0, 1), repeat=n):
                    mass[sum(bits)] += prod(p if bit else 1 - p for bit in bits)
                self.assertEqual(sum(mass), 1)
                for k in range(-1, n + 2):
                    answer = probability(n, p, k)
                    self.assertIsInstance(answer, Fraction)
                    self.assertEqual(answer, sum(mass[max(0, k):]))

    def test_invalid_inputs(self):
        for args in ((True, Fraction(0), 0), (1, 0.1, 1), (1, Fraction(1), False)):
            with self.assertRaises(TypeError):
                probability(*args)
        for args in ((-1, Fraction(1), 0), (1, Fraction(-1), 0), (1, Fraction(2), 1)):
            with self.assertRaises(ValueError):
                probability(*args)
