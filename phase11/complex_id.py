"""Numerical checks and recovery bounds for COMPLEX.md.

Angles are in radians, sites in big-endian order. Complementary pairs are
represented by words whose first bit is zero. All bounds below use floating
point and solver tolerances. They are diagnostics, not interval certificates.
"""

from itertools import product
import json
from math import comb

import numpy as np
from scipy import sparse
from scipy.optimize import linear_sum_assignment, linprog


def phase_matrix(angles):
    """Return exp(i chi) for a settings-by-sites array of local angles."""
    theta = np.asarray(angles, dtype=float)
    if theta.ndim != 2 or not np.isfinite(theta).all() or theta.shape[1] < 2:
        raise ValueError("expected finite angles with at least two sites")
    n = theta.shape[1]
    bits = (np.arange(1 << (n - 1))[:, None] >> np.arange(n - 1, -1, -1)) & 1
    return np.exp(1j * theta @ (1 - 2 * bits).T)


def _real_map(E):
    return 2 * np.hstack((E.real, -E.imag))


def linear_bounds(E, radii, weights, epsilon, sides=64):
    """Bracket scalar minimax risk using a regular polygon on each disk.

    E is the complex phase matrix (optional row attenuation for the X
    submodel). radii and weights have one entry per representative.
    epsilon is a scalar TV radius or one per setting. The objective uses
    Re(vdot(weights, d)). Return lower, upper, primal and dual candidates.
    """
    E = np.asarray(E, dtype=complex)
    r = np.asarray(radii, dtype=float)
    w = np.asarray(weights, dtype=complex)
    if E.ndim != 2 or not np.isfinite(E).all():
        raise ValueError("expected a finite matrix")
    m, count = E.shape
    eps = np.broadcast_to(np.asarray(epsilon, dtype=float), (m,))
    if (r.shape != (count,) or w.shape != (count,) or not count
            or not np.isfinite(w).all() or not np.isfinite(r).all()
            or np.any(r < 0) or not np.isfinite(eps).all() or np.any(eps < 0)
            or not isinstance(sides, int) or sides < 3):
        raise ValueError("invalid dimensions, radii, weights or polygon size")

    phi = 2 * np.pi * np.arange(sides) / sides
    normals = np.column_stack((np.cos(phi), np.sin(phi)))
    disks = sparse.kron(normals, sparse.eye(count), format="csr")
    B = _real_map(E)
    constraints = sparse.vstack((B, -B, disks), format="csr")
    limits = np.concatenate((2 * eps, 2 * eps, np.tile(r, sides)))
    result = linprog(-np.r_[w.real, w.imag], A_ub=constraints, b_ub=limits,
                     bounds=(None, None), method="highs",
                     options={"primal_feasibility_tolerance": 1e-9,
                              "dual_feasibility_tolerance": 1e-9})
    if not result.success:
        raise RuntimeError(result.message)
    # Shrink the circumscribed polygon into the disk. Use only slab
    # multipliers to evaluate the original disk dual independently.
    d = (result.x[:count] + 1j * result.x[count:]) * np.cos(np.pi / sides)
    multipliers = result.ineqlin.marginals
    lam = multipliers[m:2*m] - multipliers[:m]
    lower = np.vdot(w, d).real
    upper = r @ np.abs(w - 2 * E.conj().T @ lam) + 2 * eps @ np.abs(lam)
    if (np.any(np.abs(d) > r + 1e-8)
            or np.any(np.abs((E @ d).real) > eps + 1e-8)
            or lower > upper + 1e-8 or upper > -result.fun + 1e-8):
        raise ArithmeticError("primal or dual residual above tolerance")
    return float(lower), float(upper), d, lam


