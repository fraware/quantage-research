"""One-sided certificates for a plus checkerboard, under ideal measurement."""
from fractions import Fraction


def _probability(p):
    if type(p) not in (Fraction, int) or not 0 <= p <= 1:
        raise ValueError("expected exact probability")
    return Fraction(p)


def _width(n):
    if type(n) is not int or n < 4 or n % 4:
        raise ValueError("ring size must be a positive multiple of four")


def score_bound(n, score, *, minus_upper=1, cyclic_invariant=False):
    """Lower bound on plus-state fidelity from a population score and leakage.

    minus_upper bounds projection onto the antisymmetric checkerboard. A
    translation-invariant density operator alone does not force it to zero.
    """
    _width(n)
    if type(cyclic_invariant) is not bool:
        raise TypeError("explicit Boolean symmetry flag required")
    if type(score) not in (int, Fraction) or not -1 <= score <= n+1:
        raise ValueError("expected a population score in [-1,n+1]")
    gap = Fraction(4) if cyclic_invariant else Fraction(4*(n-1), n)
    return max(Fraction(), 1-(n+1-score)/gap-_probability(minus_upper))


def _frequency(hist, n, accept):
    if type(hist) is not dict:
        raise ValueError("plain histogram required")
    good = count = 0
    for word, multiplicity in hist.items():
        if (type(word) is not str or len(word) != n or set(word)-set("01") or
                type(multiplicity) is not int or multiplicity < 0):
            raise ValueError("malformed binary record")
        count += multiplicity
        if accept(word):
            good += multiplicity
    if not count:
        raise ValueError("empty measurement")
    return Fraction(good, count), count


def two_settings(n, z, x, *, delta=Fraction(1, 100)):
    """Fixed-sample, independent shots per setting from the same state.

    In X, bit one denotes the minus eigenvalue. No optional stopping.
    Use an upward-rounded rational Hoeffding radius for each frequency.
    """
    from math import isqrt
    _width(n)
    delta = _probability(delta)
    if not 0 < delta < 1:
        raise ValueError("failure probability must be interior")
    p,m = _frequency(z, n, lambda s: s in ("01"*(n//2), "10"*(n//2)))
    q,k = _frequency(x, n, lambda s: s.count("1") % 2 == 0)
    exponent = (2//delta).bit_length()

    def radius(shots):
        scale = 10**12
        return Fraction(isqrt((7*exponent*scale**2)//(20*shots))+1,scale)

    return max(Fraction(), p+q-1-radius(m)-radius(k))
