"""Numerical cross-checks for the written infinitesimal rigidity proof.

No apparatus noise, threshold or formal proof is inferred from these checks.
Angles in radians. All generator projections are evaluated from the product
construction at perturbed settings before differencing.
"""
import json
from itertools import permutations

import numpy as np


def projection(generator, angle):
    return abs(np.real(generator * np.exp(-1j*angle)))


def generators(theta, log_inverse_transverse):
    """Complex target coordinates from all independent product assignments."""
    n, k = theta.shape
    out = []
    for j in range(k):
        columns = np.array(list(permutations(a for a in range(k) if a != j)))
        assigned = theta[np.arange(n), columns]
        denominator = (2*np.sin(theta[:, j] - assigned)).prod(axis=1)
        out.append(np.exp(log_inverse_transverse[j] - 1j*(assigned + np.pi/2).sum(axis=1))
                   / denominator)
    return np.array(out)


def support(theta, q):
    """Fixed limiting directions. Total regular azimuth is a multiple of pi."""
    k = theta.shape[1]
    angles = np.arange(k)*np.pi/k
    return projection(generators(theta, q)[:, :, None], angles)


def moving(theta, q):
    """Average moving support on path A over independent assignments."""
    lam = generators(theta, q)
    angles = np.angle(lam[0])
    # Each projection uses the same assignment as the direction at j=0.
    return (abs(lam[0]).mean()
            + projection(lam[1:, :, None], angles).mean(axis=(1, 2)).sum())


def fourier(k):
    angles = np.arange(k)*np.pi/k
    diffs = angles[:, None] - angles[None, :]
    # Matrix of K dH acting on a common row.
    cot = np.divide(np.cos(diffs), np.sin(diffs),
                    out=np.zeros_like(diffs), where=diffs != 0)
    matrix = abs(np.cos(diffs)) @ cot + np.sign(np.cos(diffs))*np.sin(diffs)
    np.testing.assert_allclose(matrix.sum(axis=1), 0, atol=1e-10)
    assert np.linalg.matrix_rank(matrix, tol=1e-9) == k-1
    for m in range(1, (k+1)//2):
        a = 1/np.sin((2*m+1)*np.pi/(2*k))
        b = 1/np.sin((2*m-1)*np.pi/(2*k))
        expected = 0.5j*(-1)**m*((k-2*m)*(b-a)+a+b)
        mode = np.exp(2j*m*angles)
        np.testing.assert_allclose(matrix @ mode, expected*mode, atol=2e-10, rtol=1e-10)
    return matrix


def scalar(k):
    """Avoid poles by taking midpoints of equal subintervals per grid gap."""
    x = (np.arange(64*k)+0.5)*np.pi/(128*k)
    j = np.arange(1, k)*np.pi/k
    f = (k*abs(np.sin(x)/np.sin(k*x))
         + (np.sin(j)/abs(np.tan(j-x[:, None]))).sum(axis=1))
    assert np.min(f) > 1/np.sin(np.pi/(2*k))
    return len(x)


def linear(k, matrix, rng):
    n = k-1
    c = 1/(k*np.sin(np.pi/(2*k)))
    theta = np.tile(np.arange(k)*np.pi/k, (n, 1))
    q = np.zeros(k)
    step = 1e-6
    support0 = support(theta, q)
    np.testing.assert_allclose(support0.sum(axis=0), c, atol=1e-13)
    # Gauge away the column with label 1. Check that the averaged horizontal
    # row and all assignment-specific off-horizontal derivatives have full
    # column rank. Differences for a single generator suffice by independence.
    cols = []
    for i, j in np.ndindex(theta.shape):
        if j == 1:
            continue
        e = np.zeros_like(theta)
        e[i, j] = step
        d = (support(theta+e, q)-support(theta-e, q))/(2*step)
        mean = d.mean(axis=1).sum(axis=0)
        diffs = (d[:, 1:, 1:]-d[:, :1, 1:]).ravel()
        cols.append(np.r_[mean, diffs])
    assert np.linalg.matrix_rank(np.array(cols), tol=1e-7) == n*n
    for _ in range(16):
        e = rng.normal(size=theta.shape)
        z = rng.uniform(size=k)
        deriv = (support(theta+step*e, step*z)-support(theta-step*e, -step*z))/(2*step)
        dh = deriv.mean(axis=1).sum(axis=0)
        np.testing.assert_allclose(dh.sum(), c*z.sum(), atol=1e-8)
        prior = e.copy()
        prior[:, 0] = 0
        tilt = z[0]/k
        z[0] = 0
        dm = (moving(theta+step*prior, step*z)-moving(theta-step*prior, -step*z))/(2*step)
        np.testing.assert_allclose(dm, dh[0] - tilt, atol=1e-8)
        u = rng.normal(size=k)
        common = (support(theta+step*u, q)-support(theta-step*u, q))/(2*step)
        np.testing.assert_allclose(common.mean(axis=1).sum(axis=0)*k, matrix@u, atol=1e-8)
    return len(cols)


def last_query(k, rng):
    n = k-1
    h = np.pi/k
    theta = np.tile(np.arange(k)*h, (n, 1))
    for _ in range(48):
        a = rng.uniform(-np.pi/2, np.pi/2, size=n)
        theta[:, 0] = a
        q = np.zeros(k)
        q[0] = rng.uniform()
        lam = generators(theta, q)
        # Reconstruct the optimal absolute projection at the limiting prefix.
        direct = projection(lam, np.angle(lam[0, 0])).max(axis=1)
        sin_product = np.prod(2*abs(np.sin(theta[:, 1:]-a[:, None])), axis=1)
        assert direct[0]+1e-11 >= np.exp(q[0]-np.log(sin_product).mean())
        j = np.arange(1, k)*h
        predicted = np.max(np.sin(j)/abs(np.tan(j-a[:, None])), axis=0)/k
        np.testing.assert_allclose(direct[1:], predicted, atol=1e-9, rtol=1e-9)
        assert direct.sum() > 1/(k*np.sin(h/2))
    return 48


if __name__ == "__main__":
    rng = np.random.default_rng(132712)
    result = {"seed":132712, "scalar_evaluations":0, "fourier_modes":0,
              "gauge_fixed_ranks":{}, "last_query_menus":0}
    for size in range(3, 66, 2):
        result["scalar_evaluations"] += scalar(size)
        operator = fourier(size)
        result["fourier_modes"] += size//2
        if size <= 7:
            result["gauge_fixed_ranks"][size] = linear(size, operator, rng)
            result["last_query_menus"] += last_query(size, rng)
    print(json.dumps(result, indent=2))
