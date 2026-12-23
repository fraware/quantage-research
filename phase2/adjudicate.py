"""Frozen SAMPLING-01 decisions on JSON-compatible, per-call observations.

The caller is responsible for execution provenance, RNG setup and recording
environment failures separately. A sampler exception is a scientific failure.
Incomplete logs cannot be interpreted as measured sampler failures.
"""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path

from phase2.reference import probability


CONTRACT_SHA256 = "e9dafa5d8aa1288ceb3d9236df451afeebb24c16bfda8f19ff3e43eaf3e2e5ef"
# Each case specifies (register width, number of calls, shots per call).
_CASES = {"tail": (8, 2000, 1), "uniform1": (10, 1, 1), "uniform2": (10, 1, 2)}


def _valid(histogram: object, width: int, shots: int) -> bool:
    return (
        isinstance(histogram, dict)
        and all(isinstance(bits, str) and len(bits) == width
                and set(bits) <= {"0", "1"} and type(count) is int and count >= 0
                for bits, count in histogram.items())
        and sum(histogram.values()) == shots
    )


def judge(records: dict) -> dict[str, str]:
    """Score each case separately. Reject missing, extra or malformed logs."""
    if sha256(Path(__file__).with_name("contract.md").read_bytes()).hexdigest() != CONTRACT_SHA256:
        raise ValueError("SAMPLING-01 contract digest mismatch")
    if not isinstance(records, dict) or records.keys() != _CASES.keys():
        raise ValueError("expected exactly tail, uniform1 and uniform2")
    verdicts = {}
    for case, (width, calls, shots) in _CASES.items():
        data = records[case]
        if isinstance(data, dict):
            error = data.get("error")
            if (data.keys() != {"error"} or not isinstance(error, str)
                    or not all(part.isidentifier() for part in error.split("."))):
                raise ValueError(f"{case}: invalid sampler exception record")
            verdicts[case] = "fail"
            continue
        if not isinstance(data, list) or len(data) != calls:
            raise ValueError(f"{case}: expected {calls} per-call observations")
        valid = all(_valid(row, width, shots) for row in data)
        if valid and case == "tail":
            hits = sum(count for row in data for bits, count in row.items()
                       if bits.count("1") >= 3)
            target = probability(width, Fraction(1, 10), 3)
            valid = abs(Fraction(hits, calls * shots) - target) < Fraction(1, 50)
        verdicts[case] = "pass" if valid else "fail"
    return verdicts
