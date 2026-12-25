"""Reproduce the internal calibration and audit every returned discrepancy."""
from hashlib import sha256
import json
from pathlib import Path

from phase3.separable import solve, signatures
from phase3.trial import collect

ROOT = Path("runs/20261223-phase-iii")


def read(path, digest):
    data = Path(path).read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"changed evidence: {path}")
    return json.loads(data)


def untimed(obj):
    if not isinstance(obj, dict):
        return obj
    return {k: untimed(v) for k, v in obj.items() if k not in ("cpu_ns", "wall_ns")}


def audit():
    cases = read("phase3/internal.json", "73590e8d65095ba7bb325ba640d7cec997141ead7430a33600ce4efb432d1fa6")
    frozen = read(ROOT / "decisions.json", "652914557cb2a837394c857d0994bdd621641ce21e2009f82985668384004b84")
    replay = json.loads(json.dumps(collect(), default=str))
    if untimed(replay) != untimed(frozen):
        raise ValueError("decisions did not reproduce")
    labels = read("phase3/labels.json", "e9684dda4a8f17449833c6cc77b87e964694ca55c6c637c0e04aaa35ca6d3a79")
    if set(labels) != set(frozen["internal"]):
        raise ValueError("unmatched cases")
    totals = {}
    for case in cases:
        key = case["id"]
        truth = labels[key]["truth"]
        different = case["reference"] != case["candidate"]
        if truth != "ambiguous" and truth != ("incorrect" if different else "correct"):
            raise ValueError("adjudication contradicts truth table")
        for arm, row in frozen["internal"][key].items():
            stats = totals.setdefault(arm, dict(correct=0, incorrect=0, ambiguous=0,
                                                inconclusive=0, equal=0, calls=0,
                                                reference_calls=0, cpu_ns=0, wall_ns=0))
            if row["status"] == "different":
                i = row["witness"]
                if (case["reference"][i] == case["candidate"][i]
                        or int(row["expected"]) != int(case["reference"][i])
                        or int(row["observed"]) != int(case["candidate"][i])):
                    raise ValueError("invalid witness")
                stats[truth] += 1
            else:
                stats[row["status"]] += 1
            for metric in ("calls", "reference_calls", "cpu_ns", "wall_ns"):
                stats[metric] += row[metric]
    bounds = {}
    for n in range(2, 13):
        r = solve(n, 2)
        code = signatures(n, 2, r.probes)
        if len(set(code.values())) != len(code):
            raise ValueError("invalid separating family")
        bounds[n] = [r.lower_bound, r.upper_bound, r.status, r.nodes]
    return {"flags_by_truth_and_costs": totals, "pair_bounds": bounds}


if __name__ == "__main__":
    print(json.dumps(audit(), sort_keys=True, indent=2))
