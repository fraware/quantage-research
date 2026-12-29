"""Small dense check of the adaptive lower-bound witnesses in ADAPTIVE.md.

Run python -m phase12.adaptive_check with NumPy. The finite examples check
transcript consistency on deliberately chosen menus, not universal quantifiers.
"""
from functools import reduce
from itertools import permutations, product
import json
import math

import numpy as np


def axis(azimuth, polar=np.pi / 2):
    """Single-site Pauli operator with polar angle measured from +Z."""
    off = np.sin(polar) * np.exp(-1j * azimuth)
    return np.array([[np.cos(polar), off], [off.conjugate(), -np.cos(polar)]])


def tensor(terms):
    return reduce(np.kron, terms)


def distribution(basis, state):
    return np.diag(basis.conj().T @ state @ basis).real


def check(angles, polar, probabilities, fraction):
    """Exhaust the assignments and signs for two or three sites."""
    k, n = angles.shape
    assert k == n + 1 and n in (2, 3)
    c = 1 / (k * np.sin(np.pi / (2 * k)))
    r = np.min(np.sqrt(probabilities * probabilities[::-1]))
    delta = fraction * r
    M = r - delta / c
    t = delta / M
    assert 0 < t < 1
    diag = np.diag(probabilities)
    local = [[axis(a, b) for a, b in zip(row, tilt)] for row, tilt in zip(angles, polar)]
    parities = np.array([tensor(row) for row in local])
    bases = [tensor(np.linalg.eigh(op)[1] for op in row) for row in local]
    prefix = [axis(angles[i, i] + np.pi/2) for i in range(n-1)]
    factor = tensor(prefix)[0, -1]

    def lift(u):
        z = u / factor
        return tensor(prefix + [np.array([[0, z], [z.conjugate(), 0]])])

    normal = np.trace(parities[n-1] @ lift(1)).real + 1j*np.trace(parities[n-1] @ lift(1j)).real
    normal /= abs(normal)
    early = [distribution(basis, diag) for basis in bases[:n-1]]
    early.append(distribution(bases[n-1], diag + lift(delta * normal)))
    choices = []
    for j in range(k):
        rows = []
        for perm in permutations(i for i in range(k) if i != j):
            raw = tensor(axis(angles[row, i] + np.pi/2) for i, row in enumerate(perm))
            responses = np.einsum("ijk,kj->i", parities, raw).real
            candidate = raw / responses[j]
            assert np.max(abs(responses / responses[j] - np.eye(k)[j])) < 1e-10
            rows.append(candidate)
        choices.append(rows)
    lambdas = np.array([[row[0, -1] for row in rows] for rows in choices])
    assignments = np.array(list(product(range(math.factorial(n)), repeat=k)))
    signs = np.array(list(product((-1, 1), repeat=k)))
    sums = lambdas[np.arange(k), assignments] @ signs.T
    radius = np.max(abs(sums))
    assert radius >= c - 1e-10
    # Prefer the least transverse maximizing vertex to exercise both cases.
    transverse = abs((sums * normal.conjugate()).real)
    i, j = np.unravel_index(np.argmin(np.where(abs(sums) >= radius - 1e-12, transverse, np.inf)), sums.shape)
    d = sum(choices[h][a]*s for h, (a, s) in enumerate(zip(assignments[i], signs[j])))
    d *= delta / max(1, radius)
    if (normal.conjugate() * d[0, -1]).real < 0:
        d *= -1
    w = d[0, -1] / abs(d[0, -1])
    direction = normal.conjugate() * w
    aligned = direction.real >= t
    if aligned:
        u = delta * w / direction.real
    else:
        u = normal * (delta + 1j * math.copysign(math.sqrt(M*M-delta*delta), direction.imag))
    center = diag + lift(u)
    reports = early + [distribution(bases[-1], center)]
    pair = [center + d, center - d]
    for state in pair:
        assert np.min(np.linalg.eigvalsh(state)) >= -1e-11
        assert np.max(abs(np.diag(state) - probabilities)) < 1e-11
        for basis, report in zip(bases, reports):
            assert abs(sum(report) - 1) < 1e-10 and min(report) > -1e-11
            assert np.sum(abs(distribution(basis, state) - report)) <= delta + 1e-10
    gap = abs(pair[0][0, -1]) - abs(pair[1][0, -1])
    assert gap >= 2*c*delta*np.sqrt((1-t*t)/(1+t*t)) - 1e-10
    if aligned:
        assert gap >= 2*c*delta - 1e-10
    return "collinear" if aligned else "endpoint"


def main():
    rng = np.random.default_rng(1287)
    results = {}
    for n in (2, 3):
        counts = {"collinear": 0, "endpoint": 0}
        for i in range(24):
            angles = np.repeat((np.arange(n+1)*np.pi/(n+1))[:, None], n, axis=1)
            polar = np.full_like(angles, np.pi/2)
            if i >= 8:
                angles += rng.uniform(-0.2, 0.2, angles.shape)
            if i >= 16:
                polar += rng.uniform(-0.7, 0.7, angles.shape)
            p = rng.uniform(0.1, 1.0, 2**n) if i % 2 else np.ones(2**n)
            for fraction in (0.02, 0.30):
                counts[check(angles, polar, p / p.sum(), fraction)] += 1
        results[n] = counts
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
