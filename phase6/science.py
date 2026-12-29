"""Static inference and a separate pinned replay for three Pulser notebook cells.

Only the replay function executes reviewed, digest-bound cells.
Inference never imports a notebook. Exact coefficients represent the decimal
source model. See SCIENCE.md for conventions and numerical trust boundaries.
"""
import ast
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import isclose, prod
from pathlib import Path
import sys
from types import SimpleNamespace


# Original notebook titles and zero-based cell indices at Pulser 3c76eddc.
MATRIX = ("applications/QAOA and QAA to solve a QUBO problem", 5)
COST = (MATRIX[0], 33)
NEEL = ("quantum_simulation/Bayesian Optimisation for antiferromagnetic state preparation", 20)
HITS = ("quantum_simulation/Shadow estimation for VQS", 41)
TERMS = (HITS[0], 73)
ENERGY = (HITS[0], 74)
DIGEST = {
    MATRIX: "021b4940a005119549e117942531f48efc6beca7ad113b42d46f380df7650026",
    COST: "1859be17599e4b6d84bb01223ed61b5d32581fb466117402a074087a408c1f45",
    NEEL: "83964285d0e3179c6b3dd470fb82bbb4b20970497a2b4c8e3b0312d48a623e9e",
    HITS: "7b80076e8dbc8bdc1382601c9465822c74b3657aa4e895231e5d456bc7ab9bf1",
    TERMS: "4edc3bd8c2b9bb9ec8e7ecbaf66b56d914329447ffd038eddbfe2eae90fe5c81",
    ENERGY: "704eb09d64556f02be8477d8f6fedd992e75d0d6ee82045287458e8b00979681",
}


def _verify(key, source):
    if type(source) is not str or sha256(source.encode()).hexdigest() != DIGEST[key]:
        raise ValueError(f"unreviewed Pulser cell {key}")


def _literal(src, node):
    """Read signed decimal literals without going through binary floating point."""
    value = ast.literal_eval(node)
    if type(value) not in (int, float):
        raise ValueError("expected numeric literal")
    return Fraction(ast.get_source_segment(src, node))


def infer(cells, n):
    """Produce canonical weighted moment, covariance and Pauli expansions."""
    if type(n) is not int or n % 2 or not 2 <= n <= 256:
        raise ValueError("expected even ring width 2..256")
    for key in (COST, NEEL, HITS, ENERGY):
        _verify(key, cells[key])
    for key in (MATRIX, TERMS):
        if type(cells[key]) is not str or len(cells[key]) > 8192:
            raise ValueError("invalid or oversized coefficient cell")
    matrix = cells[MATRIX]
    tree = ast.parse(matrix)
    [assignment] = tree.body
    if not (isinstance(assignment, ast.Assign) and len(assignment.targets) == 1
            and ast.unparse(assignment.targets[0]) == "Q"
            and isinstance(assignment.value, ast.Call)
            and ast.unparse(assignment.value.func) == "np.array"
            and len(assignment.value.args) == 1 and not assignment.value.keywords
            and isinstance(assignment.value.args[0], ast.List)):
        raise ValueError("expected Q = np.array of a literal list")
    rows = assignment.value.args[0].elts
    if not rows or any(not isinstance(row, ast.List) or len(row.elts) != len(rows)
                       for row in rows):
        raise ValueError("matrix must be square")
    # z_i² = z_i. Both orientations of an off-diagonal entry contribute.
    cost = defaultdict(Fraction)
    for i, row in enumerate(rows):
        for j, entry in enumerate(row.elts):
            cost[tuple(sorted({i, j}))] += _literal(matrix, entry)

    neel = cells[NEEL]
    loop = ast.parse(neel).body[-1].body[2]
    scale = _literal(neel, loop.body[-1].value.left.left)
    start, stop = loop.iter.args
    lower = -n // _literal(neel, start.right)
    upper = n // _literal(neel, stop.left.right) + ast.literal_eval(stop.right)
    connected = _ring_weights(n, range(lower, upper), scale)

    data = cells[TERMS]
    coeff, labels = ast.parse(data).body
    for stmt, name in ((coeff, "coeff_non_fact"), (labels, "paulis_str")):
        if not (isinstance(stmt, ast.Assign) and len(stmt.targets) == 1
                and ast.unparse(stmt.targets[0]) == name and isinstance(stmt.value, ast.List)):
            raise ValueError("expected literal coefficient and Pauli lists")
    pauli = defaultdict(Fraction)
    width = None
    for node, label in zip(coeff.value.elts, labels.value.elts, strict=True):
        word = ast.literal_eval(label)
        if (type(word) is not str or not word or set(word)-set("1XYZ")
                or (width is not None and len(word) != width)):
            raise ValueError("invalid or misaligned Pauli word")
        width = len(word)
        pauli[word] += _literal(data, node)
    if not pauli:
        raise ValueError("empty Pauli list")
    return dict(cost), dict(connected), dict(pauli)


def _ring_weights(n, offsets, scale):
    terms = defaultdict(Fraction)
    for k in offsets:
        for i in range(n):
            pair = tuple(sorted((i, (i+k) % n)))
            terms[pair] += Fraction(scale, n) * (-1)**abs(k)
    return dict(terms)


