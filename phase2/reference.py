"""Exact iid Bernoulli preparation reference for the Pulser #1179 replay.

The oracle assumes independent identical sites and ideal readout. It does not
estimate parameters from samples or make claims about arbitrary noisy states.
"""
from fractions import Fraction
from math import comb


def probability(n: int, p: Fraction, k: int) -> Fraction:
    """Return P(X >= k) for X binomial(n, p) using integer multiplicities.

    For p = a/b, each specific string of weight j has probability
    a**j * (b-a)**(n-j) / b**n. There are comb(n, j) such strings.
    Intended for small registers. Neither float conversion nor random draws
    enter the calculation. An empty register has weight zero.
    """
    if type(n) is not int or type(k) is not int or not isinstance(p, Fraction):
        raise TypeError("expected integer n, Fraction p, integer k")
    if n < 0 or not 0 <= p <= 1:
        raise ValueError("n must be nonnegative and p in [0, 1]")
    if k <= 0:
        return Fraction(1)
    if k > n:
        return Fraction(0)
    a, b = p.numerator, p.denominator
    favorable = sum(comb(n, j) * a**j * (b - a)**(n - j)
                    for j in range(k, n + 1))
    return Fraction(favorable, b**n)
