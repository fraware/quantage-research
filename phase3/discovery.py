"""Exact black-box discovery. Only trusted, deterministic scalar oracles."""
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from math import comb

MAX_POINTS = 65536


def points(n, d):
    """Integer masks. Bit i denotes the ith site in declared order."""
    if type(n) is not int or type(d) is not int or not 0 <= d <= n <= 256:
        raise ValueError("require 0 <= d <= n <= 256")
    if sum(comb(n, k) for k in range(d+1)) > MAX_POINTS:
        raise ValueError("design exceeds configured point limit")
    return [sum(1 << i for i in subset) for k in range(d+1)
            for subset in combinations(range(n), k)]


def exact(value):
    if type(value) not in (Fraction, int):
        raise TypeError("expected an exact scalar")
    return Fraction(value)


def interpolate(n, d, oracle):
    """Boolean lattice inversion. Only recovers globally under the degree promise."""
    values = {mask: exact(oracle(mask)) for mask in points(n, d)}
    for i in range(n):
        bit = 1 << i
        for mask in values:
            if mask & bit:
                values[mask] -= values[mask ^ bit]
    return {k: v for k, v in values.items() if v}


def decode_histogram(n, value):
    """Decode a promised nonempty conjunction or mean from the exact fingerprint."""
    if type(n) is not int or not 2 <= n <= 4096:
        raise ValueError("width outside 2..4096")
    mass = (1 << n) - 1
    deficit = mass * (1 - exact(value))
    if deficit == Fraction(mass, n):
        return "density"
    if deficit.denominator != 1 or not 1 <= deficit <= mass:
        raise ValueError("response outside the promised image")
    return int(deficit)


@dataclass(frozen=True)
class Result:
    status: str
    witness: int | None
    calls: int
    reference_calls: int
    expected: Fraction | None = None
    observed: Fraction | None = None


def discover(n, reference, candidate, budget, *, degree=None):
    """Order inputs by response contrast with the ground state, then sparsity.

    Both functions must be deterministic and total. No source, correction,
    metadata or reference labels for the candidate are inputs. Agreement with
    a degree restriction is conditional on both functions satisfying it.
    """
    if type(budget) is not int or budget < 0:
        raise ValueError("invalid candidate budget")
    masks = points(n, n if degree is None else degree)
    values = {m: exact(reference(m)) for m in masks}
    ranked = sorted(masks, key=lambda x: (-abs(values[x]-values[0]), x.bit_count(), x))
    for index, mask in enumerate(ranked[:budget], 1):
        output = exact(candidate(mask))
        if output != values[mask]:
            return Result("different", mask, index, len(masks), values[mask], output)
    status = "inconclusive" if budget < len(masks) else (
        "equal" if degree is None or degree == n else "equal_under_degree_promise")
    return Result(status, None, min(budget, len(masks)), len(masks))
