"""Require agreement on all per-call outputs, excluding only measured timings."""
import json
from pathlib import Path
import sys


def compare(first, second):
    for name in ("before", "after", "wires"):
        def observations(path):
            rows = json.loads((path / (name+".json")).read_bytes())
            if name == "wires":
                return {k: {b: r["data"] for b, r in v.items()} for k, v in rows.items()}
            return {k: r["data"] for k, r in rows.items()}
        if observations(first) != observations(second):
            raise ValueError(f"{name}: results differ from the frozen run")
    print("All recorded sampling calls and circuit histograms reproduced")


if __name__ == "__main__":
    compare(Path(sys.argv[1]), Path(sys.argv[2]))
