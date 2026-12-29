"""Regression checks for the published Phase X evidence, run from the root."""
import gzip
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

import numpy as np

from phase10 import analysis, diameter, discover, functional, infer, normalization, recheck, threshold

SRC = Path(__file__).parent
RUN = SRC.parent / "runs/20261225-phase-x"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


class Evidence(unittest.TestCase):
    def test_blind_replay(self):
        for batch, refs, results, scan in [
            ("challenge", "references", "decisions", discover.analyze),
            ("transfer", "transfer", "transfer_predictions", infer.examine),
            ("final", "final", "final_predictions", functional.identify),
        ]:
            with self.subTest(batch=batch):
                cases = read(SRC / (batch + ".json"))
                manifest = (SRC / (refs + ".md")).read_text()
                for case in cases:
                    self.assertIn(hashlib.sha256(case["source"].encode()).hexdigest(), manifest)
                self.assertEqual(json.loads(json.dumps([scan(c) for c in cases])), read(RUN / (results + ".json")))

    def test_call_context(self):
        rows = normalization.analyze(read(SRC / "calls.json"))
        self.assertEqual([r["factor"] for r in rows], [["1"] * 3, ["1/2", "2", "8"]])

    def test_overlapping_partitions(self):
        a, b = (0, 0, 1), (0, 1, 0)
        for menu, gap in [([a], .25), ([b], .25), ([a,b], 0)]:
            self.assertAlmostEqual(diameter.diameter(np.full(8,.125), [0,0,0,1], menu)[0], gap)
        with self.assertRaises(ValueError):
            diameter.diameter([1]*8, [0]*4, [a])

    def test_ceiling(self):
        bound = .5 + 1/(2*np.sqrt(3))
        self.assertAlmostEqual(threshold.ceiling(8,3)["score"], bound)
        self.assertAlmostEqual(threshold.ceiling(3,8)["score"], .6586911257037534)
        for n in range(2,33):
            for k in (3,4,8,64):
                self.assertLessEqual(threshold.ceiling(n,k)["score"], bound+1e-14)
        self.assertGreater(abs(threshold.decoder(7,8)).sum(), 990)
        with self.assertRaises(ValueError):
            threshold.decoder(8,8)

    def test_corruption(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory)/"corrupt.gz"
            p.write_bytes(gzip.compress(b'[[[1],[1],0,[true]]]'))
            with self.assertRaisesRegex(ValueError, "non-integer"):
                recheck.audit(p, 1, [1,1])

    def test_campaign(self):
        report = analysis.report()
        saved = read(RUN / "analysis.json")
        np.testing.assert_allclose(report["means"], saved["means"], atol=1e-12, rtol=0)
