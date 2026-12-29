"""Cross-check estimands independently of the notebook runtime."""
from fractions import Fraction
from itertools import product
import unittest

from phase6.science import (
    _ring_weights, _verify, diagonal, NEEL, pauli_energy, witnesses,
)


class Observables(unittest.TestCase):
    def test_quadratic(self):
        matrix = [[-3, 5], [-2, 1]]
        counts = {"00": 4, "01": 1, "10": 3, "11": 5}
        terms = {(0,): -3, (1,): 1, (0, 1): 3}
        raw = sum(c * matrix[i][j] * int(s[i]) * int(s[j])
                  for s, c in counts.items() for i, j in product(range(2), repeat=2))
        self.assertEqual(diagonal(terms, counts, 2), Fraction(raw, sum(counts.values())))

    def test_connected_distinction(self):
        for n in (2, 4, 6, 12):
            one = _ring_weights(n, range(-n//2, n//2), 4)
            both = _ring_weights(n, range(-n//2, n//2+1), 4)
            for x in range(1 << min(n, 6)):
                s = format(x, f"0{n}b")
                counts = {"0"*n: 1}
                counts[s] = counts.get(s, 0) + 1
                staggered = sum((-1)**i * int(ch) for i, ch in enumerate(s))
                extra = (-1)**(n//2)*sum(int(ch)*int(s[(i+n//2) % n])
                                         for i, ch in enumerate(s))
                self.assertEqual(diagonal(one, counts, n, connected=True),
                                 Fraction(staggered**2, n))
                self.assertEqual(diagonal(both, counts, n, connected=True),
                                 Fraction(staggered**2+extra, n))
                self.assertEqual(diagonal(both, {s: 1}, n, connected=True), 0)
        for stop, expected in [(7, [1, Fraction(1, 3)]), (6, [0, Fraction(1, 3)])]:
            weights = _ring_weights(12, range(-6, stop), 4)
            self.assertEqual([diagonal(weights, {"0"*12: 1, word: 1}, 12, connected=True)
                              for word in witnesses()[:2]], expected)

    def test_higher_order(self):
        rows = [list(zip("XYZZ", (1, 1, -1, 1))), list(zip("XXXX", (1, 1, -1, -1)))]
        self.assertEqual(pauli_energy({"XYZZ": 3, "XXXX": 2, "X111": 5}, rows), 4)
        with self.assertRaises(ValueError):
            pauli_energy({"Y111": 1}, rows)
        with self.assertRaises(ValueError):
            pauli_energy({"Z": 1}, [[("Z", True)]])

    def test_reject(self):
        with self.assertRaises(ValueError):
            _verify(NEEL, "pass")
        for counts in ({"01": True}, {"00": -1}, {"01": 0}, {"1x": 1}):
            with self.assertRaises(ValueError):
                diagonal({(0,): 1}, counts, 2)