def _histogram(counts, n):
    if (type(counts) is not dict or not counts or
            any(type(s) is not str or len(s) != n or set(s)-set("01") or
                type(c) is not int or c < 0 for s, c in counts.items())):
        raise ValueError("expected nonnegative integer histogram")
    total = sum(counts.values())
    if not total:
        raise ValueError("empty sample")
    return total


def diagonal(terms, counts, n, *, connected=False):
    """Exact weighted diagonal moment or connected two-point functional."""
    mass = _histogram(counts, n)

    def mean(indices):
        return Fraction(sum(c for s, c in counts.items() if
                            all(s[i] == "1" for i in indices)), mass)

    result = Fraction()
    for indices, weight in terms.items():
        term = mean(indices)
        if connected:
            i, j = indices
            term -= mean((i,))*mean((j,))
        result += weight * term
    return result


def pauli_energy(terms, observations):
    """Estimate using a different matching denominator for each Pauli string."""
    rows = tuple(observations)
    n = len(next(iter(terms)))
    if any(len(row) != n or any(axis not in ("X", "Y", "Z") or
                               type(sign) is not int or sign not in (-1, 1)
                               for axis, sign in row) for row in rows):
        raise ValueError("invalid measured word")
    result = Fraction()
    for word, weight in terms.items():
        active = [i for i, ch in enumerate(word) if ch != "1"]
        hits = [prod(row[i][1] for i in active) for row in rows
                if all(row[i][0] == word[i] for i in active)]
        if not hits:
            raise ValueError(f"unobserved term {word}")
        result += weight * Fraction(sum(hits), len(hits))
    return result


def witnesses():
    """Equal mixtures of zero and a second binary preparation."""
    return ("1"*12, "0"*9+"101", "01"*6)


def _compare(actual, expected):
    if not isclose(actual, float(expected), abs_tol=1e-10, rel_tol=1e-12):
        raise AssertionError((actual, expected))


def replay(cells):
    """Execute only the six named, digest-checked cells in a fresh namespace."""
    import numpy as np
    import qutip

    cells = dict(cells)
    for key in DIGEST:
        _verify(key, cells[key])
    cost, connected, pauli = infer(cells, 12)
    env = {"np": np, "qutip": qutip}
    for key in (MATRIX, COST, NEEL, HITS, TERMS, ENERGY):
        source = cells[key]
        _verify(key, source)
        exec(compile(source, str(key), "exec"), env)
    mixed = {format(i, "05b"): i+1 for i in range(32)}
    for counts in [{s: 1} for s in mixed] + [mixed]:
        _compare(env["get_cost"](counts, env["Q"]), diagonal(cost, counts, 5))
    # Each pattern has its own shot count. Incompatible shots must be skipped.
    axes = ["ZZZZ"] + [word for word in pauli if "1" not in word and word != "ZZZZ"]
    for signs in product((-1, 1), repeat=4):
        rows = [list(zip(axis, signs)) for axis in axes]
        rows.extend([list(zip("ZZZZ", (1, -1, 1, -1)))]*2)
        _compare(env["exp_value_JW_non_fact"](rows), pauli_energy(pauli, rows))

    def ket(s):
        return qutip.tensor([qutip.basis(2, int(ch)) for ch in s])
    ring = SimpleNamespace(qubits=range(12))
    values = []
    unique = []
    convention = _ring_weights(12, range(-6, 6), 4)
    for s in witnesses():
        state = (ket("0"*12) + ket(s)).unit()
        expected = diagonal(connected, {"0"*12: 1, s: 1}, 12, connected=True)
        _compare(env["get_neel_structure_factor"](ring, state), expected)
        values.append(str(expected))
        unique.append(str(diagonal(convention, {"0"*12: 1, s: 1}, 12, connected=True)))
    if unique != ["0", "1/3", "3"]:
        raise AssertionError(unique)
    if values != ["1", "1/3", "7/2"]:
        raise AssertionError(values)
    af = (ket("01"*6) + ket("10"*6)).unit()
    _compare(env["get_neel_structure_factor"](ring, af), 13)
    orthogonal = (ket("01"*6) - ket("10"*6)).unit()
    _compare(abs(af.overlap(orthogonal)), 0)
    _compare(env["get_neel_structure_factor"](ring, orthogonal), 13)
    # A product X measurement reads the relative phase on this two-state support.
    flip = qutip.tensor([qutip.sigmax() for _ in range(12)])
    _compare(qutip.expect(flip, af), 1)
    _compare(qutip.expect(flip, orthogonal), -1)
    return dict(qubo_checks=33, pauli_checks=16, ring_checks=5, ring_scores=values,
                orthogonal_af=13, x_parities=[1, -1],
                af=13, once_per_residue=unique, terms=[len(cost), len(connected), len(pauli)])


def load(root):
    cells = {}
    for title in sorted({key[0] for key in DIGEST}):
        notebook = json.loads((root / "tutorials" / (title+".ipynb")).read_bytes())
        for key in DIGEST:
            if key[0] == title:
                cell = notebook["cells"][key[1]]
                if cell["cell_type"] != "code":
                    raise ValueError("missing executable cell")
                cells[key] = "".join(cell["source"])
    return cells


if __name__ == "__main__":
    print(json.dumps(replay(load(Path(sys.argv[1]))), sort_keys=True))
