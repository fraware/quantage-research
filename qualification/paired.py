"""Conservative accounting on a frozen manifest, one artifact per iid family."""
from dataclasses import dataclass
from enum import Enum

from qualification.design import cutoff


class Truth(Enum):
    CORRECT = "correct"
    WRONG = "wrong"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class Decision:
    native: bool
    retained: bool
    truth: Truth


@dataclass(frozen=True)
class Score:
    n: int
    removed_wrong: int
    possible_lost_correct: int
    served_correct: int
    missing: int
    meets_thresholds: bool


def score(manifest: tuple[str, ...], observed: dict[str, Decision]) -> Score:
    """IDs bind a family to one frozen artifact, shared by both arms.

    Each entry absent from the log is charged as a possible lost correct
    answer. Completion and provenance must be audited separately.
    """
    n = len(manifest)
    if (not 1 <= n <= 2000 or any(not isinstance(i, str) or not i.strip()
                                  for i in manifest)
            or len(set(manifest)) != n or observed.keys() - set(manifest)):
        raise ValueError("invalid or unmatched family manifest")
    missing = n - len(observed)
    removed = served = 0
    lost = missing
    for d in observed.values():
        if (not isinstance(d, Decision) or not isinstance(d.truth, Truth)
                or type(d.native) is not bool or type(d.retained) is not bool
                or (d.retained and not d.native)):
            raise ValueError("expected nested Boolean decisions and typed labels")
        if d.retained:
            served += d.truth is Truth.CORRECT
        elif d.native:
            removed += d.truth is Truth.WRONG
            lost += d.truth is not Truth.WRONG
    a, b, c = cutoff(n, 5, True), cutoff(n, 5, False), cutoff(n, 50, True)
    passed = (a is not None and b is not None and c is not None
              and removed >= a and lost <= b and served >= c)
    return Score(n, removed, lost, served, missing, passed)
