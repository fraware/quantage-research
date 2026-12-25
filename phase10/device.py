"""Audit global readout pulses on Phase IX states. Simulations only.

Run python -m phase10.device after with Pulser 1.9.0. The optional
--model-only flag skips Pulser and requires an explicit idle time in ns.
The analytic Hamiltonian uses microseconds, angular frequencies and the
computational order g=0, r=1. The native run reconstructs the whole sequence.
"""
import argparse
import json
from pathlib import Path

import numpy as np

from phase7.native import notebook
from phase9.campaign import BITS, DRIVE, GEOMETRIES, OMEGA, RUN, SEEDS, geometry

COORDS = GEOMETRIES[2]
THETA = np.arange(5) * np.pi / 5
PHASE = (THETA - np.pi / 2) % (2 * np.pi)
DURATION_NS = 128
RABI = np.pi / (2 * DURATION_NS * 1e-3)
WEIGHT = BITS.sum(1).astype(int)
Z = (-1.)**WEIGHT
TARGET = np.isin(np.arange(256), (85, 170))
LEAK = (WEIGHT == 4) & ~TARGET
PAIRS = np.flatnonzero(LEAK[:128])


def inputs():
    """Keep repeated choices because each occupies a prespecified selection."""
    choices = np.array(json.loads((RUN / "choices.json").read_text()))
    with np.load(RUN / "amplitudes.npz", allow_pickle=False) as data:
        states = data["state"]
    indices = [(2, i, 0, 0, k) for i in range(len(SEEDS)) for k in (0, 2)]
    pulses = np.stack([choices[i] for i in indices]) * OMEGA
    pulses[:, 3:] *= 2
    psi = np.stack([states[i] for i in indices])
    np.testing.assert_allclose((abs(psi)**2).sum(1), 1, atol=1e-12, rtol=0)
    return pulses, psi


def emulate(root, pulses):
    """Use the default phase-jump protocol. Measure expectations, not shots."""
    from pulser_simulation import QutipBackendV2

    env = notebook(root)
    reg = env["Register"]({i: xy for i, xy in enumerate(5*np.array(COORDS, float))})
    config = QutipBackendV2.default_config.with_changes(with_modulation=False)
    durations = []
    rows = []
    for pulse in pulses:
        parities = []
        delays = []
        for phase in PHASE:
            seq = env["Sequence"](reg, env["device"])
            seq.declare_channel("ising", "rydberg_global")
            seq.add(env["create_interp_pulse"](pulse[:3], pulse[3:]), "ising")
            if seq.get_duration() != 1000:
                raise ValueError("unexpected preparation duration")
            rotation = env["Pulse"].ConstantPulse(DURATION_NS, RABI, 0., float(phase))
            seq.add(rotation, "ising")
            delays.append(seq.get_duration() - 1000 - DURATION_NS)
            final = QutipBackendV2(seq, config=config).run().final_state
            prob = final.bitstring_probabilities(cutoff=0.)
            np.testing.assert_allclose(sum(prob.values()), 1, atol=1e-6, rtol=0)
            parities.append(sum((-1)**word.count("1") * p for word, p in prob.items()))
        rows.append(parities)
        durations.append(delays)
    return np.array(rows), np.array(durations, dtype=int)


def operators(potential, idle_ns):
    """Return rotated parity matrices by conjugating a phase-zero propagator."""
    eig, vec = np.linalg.eigh(np.diag(potential) + RABI/2 * DRIVE.toarray())
    rotation = (vec * np.exp(-1j*DURATION_NS*1e-3*eig)) @ vec.T
    waits = np.exp(-1j*np.broadcast_to(idle_ns, PHASE.shape)[:,None]*1e-3*potential)
    result = []
    for phase, wait in zip(PHASE, waits, strict=True):
        d = np.exp(1j*phase*WEIGHT)
        u = d[:, None] * rotation * (d.conj()*wait)
        result.append(u.conj().T @ (Z[:, None]*u))
    return np.array(result)


