"""Finite exact probe synthesis for the Phase I observable language."""
from itertools import combinations, product

from quantage.rydberg_contract import Observable, estimate_from_counts


def basis(n):
    if type(n) is not int or not 1 <= n <= 4:
        raise ValueError("supported widths are 1 to 4")
    return sorted(map("".join, product("01", repeat=n)), key=lambda b: (b.count("1"), b))


def observables(order):
    return [Observable("mean_density", ()),
            *(Observable("site_population", (s,)) for s in order),
            *(Observable("pair_coexcitation", pair) for pair in combinations(order, 2))]


def distinguish(order, intended, candidate):
    """First minimum-weight preparation or None for extensional equivalence.

    The implication from basis equality to histogram equality requires the
    linear normalized estimators in this language, never arbitrary callbacks.
    """
    for bits in basis(len(order)):
        a, b = [estimate_from_counts(obs, order, {bits: 1}) for obs in (intended, candidate)]
        if a != b:
            return bits, a, b
    return None


def minimum_suite(order):
    """Exact minimum-cardinality nonadaptive test set modulo equal columns."""
    rows = basis(len(order))
    obs = observables(order)
    values = [[estimate_from_counts(o, order, {bits: 1}) for o in obs] for bits in rows]
    pairs = list(combinations(range(len(obs)), 2))
    masks = [sum(1 << k for k, (i, j) in enumerate(pairs) if row[i] != row[j])
             for row in values]
    goal = 0
    for m in masks:
        goal |= m
    useful = [i for i, mask in enumerate(masks) if mask]
    for size in range(len(useful)+1):
        for selected in combinations(useful, size):
            covered = 0
            for i in selected:
                covered |= masks[i]
            if covered == goal:
                return [rows[i] for i in selected], goal.bit_count()
    raise AssertionError("all rows must cover the union")


def fingerprint(order):
    """One exact histogram separating all supported observables for n=2..4.

    Use count 2**i on the string with only site i unexcited. Complement
    populations identify single powers of two, complement coexcitations
    identify two-power sums. Density has nonintegral complement count.
    This is a deterministic estimator query, not one physical shot.
    """
    n = len(order)
    if n not in (2, 3, 4) or len(set(order)) != n:
        raise ValueError("expected two to four distinct sites")
    counts = {"1"*i + "0" + "1"*(n-i-1): 2**i for i in range(n)}
    decoder = {estimate_from_counts(obs, order, counts): obs for obs in observables(order)}
    if len(decoder) != len(observables(order)):
        raise ValueError("nonidentifying histogram")
    return counts, decoder
