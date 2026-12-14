"""Finite differential checks for the exact Rydberg count estimator.

These tests exercise the production Python function, not a Lean refinement proof.
"""
from fractions import Fraction
from itertools import combinations, product
import unittest

from quantage.rydberg_contract import InvalidData, Observable, estimate_from_counts


def reference(observable, sites, counts):
    """Independent expanded-shot oracle on already validated small inputs."""
    values = []
    for bits, count in counts.items():
        named = dict(zip(sites, map(int, bits)))
        if observable.kind == "mean_density":
            value = Fraction(sum(named.values()), len(sites))
        else:
            value = Fraction(int(all(named[s] for s in observable.sites)))
        values.extend([value] * count)
    return sum(values, Fraction(0)) / len(values)


class NormalizationTests(unittest.TestCase):
    def test_bounds_scaling_and_reference(self):
        checked = 0
        for n in range(1, 5):
            sites = tuple(f"q{i}" for i in range(n))
            outcomes = tuple("".join(bits) for bits in product("01", repeat=n))
            observables = [Observable("mean_density", ())]
            observables += [Observable("site_population", (s,)) for s in sites]
            observables += [Observable("pair_coexcitation", pair)
                            for pair in combinations(sites, 2)]
            for a, b in product(outcomes, repeat=2):
                counts = {a: 3}
                counts[b] = counts.get(b, 0) + 1
                for observable in observables:
                    expected = reference(observable, sites, counts)
                    with self.subTest(n=n, a=a, b=b, observable=observable):
                        actual = estimate_from_counts(observable, sites, counts)
                        self.assertEqual(actual, expected)
                        self.assertGreaterEqual(actual, 0)
                        self.assertLessEqual(actual, 1)
                        for scale in (1, 2, 7, 10**30):
                            scaled = {bits: scale * count for bits, count in counts.items()}
                            self.assertEqual(estimate_from_counts(observable, sites, scaled), actual)
                    checked += 1
        self.assertEqual(checked, 3336)

    def test_zero_mass_and_invalid_registers(self):
        density = Observable("mean_density", ())
        for counts in ({}, {"0": 0}, {"0": 0, "1": 0}):
            with self.subTest(counts=counts), self.assertRaises(InvalidData):
                estimate_from_counts(density, ("q0",), counts)
        for sites, counts in (((), {"": 1}), (("q0", "q0"), {"11": 1})):
            with self.subTest(sites=sites), self.assertRaises(InvalidData):
                estimate_from_counts(density, sites, counts)
        for observable in (Observable("site_population", ("absent",)),
                           Observable("pair_coexcitation", ("q0", "q0"))):
            with self.subTest(observable=observable), self.assertRaises(InvalidData):
                estimate_from_counts(observable, ("q0", "q1"), {"11": 1})
        self.assertEqual(estimate_from_counts(density, ("q0",), {"0": 0, "1": 2}), 1)


if __name__ == "__main__":
    unittest.main()