def modulus_bounds(E, radii, target, epsilon, sides=64, directions=32):
    """Bracket modulus risk by sampling projection angles over a half turn."""
    if not isinstance(directions, int) or directions < 2:
        raise ValueError("at least two directions required")
    if not 0 <= target < len(radii):
        raise ValueError("invalid target")
    w = np.zeros(len(radii), dtype=complex)
    lo = hi = 0.
    for angle in np.arange(directions) * np.pi / directions:
        w[target] = np.exp(1j * angle)
        a, b, _, _ = linear_bounds(E, radii, w, epsilon, sides)
        lo, hi = max(lo, a), max(hi, b)
    cap = float(radii[target]) / 2
    return min(cap, lo), min(cap, hi / np.cos(np.pi / (2 * directions)))


def decoder(nodes):
    """K=n+1 complex Lagrange weights for the top Fourier coefficient."""
    b = np.asarray(nodes, dtype=float)
    if b.ndim != 1 or len(b) < 3 or not np.isfinite(b).all():
        raise ValueError("expected at least three finite nodes")
    differences = -np.expm1(-2j * (b[:, None] - b[None, :]))
    np.fill_diagonal(differences, 1)
    if np.min(np.abs(differences)) < 1e-13:
        raise ValueError("numerically coincident nodes modulo pi")
    return np.exp(-1j * (len(b) - 1) * b) / differences.prod(axis=1)


def product_witnesses(azimuth, polar):
    """Construct Section 4 right inverses for nonsingular tilted menus.

    Input shape is (n+1, n) in radians. Row j of the output contains the
    representative antidiagonal entries of D_j. The assignment step takes
    polynomial time. Materializing all antidiagonal entries is exponential.
    """
    theta = np.asarray(azimuth, dtype=float)
    tilt = np.asarray(polar, dtype=float)
    if (theta.ndim != 2 or tilt.shape != theta.shape
            or not np.isfinite(tilt).all() or not np.isfinite(theta).all()
            or np.any(tilt < 0) or np.any(tilt > np.pi)):
        raise ValueError("invalid angles or shapes")
    K, n = theta.shape
    if n < 2 or K != n + 1:
        raise ValueError("expected n+1 settings for n>=2")
    g = np.sin(tilt).prod(axis=1)
    if np.min(g) < 1e-13:
        raise ValueError("nearly zero transverse projection")
    factors = np.empty(K)
    axes = np.empty_like(theta)
    for j in range(K):
        others = np.delete(theta, j, axis=0)
        magnitudes = np.abs(np.sin(theta[j] - others))
        if np.min(magnitudes) < 1e-13:
            raise ValueError("numerically coincident local axes modulo pi")
        rows, sites = linear_sum_assignment(np.log(magnitudes))
        chosen = others[rows, sites]
        axes[j, sites] = chosen + np.pi/2
        factors[j] = g[j] * np.sin(theta[j, sites] - chosen).prod()
    return phase_matrix(axes).conj() / ((2**n) * factors[:, None])


def _density(p, z):
    rho = np.diag(p).astype(complex)
    idx = np.arange(len(z))
    rho[idx, -1-idx] = z
    rho[-1-idx, idx] = np.conj(z)
    if np.linalg.eigvalsh(rho).min() < -1e-10:
        raise ArithmeticError("nonpositive witness")
    return rho


def _probabilities(rho, angles, polar=None):
    U = np.ones((1, 1))
    if polar is None:
        polar = np.full(len(angles), np.pi/2)
    for angle, tilt in zip(angles, polar, strict=True):
        v = np.exp(-1j * angle)
        c, s = np.cos(tilt/2), np.sin(tilt/2)
        U = np.kron(U, np.array([[c, s*v], [s, -c*v]]))
    return np.sum((U @ rho) * U.conj(), axis=1).real


def _check(condition):
    if not condition:
        raise AssertionError("numerical check failed")


