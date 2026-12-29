"""Recompute all decisions before reading labels. Retain original timings."""
import json
from hashlib import sha256
from pathlib import Path

from phase4.trial import collect

RUN = Path("runs/20261223-phase-iv")


def read(path, digest):
    data = path.read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"changed evidence {path}")
    return json.loads(data)


def audit():
    read(Path("phase4/internal.json"), "ca7510f56787b76b016ffe5e3749991da67ce5ee7008fda669240d1665a281a3")
    original = read(RUN / "decisions.json", "c10b7d115a2bc14ca64c9af1922000ea5fd165b7ad8de49bd0550ebefef877ed")
    replay = json.loads(json.dumps(collect()))
    for group, cases in replay.items():
        for key, methods in cases.items():
            for method, result in methods.items():
                for field in ("wall_ns", "cpu_ns"):
                    result[field] = original[group][key][method][field]
    if replay != original:
        raise ValueError("transcript mismatch")
    labels = {"constrained": read(Path("phase4/labels.json"),
                                  (RUN / "commitment.txt").read_text().split()[-1]),
              "general": {k: v["truth"] for k, v in
                          json.loads(Path("phase3/labels.json").read_bytes()).items()}}
    totals = {}
    for group, cases in original.items():
        if labels[group].keys() != cases.keys():
            raise ValueError("incomplete labels")
        totals[group] = {}
        for key, methods in cases.items():
            truth = labels[group][key]
            for method, result in methods.items():
                stats = totals[group].setdefault(method, dict(cpu_ns=0, wall_ns=0, calls=0))
                row = stats.setdefault(truth, dict(calls=0))
                status = result["status"]
                if result["calls"] != 2*len(result["trace"]) or result["calls"] > 16:
                    raise ValueError("budget violation")
                if (truth == "correct" and status == "different" or
                        truth == "incorrect" and status in {"conditional", "equal"}):
                    raise ValueError(f"unsound conclusion on {key}")
                row[status] = row.get(status, 0) + 1
                row["calls"] += result["calls"]
                for metric in ("cpu_ns", "wall_ns", "calls"):
                    stats[metric] += result[metric]
    return totals


if __name__ == "__main__":
    print(json.dumps(audit(), sort_keys=True, indent=2))
