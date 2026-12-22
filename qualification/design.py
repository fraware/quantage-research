"""Prospective feasibility under iid families and a nested accept-only filter.

One prespecified artifact per independent family. A removed artifact of unknown
correctness counts against retention, never in favor of error reduction.
Use integer binomial tails for all threshold decisions. No dataset is loaded.
"""
from math import comb
from fractions import Fraction


def weights(n, percent):
    """Numerators of Binomial(n, percent/100), common denominator 100**n."""
    return [comb(n, i) * percent**i * (100 - percent)**(n-i) for i in range(n+1)]


def cutoff(n, percent, upper):
    """First count in a one-sided rejection region, or None if empty."""
    mass = weights(n, percent)
    total = 0
    boundary = None
    for i in (range(n, -1, -1) if upper else range(n+1)):
        total += mass[i]
        if 60 * total >= 100**n:  # strict one-sided alpha = 0.05/3
            break
        boundary = i
    return boundary


def plan(n, removed=15, lost=1, served=70):
    """Lower bound on joint power by union bound, no endpoint independence."""
    if type(n) is not int or not 1 <= n <= 2000:
        raise ValueError("use 1 to 2000 families")
    rates = (removed, lost, served)
    if any(type(r) is not int or r < 0 for r in rates) or sum(rates) > 100:
        raise ValueError("expected disjoint integer percentages totaling at most 100")
    bounds = []
    failures = 0
    for null, rate, upper in zip((5, 5, 50), rates, (True, False, True), strict=True):
        k = cutoff(n, null, upper)
        bounds.append(k)
        if k is None:
            failures += 100**n
        else:
            mass = weights(n, rate)
            failures += sum(mass[:k] if upper else mass[k+1:])
    return tuple(bounds), max(Fraction(0), 1 - Fraction(failures, 100**n))


if __name__ == "__main__":
    for size in (12, 79, 80, 100, 200, 300, 400, 500):
        limits, power = plan(size)
        print(size, limits, f"{float(power):.6f}")