def _rank_tests(n, rng):
    K = n + 1
    b = np.arange(K) * np.pi / K + rng.uniform(-.05, .05, K)
    a = rng.uniform(-1, 1, n)
    angles = a[None, :] + b[:, None]
    targets = np.eye(2**n)[[0, 2**(n-1)]]
    psi = a.sum() + b[:-1].sum() + K * np.pi / 2

    def missing(theta, rows):
        B = _real_map(phase_matrix(theta))
        return np.linalg.matrix_rank(np.vstack((B, rows))) - np.linalg.matrix_rank(B)

    fixed = np.array([np.cos(psi), -np.sin(psi)]) @ targets
    _check(missing(angles, targets) == 0)
    _check(missing(angles[:-1], fixed) == 0)
    _check(missing(angles[:-1], targets) == 1)
    angles[0, 0] += .17
    _check(missing(angles, targets) > 0)
    _check(missing(angles[:-1], fixed) == 1)

    # Direct parity calculation even for a non-X pure state.
    v = rng.normal(size=2**n) + 1j * rng.normal(size=2**n)
    rho = np.outer(v, v.conj()) / np.vdot(v, v)
    z = np.diag(np.fliplr(rho))[:2**(n-1)]
    signs = np.array([(-1)**j.bit_count() for j in range(2**n)])
    direct = [signs @ _probabilities(rho, theta) for theta in angles]
    np.testing.assert_allclose(direct, 2*(phase_matrix(angles) @ z).real, atol=1e-12)


def _grid_test(b):
    K = len(b)
    n = K - 1
    lam = decoder(b)
    signs = np.array(list(product((-1, 1), repeat=K)))
    values = np.abs(signs @ lam)
    s = signs[values.argmax()]
    R = values.max()
    _check(R >= 1 / (K * np.sin(np.pi / (2 * K))) - 1e-12)
    V = np.exp(1j * np.outer(b, n - 2 * np.arange(K)))
    C = np.linalg.solve(V, s)
    np.testing.assert_allclose(abs(C[0]), R, rtol=1e-8)
    np.testing.assert_allclose(lam @ V, np.eye(K)[0], atol=1e-8)
    _check(all(abs(c) <= R * comb(n, j) * (1 + 1e-8) for j, c in enumerate(C)))

    r = 2.**-n
    p = np.full(2**n, r)
    entries = np.array([C[x.bit_count()] / comb(n, x.bit_count())
                        for x in range(2**(n-1))])
    for eps in (r / (8 * R), r / R):
        d = entries * min(2 * eps, r / (2 * R))
        plus, minus = d.copy(), -d.copy()
        plus[0], minus[0] = 2*d[0], 0
        rho, sigma = _density(p, plus), _density(p, minus)
        error = (abs(rho[0, -1]) - abs(sigma[0, -1])) / 2
        np.testing.assert_allclose(error, min(r / 2, 2 * eps * R), rtol=1e-8)
        for node in b:
            theta = np.full(n, node)
            tv = np.linalg.norm(_probabilities(rho - sigma, theta), ord=1) / 2
            np.testing.assert_allclose(tv, min(2 * eps, r / (2 * R)), atol=1e-12)
    return float(R)


def _assignment_test(theta, tilt):
    """Compare product witnesses against complete tilted outcome tables."""
    K, n = theta.shape
    r = 2.**-n
    p = np.full(2**n, r)
    c = 1 / (K * np.sin(np.pi / (2 * K)))
    witnesses = product_witnesses(theta, tilt)
    E = phase_matrix(theta) * np.sin(tilt).prod(axis=1)[:, None]
    np.testing.assert_allclose(2*(E @ witnesses.T).real, np.eye(K), atol=1e-8)
    lam = witnesses[:, 0]
    _check(np.mean(np.log(np.abs(lam))) >= -np.log(K) - 1e-10)
    signs = np.array(list(product((-1, 1), repeat=K)))
    values = np.abs(signs @ lam)
    R = values.max()
    _check(R >= c * np.abs(lam).sum() - 1e-10)
    for eps in (r / (8 * R), r / (3 * c)):
        a = min(r/2, 2 * eps * R, c * r)
        d = (a / R) * (signs[values.argmax()] @ witnesses)
        plus, minus = d.copy(), -d.copy()
        plus[0], minus[0] = 2*d[0], 0
        rho, sigma = _density(p, plus), _density(p, minus)
        np.testing.assert_allclose(abs(rho[0, -1]) / 2, a, atol=1e-12)
        for azimuth, polar in zip(theta, tilt, strict=True):
            tv = np.linalg.norm(_probabilities(rho - sigma, azimuth, polar), 1) / 2
            np.testing.assert_allclose(tv, a / R, atol=1e-12)
            _check(tv <= 2 * eps + 1e-12)
    return R


