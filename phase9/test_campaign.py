"""Regression tests for the physical scoring and pairing conventions."""
import unittest
import numpy as np
from phase9.audit import independent
from phase9.campaign import BITS, GEOMETRIES, RUN, channel, geometry, scores
from phase9.native import metrics


class Campaign(unittest.TestCase):
    def test_readout(self):
        matrix = channel()
        np.testing.assert_allclose(matrix.sum(1),1)
        np.testing.assert_allclose(matrix@BITS,.01+.94*BITS)
        np.testing.assert_allclose(matrix.diagonal(),.99**(8-BITS.sum(1))*.95**BITS.sum(1))

    def test_coherence(self):
        for coords in GEOMETRIES:
            states = np.zeros((3,256),complex)
            states[:2,85] = 1/np.sqrt(2)
            states[:2,170] = np.array([1,-1])/np.sqrt(2)
            states[2,0] = 1
            for fn in (metrics,independent):
                np.testing.assert_allclose(fn(states,coords),[[1,1,0],[1,0,0],[0,0,1]],atol=1e-14)
            p = abs(states)**2
            y = scores(p,geometry(coords)[1])
            np.testing.assert_allclose(y[0],y[1])
            np.testing.assert_allclose(y[2],0)

    def test_pairing(self):
        with np.load(RUN/"campaign9.npz",allow_pickle=False) as data:
            x,y = data["x"],data["y"]
        self.assertEqual(x.shape,(3,8,3,4,120,6))
        self.assertEqual(y.shape,(3,8,3,4,120,3))
        self.assertTrue(np.isfinite(y).all())
        self.assertTrue(((0<=x)&(x<=1)).all())
        self.assertTrue((x[:,:,:,:,:30]==x[:1,:,:1,:1,:30]).all())
        self.assertTrue((x[:,:,:,3]==x[:1,:,:1,3]).all())
        self.assertTrue((y[:,:,:,:,:30]==y[:,:,:,:1,:30]).all())

    def test_parity_with_leakage(self):
        from phase9.coherence import decompose
        rng = np.random.default_rng(20261223)
        states = rng.normal(size=(10,256))+1j*rng.normal(size=(10,256))
        states[:3] = 0
        states[:3,85] = 1
        states[:3,170] = (1,-1,1j)
        states /= np.linalg.norm(states,axis=1,keepdims=True)
        result = decompose(states)
        np.testing.assert_allclose(result[:3,3],[1,0,.5],atol=1e-12)
        self.assertTrue((result>=-1e-12).all())
