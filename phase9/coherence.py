"""Exploratory coherence audit. All basis rotations here are ideal mathematical operations."""
import argparse
import json
from pathlib import Path
import numpy as np
from phase9.campaign import RUN


def parity_cross(state):
    """Recover Re(a* b) for words 85 and 170 from eight full parity expectations."""
    # XOR 85 maps the two checkerboards to the two constant words.
    psi = state[...,np.arange(256)^85]
    weights = np.array([i.bit_count() for i in range(256)])
    # (cos(theta) X + sin(theta) Y)^tensor 8 complements each basis word.
    k = np.arange(8)
    phase = np.exp(1j*np.pi/8*np.outer(8-2*weights,k))
    parity = (psi[...,::-1].conj()*psi)@phase
    np.testing.assert_allclose(parity.imag,0,atol=1e-12)
    return parity.real@((-1.)**k)/16


def decompose(state):
    """Return mass, amplitude penalty, phase penalty and phase-zero fidelity."""
    a,b = state[...,85],state[...,170]
    cross = parity_cross(state)
    np.testing.assert_allclose(cross,(a.conj()*b).real,atol=1e-12,rtol=0)
    mass = abs(a)**2+abs(b)**2
    balance = (abs(a)-abs(b))**2/2
    phase = abs(a)*abs(b)-cross
    fidelity = mass-balance-phase
    np.testing.assert_allclose(fidelity,abs(a+b)**2/2,atol=1e-12,rtol=0)
    return np.stack((mass,balance,phase,fidelity),axis=-1)


def report(path):
    with np.load(path/"amplitudes.npz",allow_pickle=False) as archive:
        state = archive["state"]
    if state.shape!=(3,8,3,2,3,256):
        raise ValueError("unexpected state dimensions")
    metrics = decompose(state)
    values = np.asarray(json.loads((path/"outcomes.json").read_text())["values"])
    np.testing.assert_allclose(metrics[...,[0,3]],values[...,:2],atol=1e-12,rtol=0)
    bo = metrics[:,:,:,0]
    delta = (bo[:,:,:,2]-bo[:,:,:,0]).mean(2)
    return dict(order=["mass","imbalance_loss","phase_loss","fidelity"],
                checked=int(np.prod(metrics.shape[:-1])),
                bo_geometry_objective=bo.mean((1,2)).tolist(),
                periodic_minus_signed_by_seed=delta.tolist(),
                periodic_minus_signed=delta.mean(1).tolist())


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--path",type=Path,default=RUN)
    print(json.dumps(report(parser.parse_args().path),indent=2))
