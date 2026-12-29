"""Paired exact deterministic oracles. The mask's low bit is site zero."""
from itertools import combinations
from functools import lru_cache


@lru_cache(maxsize=12)
def designs(n):
    if type(n) is not int or not 1 <= n <= 12:
        raise ValueError("supported width 1..12")
    supports = tuple(sum(1 << i for i in subset)
                     for d in (1, 2) for subset in combinations(range(n), d))
    cuts = tuple(sum(1 << i for i, mask in enumerate(supports) if mask & x == mask)
                 for x in range(1 << n))
    return supports, cuts


def _check(n, budget):
    if type(n) is not int or not 1 <= n <= 12:
        raise ValueError("supported width 1..12")
    if type(budget) is not int or budget < 0:
        raise ValueError("nonnegative integer call budget required")


def _bit(x):
    if type(x) is not int or x not in (0, 1):
        raise ValueError("binary scalar required")
    return x


def verify(n, transcript, *, promised=False):
    """Check observations independently by direct AND, without search state.

    Conditional equality requires externally justified class membership for
    both sides. A witness is unconditional for the two recorded query values.
    """
    _check(n, 0)
    if type(promised) is not bool:
        raise TypeError("explicit Boolean promise required")
    observed = {}
    witness = None
    for x, left, right in transcript:
        if type(x) is not int or not 0 <= x < (1 << n) or x in observed:
            raise ValueError("invalid or duplicate input")
        observed[x] = (_bit(left), _bit(right))
        if left != right and witness is None:
            witness = x
    if witness is not None:
        return "different", witness
    if len(observed) == 1 << n:
        return "equal", None
    if promised:
        possible = [s for s in range(1, 1 << n) if s.bit_count() <= 2 and
                    all(int(x & s == s) == a for x, (a, _) in observed.items())]
        if not possible:
            return "inconsistent", None
        if len(possible) == 1:
            return "conditional", possible[0]
    return "inconclusive", None


def compare(n, reference, candidate, budget, *, promised=False, fixed=None):
    """Minimax bisection of the remaining joint agreement hypotheses.

    A pair costs two calls. An unpromised comparison keeps searching for a
    direct discrepancy after hypotheses run out. No unqueried reference data.
    """
    _check(n, budget)
    if type(promised) is not bool:
        raise TypeError("explicit Boolean promise required")
    hypotheses, cuts = designs(n)
    live = (1 << len(hypotheses)) - 1
    transcript = []
    remaining = set(range(1 << n))
    sequence = iter(fixed) if fixed is not None else None
    while remaining and 2*len(transcript)+2 <= budget:
        if promised and live.bit_count() <= 1:
            break
        if sequence is not None:
            x = next(sequence, None)
            if x is None:
                break
        else:
            size = live.bit_count()

            def rank(mask):
                yes = (live & cuts[mask]).bit_count()
                return abs(size - 2*yes), abs(n-2*mask.bit_count()), mask

            x = min(remaining, key=rank)
        if type(x) is not int or x not in remaining:
            raise ValueError("invalid design")
        remaining.remove(x)
        left, right = _bit(reference(x)), _bit(candidate(x))
        transcript.append((x, left, right))
        if left != right:
            break
        live &= cuts[x] if left else ~cuts[x]
    status, evidence = verify(n, transcript, promised=promised)
    return dict(status=status, evidence=evidence, calls=2*len(transcript), trace=transcript)
