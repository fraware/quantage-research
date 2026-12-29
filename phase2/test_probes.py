from fractions import Fraction
from itertools import combinations, permutations
import unittest

from phase2.probes import basis, distinguish, minimum_suite, observables


def oracle(order, bits, obs):
    excited = {s for s, bit in zip(order, bits, strict=True) if bit == "1"}
    if not obs.sites:
        return Fraction(len(excited), len(order))
    return Fraction(set(obs.sites) <= excited)


class ProbeTests(unittest.TestCase):
    def test_all_orders(self):
        for n in range(1, 5):
            for order in permutations("zayb"[:n]):
                probes, count = minimum_suite(order)
                separated = 0
                for a, b in combinations(observables(order), 2):
                    def separates(bits):
                        return oracle(order, bits, a) != oracle(order, bits, b)
                    witness = distinguish(order, a, b)
                    expected = next(filter(separates, basis(n)), None)
                    self.assertEqual(expected, witness[0] if witness else None)
                    self.assertEqual(any(map(separates, probes)), expected is not None)
                    separated += expected is not None
                self.assertEqual(count, separated)

    def test_domain(self):
        for size in (True, 0, 5):
            with self.assertRaises(ValueError):
                basis(size)


class FingerprintTests(unittest.TestCase):
    def test_exact_for_all_orders(self):
        from phase2.probes import fingerprint
        for n in range(2, 5):
            for order in permutations("zayb"[:n]):
                counts, decoder = fingerprint(order)
                self.assertEqual(sum(counts.values()), 2**n-1)
                for obs in observables(order):
                    value = sum(k*oracle(order, bits, obs) for bits, k in counts.items()) / sum(counts.values())
                    self.assertEqual(decoder[value], obs)

    def test_nonidentifiable(self):
        from phase2.probes import fingerprint
        for order in ("z", "aa", "abcde"):
            with self.assertRaises(ValueError):
                fingerprint(order)
