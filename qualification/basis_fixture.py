"""Trusted scan module for the pinned local runner. No candidate code."""
import json
import operator
from itertools import permutations
from math import pi

from pulser import Pulse, Register, Sequence


def build_sequence(*, device, n, index):
    names = "zayb"[:n]
    permutation, mask = divmod(index, 2**n)
    order = list(permutations(names))[permutation]
    coordinates = {s: (100.0 * names.index(s), 0.0) for s in order}
    targets = [s for i, s in enumerate(names) if mask & (1 << i)]
    seq = Sequence(Register(coordinates), device)
    seq.declare_channel("local", "rydberg_local", initial_target=(targets or names)[0])
    for i, site in enumerate(targets or names[:1]):
        if i:
            seq.target(site, "local")
        seq.add(Pulse.ConstantPulse(100, 10 * pi if targets else 0.0, 0.0, 0.0), "local")
    seq.measure("ground-rydberg")
    print("BUILT", json.dumps({
        "index": index, "order": list(seq.register.qubits), "duration": operator.index(seq.get_duration()),
        "sequence": seq.to_abstract_repr(),
    }))
    return seq


def compute_observable(counts):
    histogram = {bits: operator.index(k) for bits, k in counts.items()}
    if histogram != counts:
        raise ValueError("nonintegral counts")
    print("COUNTS", json.dumps(histogram, sort_keys=True))
    return sum(k for bits, k in histogram.items() if bits[0] == "1") / sum(histogram.values())
