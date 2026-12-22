"""Trusted development fixture for the local toolkit. Never load candidate code."""
import json
from math import pi

from pulser import Pulse, Register, Sequence


def build_sequence(*, device, reverse):
    positions = [("z", (0.0, 0.0)), ("a", (10.0, 0.0))]
    if reverse:
        positions.reverse()
    seq = Sequence(Register(dict(positions)), device)
    if tuple(seq.register.qubits) != tuple(key for key, _ in positions):
        raise ValueError("register order changed before simulation")
    seq.declare_channel("local", "rydberg_local", initial_target="z")
    seq.add(Pulse.ConstantPulse(1000, pi, 0.0, 0.0), "local")
    seq.measure("ground-rydberg")
    return seq


def compute_observable(counts):
    # First-bit population, deliberately position-sensitive under permutation.
    print("ORDER_COUNTS", json.dumps({s: int(n) for s, n in counts.items()}, sort_keys=True))
    return float(sum(n for s, n in counts.items() if s[0] == "1") / sum(counts.values()))
