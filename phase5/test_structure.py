"""Independent checks against the established estimator and finite preparations."""
from itertools import combinations, permutations, product
from pathlib import Path
import unittest

from phase5.structure import Unsupported, infer, witness
from quantage.rydberg_contract import Observable, estimate_from_counts

BASIS = Path("qualification/basis_fixture.py").read_bytes()
ORDER = Path("qualification/order_fixture.py").read_bytes()


def callback(indices):
    test = " and ".join(f"w[{i}] == '1'" for i in indices)
    return (f"def compute_observable(counts):\n"
            f"    return sum(c for w,c in counts.items() if {test}) / sum(counts.values())"
            ).encode()


class SourceChecks(unittest.TestCase):
    def test_existing_callbacks(self):
        for source in (ORDER, BASIS):
            for names in permutations("za"):
                result = infer(source, names)
                self.assertEqual(result.support, {names[0]})
                self.assertEqual(result.mask, 1)
                for counts in ({"01": 1, "10": 3}, {"00": 0, "11": 1}):
                    self.assertEqual(result.estimate(counts),
                                     estimate_from_counts(Observable("site_population", (names[0],)),
                                                          names, counts))
        left, right = infer(ORDER, ("z", "a")), infer(BASIS, ("a", "z"))
        self.assertEqual(witness(left, right), ({"10": 1}, {"01": 1}))
        self.assertEqual(infer(BASIS.replace(b"bits[0]", b"bits[1]"), ("a", "z")).support, {"z"})

    def test_all_named_supports(self):
        for n in range(1, 5):
            words = ["".join(w) for w in product("01", repeat=n)]
            for names in permutations("zayb"[:n]):
                entries = []
                for size in (1, 2):
                    for positions in combinations(range(n), size):
                        sides = tuple(names[i] for i in positions)
                        obs = Observable("site_population" if size == 1 else "pair_coexcitation", sides)
                        result = infer(callback(positions), names)
                        self.assertEqual(result.support, set(sides))
                        for word in words:
                            counts = {word: 256}
                            self.assertEqual(result.estimate(counts), estimate_from_counts(obs, names, counts))
                        mixed = dict(zip(words, range(len(words))))
                        self.assertEqual(result.estimate(mixed), estimate_from_counts(obs, names, mixed))
                        entries.append((result, obs))
                for (left, first), (right, second) in product(entries, repeat=2):
                    pair = witness(left, right)
                    if first == second:
                        self.assertIsNone(pair)
                    else:
                        self.assertNotEqual(estimate_from_counts(first, names, pair[0]),
                                            estimate_from_counts(second, names, pair[1]))

    def test_reject_drift(self):
        pure = callback([0, 1])
        for bad in (b"", BASIS + b"\nsum = max", ORDER.replace(b"float(", b"int("),
                    BASIS.replace(b"operator.index(k)", b"operator.index(k)+1"),
                    pure.replace(b" and ", b" or "), pure.replace(b"'1'", b"'0'"),
                    pure.replace(b"w[0]", b"w[False]"), pure.replace(b"w[0]", b"w[i]"),
                    pure.replace(b"sum(c", b"sum(c+1"), pure.replace(b"values()", b"keys()"),
                    pure.replace(b"return ", b"counts.clear()\n    return "),
                    pure.replace(b"w", b"__debug__"), pure + b"\n" + pure,
                    b"@decorator\n" + pure, callback([0, 0]), callback([0, 1, 2]),
                    callback([-1]), callback([3])):
            with self.subTest(source=bad[-65:]), self.assertRaises(Unsupported):
                infer(bad, ("a", "b", "c"))

    def test_invalid_inputs(self):
        for order in ((), ("a", "a"), ("",), (1,), ["a"]):
            with self.assertRaises(Unsupported):
                infer(ORDER, order)
        result = infer(ORDER, ("a", "b"))
        for counts in ({"00": 0}, {"01": True}, {"10": -1}, {"10": 2**53+1},
                       {"2": 1}, {"20": 1}, {"1": 1}, []):
            with self.assertRaises(Unsupported):
                result.estimate(counts)
        with self.assertRaises(Unsupported):
            witness(result, infer(ORDER, ("a", "c")))
