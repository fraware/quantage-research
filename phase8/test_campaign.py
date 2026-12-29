"""Regression checks on the frozen design, objectives and native summaries."""
import json
import unittest
import numpy as np
from phase8.audit import audit
from phase8.campaign import kernel, propose, SEEDS
from phase8.native import RUN


class Campaign(unittest.TestCase):
    def test_matched_inputs(self):
        with np.load(RUN/"trace.npz",allow_pickle=False) as data:
            x,y = data["x"],data["y"]
        self.assertEqual(x.shape,(len(SEEDS),4,120,6))
        self.assertEqual(y.shape,(len(SEEDS),4,120,3))
        self.assertTrue(np.all((x>=0)&(x<=1)) and np.isfinite(y).all())
        for i in range(3):
            np.testing.assert_array_equal(x[:,i,:30],x[:,3,:30])
            np.testing.assert_allclose(y[:,i,:30],y[:,3,:30],atol=1e-12)

    def test_fixed_acquisition(self):
        rng = np.random.default_rng(42)
        x,y,pool = rng.random((30,6)),rng.normal(size=30),rng.random((64,6))
        k = kernel(x,x)
        np.testing.assert_allclose(np.diag(k),1)
        self.assertGreater(np.linalg.eigvalsh(k).min(),0)
        np.testing.assert_array_equal(propose(x,y,pool),propose(x,1+y*42,pool))

    def test_archive(self):
        measured = audit()
        reference = json.loads((RUN/"analysis.json").read_text())
        for key in ("mean","median","mean_excitations"):
            np.testing.assert_allclose(measured[key],reference[key],atol=1e-12)
        for key in ("pairs","bo_vs_random"):
            for actual,expected in zip(measured[key],reference[key],strict=True):
                for name in expected:
                    np.testing.assert_allclose(actual[name],expected[name],atol=1e-12)
