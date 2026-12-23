"""Frozen internal replay. The collection stage never opens adjudications."""
import json
from pathlib import Path
import sys
import time

from phase4.adaptive import compare, designs


def measure(n, lhs, rhs, promised):
    methods = {"adaptive": None, "enumeration": range(1 << n)}
    if promised:
        rows = json.loads(Path("runs/20261223-phase-iii/pairs.json").read_bytes())["designs"][str(n)]
        methods["separating"] = [int(s[::-1], 2) for s in rows]
    else:
        methods["sparse"] = sorted(range(1 << n), key=lambda x: (x.bit_count(), x))
    results = {}
    for method, row in methods.items():
        designs.cache_clear()
        wall, cpu = time.perf_counter_ns(), time.process_time_ns()
        report = compare(n, lhs, rhs, 16, promised=promised, fixed=row)
        results[method] = dict(report, cpu_ns=time.process_time_ns()-cpu,
                               wall_ns=time.perf_counter_ns()-wall)
    return results


def collect():
    def function(s):
        return lambda x: int(x & s == s)

    def table(s):
        return lambda x: int(s[x])

    constrained, general = {}, {}
    for case in json.loads(Path("phase4/internal.json").read_bytes()):
        n = case["n"]
        for mask in (case["left"], case["right"]):
            if not (0 < mask < 1 << n and mask.bit_count() <= 2):
                raise ValueError("violated structural promise")
        constrained[case["id"]] = measure(n, function(case["left"]), function(case["right"]), True)
    for case in json.loads(Path("phase3/internal.json").read_bytes()):
        general[case["id"]] = measure(case["n"], table(case["reference"]), table(case["candidate"]), False)
    if len(constrained) != 28 or len(general) != 12:
        raise ValueError("incomplete calibration")
    return {"constrained": constrained, "general": general}


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(json.dumps(collect(), sort_keys=True)+"\n")