def verify():
    """Run reproducible diagnostics for the written theorems."""
    rng = np.random.default_rng(411)
    grids = {}
    for n in range(2, 8):
        _rank_tests(n, rng)
        K = n + 1
        regular = np.arange(K) * np.pi / K
        grids[n] = dict(regular=_grid_test(regular),
                        perturbed=_grid_test(regular + rng.uniform(-.1, .1, K)),
                        short_arc=_grid_test(regular * 2 / n))
        np.testing.assert_allclose(grids[n]["regular"],
                                   1 / (K * np.sin(np.pi / (2*K))), atol=1e-12)

    # For 0101, global rotations hide imaginary coherence. Reversing the
    # scan on the ones exposes the target. Compare with the LP bounds.
    grid = (np.arange(5) * np.pi / 5)[:, None]
    common = phase_matrix(grid * np.ones(4))
    signed = phase_matrix(grid * [1, -1, 1, -1])
    r = np.full(8, 1/16)
    w = 1j * np.eye(8)[5]
    np.testing.assert_allclose(linear_bounds(common, r, w, 0)[1], r[5], atol=1e-10)
    np.testing.assert_allclose(linear_bounds(signed, r, w, 0)[1], 0, atol=1e-10)
    intervals = {}
    for name, E in (("regular", signed), ("partial", signed[:-1]),
                    ("global", common)):
        lo, hi = modulus_bounds(E, r, 5, .003)
        truth = .006 * grids[4]["regular"] if name == "regular" else r[5]/2
        _check(lo - 1e-8 <= truth <= hi + 1e-8)
        _check(hi - lo <= .003 * truth)
        intervals[name] = [float(lo), float(hi)]

    # With all competing radii zero the sharp constant depends only on
    # the spacing of the total phases, even below the usual setting count.
    sparse_radii = np.zeros(8)
    sparse_radii[5] = .5
    for J in (2, 3, 5):
        angles = np.arange(J)[:, None] * np.pi / (4 * J) * [1, -1, 1, -1]
        lo, hi = modulus_bounds(phase_matrix(angles), sparse_radii, 5, .003)
        truth = .003 / np.cos(np.pi / (2 * J))
        _check(lo - 1e-8 <= truth <= hi + 1e-8)
        _check(hi - lo <= .004 * truth)
        intervals[f"sparse_{J}"] = [float(lo), float(hi)]

    mixed = phase_matrix(rng.normal(size=(6, 4)))
    p = rng.dirichlet(np.ones(16))
    radii = np.sqrt(p[:8] * p[::-1][:8])
    eps = np.linspace(0, .01, 6)
    w = rng.normal(size=8) + 1j * rng.normal(size=8)
    lo, hi, d, _ = linear_bounds(mixed, radii, w, eps)
    _density(p, d)
    _check(hi - lo <= .002 * hi)
    # Exercise nonadditive azimuths, tilted axes, and site reversals.
    tested = 0
    for n in range(2, 7):
        K = n + 1
        b = np.arange(K) * np.pi / K
        theta = b[:, None] + rng.uniform(-1, 1, n)
        flat = np.full_like(theta, np.pi / 2)
        R = _assignment_test(theta, flat)
        np.testing.assert_allclose(R, grids[n]["regular"], atol=1e-12)
        theta[:, 0] *= -1
        _assignment_test(theta, flat)
        tested += 2
        for _ in range(5):
            shuffled = np.column_stack([rng.permutation(b) for _ in range(n)])
            shuffled += rng.uniform(-.12, .12, theta.shape)
            _assignment_test(shuffled, flat + rng.uniform(-.5, .5, theta.shape))
            tested += 1
    return {"seed": 411, "assignment_menus": tested, "signed_sum_norms": grids,
            "modulus_intervals": intervals, "mixed_linear_interval": [lo, hi]}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2, allow_nan=False))
