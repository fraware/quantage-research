"""Replay the exploratory selection and check score conventions."""
import json
import unittest
import numpy as np
from phase7.native import RUN, selection
from phase7.screen import matrices, scores, screen


class Pulses(unittest.TestCase):
    def test_frozen_search(self):
        actual = screen()
        frozen = json.loads((RUN/"selection.json").read_text())
        np.testing.assert_array_equal(actual["normalized"],selection())
        for key in ("seed","indices","count"):
            self.assertEqual(actual[key],frozen[key])
        np.testing.assert_allclose(actual["scores"],frozen["scores"],atol=1e-7)

    def test_covariance(self):
        p = np.zeros((1,4096))
        p[0,[0,2048,1024]] = [.25,.5,.25]
        w = matrices([{(0,1):2,(1,1):3}])
        self.assertAlmostEqual(scores(p,w)[0].item(),3*.25*.75-2*.5*.25)