def worst_case(obs):
    """Smallest nonnegative additive allowances for the linear leakage bounds."""
    cat = TARGET.astype(float)/np.sqrt(2)
    diff = np.outer(cat, cat) - (np.diag(TARGET.astype(float)) + obs.mean(0))/2
    cost = np.diag(LEAK.astype(float))/2
    return {name: max(0., float(np.linalg.eigvalsh(sign*diff-cost)[-1]))
            for name, sign in (("lower", -1), ("upper", 1))}


def assess(psi, parities, ideal):
    """Assess the false conclusions from treating these settings as ideal."""
    p = abs(psi)**2
    mass = p[:, TARGET].sum(1)
    true = abs(psi[:, TARGET].sum(1))**2/2
    spill = np.sqrt(p[:, PAIRS]*p[:, 255-PAIRS]).sum(1)
    radius = np.sqrt(p[:, 85]*p[:, 170])
    half = parities.mean(1)/2
    lo = mass/2 + np.maximum(-radius, half-spill)
    hi = mass/2 + np.minimum(radius, half+spill)
    leak = p[:, LEAK].sum(1)/2
    center = mass/2 + half
    violation = np.maximum(0., abs(center-true)-leak)
    return dict(parities=parities.tolist(), max_parity_error=float(abs(parities-ideal).max()),
                mean_absolute_parity_error=float(abs(parities-ideal).mean()),
                mean_center_shift=float((parities-ideal).mean()/2),
                empty_intervals=int((lo > hi+1e-9).sum()),
                failed_including_empty=int(((true < lo-1e-9) | (true > hi+1e-9)).sum()),
                linear_leakage_failures=int((violation > 1e-9).sum()),
                largest_linear_violation=float(violation.max()),
                implied_intervals=np.stack((lo, hi), 1).tolist())


def evaluate(root=None, idle_ns=None):
    """Compare interaction, timing and native emulation on the same pulses."""
    pulses, psi = inputs()
    actual = None
    if root is not None:
        actual, idle_ns = emulate(root, pulses)
    if idle_ns is None or np.any(np.asarray(idle_ns) < 0):
        raise ValueError("need a nonnegative idle time")
    delays = np.broadcast_to(idle_ns, (len(psi),len(PHASE)))
    v = geometry(COORDS)[0]
    ideal = ((psi[:, ::-1].conj()*psi) @ np.exp(1j*np.outer(8-2*WEIGHT, THETA))).real
    report = dict(duration_ns=DURATION_NS, idle_ns=delays.tolist(), amplitude=RABI,
                  phases=PHASE.tolist(), axes=THETA.tolist(),
                  selection_order=[[s, k] for s in SEEDS for k in ("signed", "periodic")],
                  distinct_pulses=len(np.unique(pulses, axis=0)),
                  fidelity=(abs(psi[:, TARGET].sum(1))**2/2).tolist())
    for name, potential, delay in (("interaction_off", 0*v, 0),
                                   ("interaction_only", v, 0),
                                   ("scheduled", v, delays)):
        parities = np.empty_like(ideal)
        settings, indices = np.unique(np.broadcast_to(delay, delays.shape), axis=0, return_inverse=True)
        allowances = []
        for j, setting in enumerate(settings):
            selected = psi[indices == j]
            obs = operators(potential, setting)
            parities[indices == j] = np.einsum("si,aij,sj->sa", selected.conj(), obs, selected).real
            allowances.append(worst_case(obs))
        result = assess(psi, parities, ideal)
        result["linear_allowance"] = {k: max(a[k] for a in allowances) for k in ("lower", "upper")}
        report[name] = result
        if name == "interaction_off":
            np.testing.assert_allclose(parities, ideal, atol=1e-11, rtol=0)
            if result["failed_including_empty"] or max(result["linear_allowance"].values()) > 1e-10:
                raise ValueError("ideal control failed")
    if actual is not None:
        report["native"] = assess(psi, actual, ideal)
        report["native"]["max_delta_vs_scheduled"] = float(abs(actual-parities).max())
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path, nargs="?")
    parser.add_argument("--model-only", type=int, metavar="IDLE_NS")
    args = parser.parse_args()
    if (args.checkout is None) == (args.model_only is None):
        parser.error("provide either a notebook checkout or --model-only IDLE_NS")
    print(json.dumps(evaluate(args.checkout, args.model_only), indent=2, allow_nan=False))
