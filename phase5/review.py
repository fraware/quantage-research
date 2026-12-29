"""Frozen expert aids. Call only independently isolated, labelled adapters."""
from hashlib import sha256
import json
from pathlib import Path

from phase4.adaptive import compare
from phase4.competition import commitment
from phase5.structure import infer, Unsupported, witness

ROOT = Path(__file__).resolve().parents[1]
DESIGN = "runs/20261223-phase-iii/pairs.json"
CAPS = dict(human_ms=1_800_000, cpu_ms=120_000, calls=64)
FILES = (DESIGN, "phase4/adaptive.py", "phase4/competition.py", "phase3/custody.py",
         "phase5/structure.py", "phase5/review.py", "phase5/TRIAL.md",
         "qualification/native_order.py", "quantage/rydberg_contract.py")


def frozen():
    files = {path: sha256((ROOT/path).read_bytes()).hexdigest() for path in FILES}
    data = json.dumps(files, sort_keys=True, separators=(",", ":")).encode()
    return dict(files=files, caps=CAPS, protocol=commitment(data, CAPS))


def investigate(arm, sites, reference, candidate, *, sources=None):
    """One diagnostic pass. Input bit i addresses sites[i] on both adapters.

    Optional sources are two (module_bytes, actual_register_order) tuples.
    Only a custodian can establish that source and adapters actually match.
    """
    if arm not in ("baseline", "assisted"):
        raise ValueError("unrecognized arm")
    if (type(sites) is not tuple or not 2 <= len(sites) <= 12 or
            any(type(x) is not str or not x for x in sites) or len(set(sites)) != len(sites)):
        raise ValueError("expected 2..12 unique labelled sites")
    n = len(sites)
    rows = json.loads((ROOT/DESIGN).read_bytes())["designs"][str(n)]
    fixed = [int(x[::-1], 2) for x in rows]
    if arm == "assisted" and sources is not None:
        try:
            left, right = (infer(*side) for side in sources)
            if set(left.order) != set(sites) or set(right.order) != set(sites):
                raise ValueError("inconsistent register provenance")
            example = witness(left, right)
            if example is None:
                return dict(status="source_agreement", calls=0, trace=[], evidence=sorted(left.support))
            x = sum(1 << sites.index(label) for label, bit in
                    zip(left.order, next(iter(example[0])), strict=True) if bit == "1")
            report = compare(n, reference, candidate, 2, fixed=[x])
            expected = tuple(int(side.estimate(hist)) for side, hist in zip((left, right), example))
            if report["trace"][0][1:] != expected:
                report.update(status="binding_conflict", evidence=None)
            return report
        except Unsupported:
            pass
    return compare(n, reference, candidate, 16, fixed=fixed if arm == "baseline" else None)


if __name__ == "__main__":
    print(json.dumps(frozen(), sort_keys=True, indent=2))
