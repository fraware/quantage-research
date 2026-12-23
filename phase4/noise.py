"""Finite precision identification of nonempty AND supports, optionally density.

Inputs are normalized observable means, not deficits. All bounds are rational.
"""
from fractions import Fraction


def _positive(value):
    if type(value) is not int or value <= 0:
        raise ValueError("positive integer required")
    return value


def _unit(value):
    if type(value) not in (int, Fraction) or not 0 <= value <= 1:
        raise ValueError("expected exact rational in [0,1]")
    return Fraction(value)


def _mass(n):
    if not 2 <= _positive(n) <= 4096:
        raise ValueError("require 2 to 4096 sites")
    return (1 << n) - 1


def gap(n, density=False, weighted=True):
    """Minimum L-infinity distance between distinct response vectors."""
    mass = _mass(n)
    if type(density) is not bool or type(weighted) is not bool:
        raise ValueError("flags must be Boolean")
    if not weighted:
        return Fraction(n - 1, n) if density else Fraction(1)
    if not density:
        return Fraction(1, mass)
    remainder = mass % n
    return Fraction(min(remainder, n - remainder), n * mass)


def precision_bits(separation):
    """Least fractional width with grid spacing strictly less than separation."""
    separation = _unit(separation)
    if not separation:
        raise ValueError("zero separation")
    return (separation.denominator // separation.numerator).bit_length()


def decode(n, observations, radius, density=False, weighted=True):
    """Return unique compatible support mask, 'density', or None."""
    gap(n, density, weighted)
    radius = _unit(radius)
    values = tuple(_unit(v) for v in observations)
    if len(values) != (1 if weighted else n):
        raise ValueError("incorrect response vector length")
    density_ok = density and all(abs(v - Fraction(n - 1, n)) <= radius for v in values)
    if weighted:
        mass = _mass(n)
        center = (1 - values[0]) * mass
        low = max(1, (center - mass * radius).__ceil__())
        high = min(mass, (center + mass * radius).__floor__())
    else:
        # Minimum and maximum feasible bitmasks, except for the empty mask.
        low = high = 0
        for i, value in enumerate(values):
            zero_ok = 1 - value <= radius
            one_ok = value <= radius
            if not (zero_ok or one_ok):
                return "density" if density_ok else None
            if one_ok:
                high |= 1 << i
            if not zero_ok:
                low |= 1 << i
        if not low:
            low = (high & -high) if high else 1
    if low > high:
        return "density" if density_ok else None
    return low if low == high and not density_ok else None


def trials(separation, coordinates, delta, bias=0, bits=None):
    """Sufficient independent [0,1] samples per coordinate, fixed design.

    coordinates counts ALL scalar means requiring simultaneous coverage.
    Optional rounding is to nearest multiple of 2**(-bits), endpoints included.
    Return (sample count, certified decoding radius).
    """
    separation, delta, bias = map(_unit, (separation, delta, bias))
    _positive(coordinates)
    if not 0 < delta < 1:
        raise ValueError("require 0 < delta < 1")
    if bits is not None:
        if type(bits) is not int or not 0 <= bits <= 65536:
            raise ValueError("invalid fractional width")
        bias += Fraction(1, 2 << bits)
    margin = separation / 2 - bias
    if margin <= 0:
        raise ValueError("no positive uniform noise margin")
    # k ensures 2^k > 2L/delta. ln(2) < 7/10, so no floating logs.
    k = (2 * coordinates // delta).bit_length()
    epsilon = margin * Fraction(3, 4)
    samples = (Fraction(7 * k, 20) / epsilon**2).__ceil__()
    return samples, bias + epsilon
