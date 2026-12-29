"""Finite witness properties and source-bound checks for the reviewed notebook."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement
import json
from pathlib import Path
import sys
import unittest

from phase6.current import NEEL, PINS, SQUARE, spatial as old_spatial
from phase6.science import _ring_weights, diagonal
from phase7.contract import Unsupported, equations, extract, implementation, spatial, witness


def canonical(terms):
    out = defaultdict(Fraction)
    for (i, j), val in terms.items():
        out[min(i, j), max(i, j)] += val
    return dict(out)


class Forms(unittest.TestCase):
    def test_complete_basis(self):
        for n in range(1, 10):
            base = {pair: Fraction(1) for pair in combinations_with_replacement(range(n), 2)}
            self.assertIsNone(witness(base, base.copy(), n))
            for i, j in base:
                changed = dict(base)
                changed[i, j] += Fraction(1, 7)
                result = witness(base, changed, n)
                self.assertEqual(result["words"][1].count("1"), 1+(i != j))
                self.assertEqual([str(diagonal(t, dict.fromkeys(result["words"], 1), n,
                                               connected=True)) for t in (base, changed)],
                                 result["scores"])

    def test_domains(self):
        full = spatial(SQUARE, lower=-12, upper=12, sign=-1, scale=4, omit_origin=False)
        self.assertEqual(full[0, 0], Fraction(1, 3))
        self.assertEqual(full[0, 6], 8)
        self.assertEqual(spatial(SQUARE, lower=1, upper=12, sign=-1, scale=4,
                                 omit_origin=False), canonical(old_spatial(positive_only=True)))

    def test_reject(self):
        for value in (None, "", "x"*20000, "$$a$$$$b$$"):
            with self.assertRaises(Unsupported):
                equations(value, 12)
            with self.assertRaises(Unsupported):
                implementation(value, 12)


def check_source(md, code):
    """Raise for any failed extraction, missed mutation or changed semantics."""
    def require(test, name):
        if not test:
            raise AssertionError(name)

    prose, displayed = equations(md, 12)
    ring, _ = implementation(code, 12)
    for spec, pos in ((prose, False), (displayed, True)):
        table = spatial(SQUARE, **spec)
        require(table == canonical(old_spatial(positive_only=pos)), "spatial correspondence")
        require(witness(table, ring, 12)["scores"] == ["0", "1/12"], "one-site witness")
    require(ring == _ring_weights(12, range(-6, 7), 4), "ring correspondence")
    both = equations(md.replace(r"1\le k", r"-N\le k"), 12)
    require(both == (prose, prose), "changed equation bounds")
    both = equations(md.replace(r"-N\le k", r"1\le k"), 12)
    require(both == (displayed, displayed), "changed prose bounds")
    doubled = equations(md.replace(r"4 \times", r"8 \times"), 12)
    require(all(spec["scale"] == 8 for spec in doubled), "changed equation scale")
    short, _ = implementation(code.replace("N // 2 + 1", "N // 2"), 12)
    require(short == _ring_weights(12, range(-6, 6), 4), "changed loop")
    require(witness(short, ring, 12)["words"][1] == "100000100000", "antipode witness")
    doubled_code, _ = implementation(code.replace("4 * (-1)", "8 * (-1)"), 12)
    require(doubled_code == _ring_weights(12, range(-6, 7), 8), "changed code scale")
    require(implementation(code.replace("(i + k)", "(i - k)"), 12)[0] == ring,
            "equivalent reindexing")
    for func, value in ((implementation, code.replace("covariance -=", "covariance +=")),
                        (implementation, code.replace("% N", "% (N - 1)")),
                        (implementation, code.replace("len(corr_pairs)", "1")),
                        (equations, md.replace(r"\rangle -", r"\rangle +")),
                        (equations, md.replace(r"{\bf r}_i", r"{\bf r}_j"))):
        try:
            func(value, 12)
        except Unsupported:
            continue
        raise AssertionError("unsupported mutation accepted")


if __name__ == "__main__":
    root = Path(sys.argv[1])
    cells = json.loads((root / "tutorials" / (NEEL[0]+".ipynb")).read_bytes())["cells"]
    _, report = extract(root)
    if any(v != PINS[k] for k, v in report["sha256"].items()):
        raise ValueError("outside source replay pin")
    check_source(*("".join(cells[i]["source"]) for i in (28, 29)))
    print("Both equation readings and the implementation match the independent expansions.")
