"""Independent finite diagnostics for the written adaptive proof in AUDIT.md."""
import json
from itertools import permutations, product
from math import isqrt, factorial
from random import Random

import numpy as np


def rank_certificate(k):
    """Specialize the tangent matrix at an exact primitive root in a finite field."""
    p = 4*k*10007+1
    while any(p % d == 0 for d in range(2, isqrt(p)+1)):
        p += 4*k
    z = next(a for a in range(2, p) if pow(a, 4*k, p) == 1
             and all(pow(a, d, p) != 1 for d in range(1, 4*k)))
    inv = lambda x: pow(x, -1, p)
    cos = lambda j: (pow(z, 2*j, p)+pow(z, -2*j, p))*inv(2) % p
    sin = lambda j: (pow(z, 2*j, p)-pow(z, -2*j, p))*inv(2*pow(z, k, p)) % p
    m = k//2
    rows = []
    for ell in range(k):
        row = []
        for j in range(k):
            val = 0
            for offset in range(-m, m+1):
                d = ell+offset-j
                val += (cos(offset)*cos(d)*inv(sin(d)) if d % k else -sin(offset))
            row.append(val % p)
        assert sum(row) % p == 0
        rows.append(row)
    # Delete one row and column and calculate the determinant without pivot assumptions.
    det = 1
    for j in range(k-1):
        pivot = next(a for a in range(j, k-1) if rows[a][j])
        if pivot != j:
            rows[j], rows[pivot] = rows[pivot], rows[j]
            det = -det
        det = det * rows[j][j] % p
        for a in range(j+1, k-1):
            mul = rows[a][j]*inv(rows[j][j])
            rows[a] = [(x-mul*y) % p for x, y in zip(rows[a], rows[j])]
    assert det
    return dict(K=k, prime=p, root=z, principal_minor=det)


def assignment_checks(n):
    """Check all cyclic completions on a seeded asymmetric integer cost array."""
    rng = Random(n)
    costs = [[rng.randrange(-999, 1000) for _ in range(n)] for _ in range(n)]
    totals = {s: sum(costs[i][j] for i, j in enumerate(s)) for s in permutations(range(n))}
    best = max(totals.values())
    for s, val in totals.items():
        group = sum(best-totals[s[a:]+s[:a]] for a in range(n))
        assert group*factorial(n) == n*(best*factorial(n)-sum(totals.values()))
        assert best-val <= group
    return factorial(n)


def witness_checks(n, seed):
    """Build complementary entries and check both reports by dense matrix traces."""
    rng = np.random.default_rng(seed)
    k, dim = n+1, 2**n
    r = 1/dim
    t = 1e-3
    delta = r*t
    theta = np.arange(k)*np.pi/k + rng.normal(0, 0.002, (n, k))
    theta[:, 0] = 0
    axes = np.array(list(product([1, -1], repeat=n)))

    def entries(angles):
        return np.exp(-1j*(axes @ angles))

    def operator(angles):
        return np.fliplr(np.diag(entries(angles)))

    def build():
        ds = []
        for j in range(k):
            labels = [a for a in range(k) if a != j]
            if j:
                rng.shuffle(labels)
            angles = theta[np.arange(n), labels]
            ds.append(entries(angles+np.pi/2)/np.prod(2*np.sin(theta[:, j]-angles)))
        ops = [operator(col) for col in theta.T]
        errs = [[np.trace(op @ np.fliplr(np.diag(d))) for d in ds] for op in ops]
        assert np.max(np.abs(np.array(errs)-np.eye(k))) < 1e-11
        return np.array(ds), ops

    def check(center, perturbation, ops):
        reports = [np.trace(op @ np.fliplr(np.diag(center))) for op in ops]
        assert max(abs(x) for x in reports[1:n]) < 1e-12
        vals = []
        for sign in (1, -1):
            state = np.eye(dim)*r + np.fliplr(np.diag(center+sign*perturbation))
            assert np.max(abs(state-state.conj().T)) < 1e-12
            assert np.linalg.eigvalsh(state).min() > 0
            for op, report in zip(ops, reports):
                assert abs(np.trace(state @ op)-report) <= delta+1e-12
            vals.append(abs(state[0, -1]))
        return abs(vals[0]-vals[1])/(2*delta)

    ds, ops = build()
    normal = 1j*ds[0, 0]/abs(ds[0, 0])
    candidates = np.array(list(product([-1, 1], repeat=k))) @ ds
    dots = (candidates[:, 0]*normal.conjugate()).real/abs(candidates[:, 0])
    idx = np.argmax(np.where(dots > .1, abs(candidates[:, 0]), -1))
    w = candidates[idx, 0]/abs(candidates[idx, 0])
    lift = theta[np.arange(n), np.arange(1, k)]+np.pi/2
    lift[-1] = -np.angle(w)-lift[:-1].sum()
    center = entries(lift)*delta/dots[idx]
    lift[-1] = -np.angle(normal)-lift[:-1].sum()
    assert abs(np.trace(ops[n] @ np.fliplr(np.diag(center-delta*entries(lift))))) < 1e-12
    gap = check(center, delta*candidates[idx], ops)
    assert abs(gap-abs(candidates[idx, 0])) < 1e-10
    theta[:, 0] = rng.uniform(-0.2, 0.2, n)
    ds, ops = build()
    center = r/2*ds[0]/abs(ds[0, 0])
    aligned = ds[:, 0]*center[0].conjugate()/abs(center[0])
    perturbation = np.sign(aligned.real) @ ds
    gap = check(center, delta*perturbation, ops)
    H, J = abs(aligned.real).sum(), np.sign(aligned.real) @ aligned.imag
    assert gap >= H-8*k**6*t*t*J*J-1e-10


if __name__ == "__main__":
    certificates = [rank_certificate(k) for k in range(3, 32, 2)]
    completed = sum(assignment_checks(n) for n in range(2, 8))
    for n in range(2, 6):
        for seed in range(20):
            witness_checks(n, seed)
    print(json.dumps(dict(rank_certificates=certificates, permutations=completed,
                          paired_witness_trials=80, stress_delta_over_r=0.001), indent=2))
