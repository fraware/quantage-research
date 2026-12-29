"""Balanced block histograms for nonempty conjunctions without density."""
from fractions import Fraction


def design(n, k):
    """Return blocks of (zero mask, multiplicity) pairs, low site first."""
    if type(n) is not int or type(k) is not int or not 1 <= k <= n <= 4096:
        raise ValueError("require 1 <= k <= n <= 4096")
    q, r = divmod(n, k)
    return tuple(tuple((1 << (i*q+min(i, r)+j), 1 << j)
                       for j in range(q + (i < r))) for i in range(k))


def identify(n, k, means, radius):
    """Decode inside the uniform guaranteed radius. Reject inconsistent inputs."""
    blocks = design(n, k)
    if type(radius) not in (Fraction, int) or not 0 <= 2*radius*((1 << len(blocks[0]))-1) < 1:
        raise ValueError("outside guaranteed radius")
    support = 0
    for block, mean in zip(blocks, means, strict=True):
        if type(mean) not in (Fraction, int) or not 0 <= mean <= 1:
            raise ValueError("expected exact rational mean in [0,1]")
        mass = (1 << len(block))-1
        value = (1-mean)*mass
        index = round(value)
        if abs(index-value) > radius*mass:
            return None
        support |= index*block[0][0]
    return support or None
