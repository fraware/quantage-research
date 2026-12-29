"""Contract check for the Pulser AFM notebook at the pinned 'after' revision."""
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
import json
from math import isclose
from pathlib import Path
import sys
from types import SimpleNamespace

from phase6.science import NEEL, _ring_weights, diagonal


# Zero-based cells, including Markdown. Check both the claim and implementation.
PINS = {
    10: "e99010c8a697e5163a9be2be7f5faf0dad6c2f50c9737ee1ee971b39850a4e96",
    28: "6a3e478f2e8ffe159beac03b4200c59f61b3f81986222dd86116a71d931eaadc",
    29: "7da7a13d4929187b1ec646fef6ac975a6ab717625d19cff8f893d5b01f3f0c4b",
    31: "95b309ac68bb02ba39600d722665f0b1ead3c4c9d6313bf3a9b3d4c89b90f3e4",
    33: "460a1084bca8979e046a041422927cb8ad6edc0f06517476e9f05484fedd21b9",
}

# Cell 10 in units of R, unchanged under translation by register centering.
SQUARE = ((0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2),
          (3, 3), (2, 3), (1, 3), (0, 3), (0, 2), (0, 1))


def spatial(*, positive_only):
    """Two readings of cell 28. Ignore absent displacements with zero pairs."""
    pairs = defaultdict(list)
    for i, (x, y) in enumerate(SQUARE):
        for j, (u, v) in enumerate(SQUARE):
            if i == j or (positive_only and (x <= u or y <= v)):
                continue
            pairs[x-u, y-v].append((i, j))
    result = {}
    for (dx, dy), group in pairs.items():
        for pair in group:
            result[pair] = Fraction(4 * (-1)**(abs(dx)+abs(dy)), len(group))
    return result


def examples():
    yield "one_site", {"0"*12: 1, "1"+"0"*11: 1}
    yield "uniform", {format(i, "012b"): 1 for i in range(4096)}
    yield "opposite_corners", {"0"*12: 1, "100000100000": 1}


def exact(counts):
    """Signed nonzero displacements, positive quadrant and ring, in that order."""
    terms = [spatial(positive_only=False), spatial(positive_only=True),
             _ring_weights(12, range(-6, 7), 4)]
    return [diagonal(t, counts, 12, connected=True) for t in terms]


def source(cells):
    for i, digest in PINS.items():
        cell = cells[i]
        text = "".join(cell["source"])
        kind = "markdown" if i == 28 else "code"
        if cell["cell_type"] != kind or sha256(text.encode()).hexdigest() != digest:
            raise ValueError(f"unreviewed AFM cell {i}")
        if i == 29:
            reviewed = text
    return reviewed


def replay(root):
    import numpy as np
    import qutip

    path = root / "tutorials" / (NEEL[0] + ".ipynb")
    code = source(json.loads(path.read_bytes())["cells"])
    env = {"np": np, "qutip": qutip}
    # Exactly the reviewed definitions, after checking every pin.
    exec(compile(code, str(path) + "#29", "exec"), env)
    register = SimpleNamespace(qubits=SQUARE)
    basis = [qutip.basis(2, b, dtype="CSR") for b in (0, 1)]

    def ket(word):
        return qutip.tensor([basis[int(x)] for x in word])

    output = {}
    for name, counts in examples():
        if name == "uniform":
            state = qutip.tensor([(basis[0]+basis[1]).unit()]*12)
        else:
            state = sum(ket(word) for word in counts).unit()
        actual = env["get_neel_structure_factor"](register, state)
        scores = exact(counts)
        if not isclose(actual, float(scores[2]), rel_tol=1e-12, abs_tol=1e-10):
            raise AssertionError((name, actual, scores))
        output[name] = list(map(str, scores))
    return output


if __name__ == "__main__":
    print(json.dumps(replay(Path(sys.argv[1])), sort_keys=True))
