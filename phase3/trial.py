"""Development only. Discovery sees two scalar functions, never outcome labels."""
from dataclasses import asdict
import json
from pathlib import Path
import sys
import time

from phase3.discovery import Result, discover


def baseline(n, reference, candidate, budget, mode):
    masks = list(range(1 << n))
    if mode == "endpoints":
        masks = [0, (1 << n)-1]
    elif mode == "sparse":
        masks.sort(key=lambda i: (i.bit_count(), i))
    elif mode == "wire":
        if n != 3:
            raise ValueError("fixed circuit only")
        masks = [4] + [m for m in masks if m != 4]
    elif mode != "exhaustive":
        raise ValueError("unknown control")
    for count, mask in enumerate(masks[:budget], 1):
        a, b = reference(mask), candidate(mask)
        if a != b:
            return Result("different", mask, count, count, a, b)
    used = min(budget, len(masks))
    return Result("equal" if used == 1 << n else "inconclusive", None, used, used)


def trial(n, ref, table, historical=False):
    if any(len(s) != 2**n or set(s) - {"0", "1"} for s in (ref, table)):
        raise ValueError("expected binary truth tables")
    methods = ["endpoints", "sparse", "exhaustive", "discovery"]
    if historical:
        methods.append("wire")
    results = {}
    for method in methods:
        def reference(i):
            return int(ref[i])

        def candidate(i):
            return int(table[i])

        wall, cpu = time.perf_counter_ns(), time.process_time_ns()
        args = n, reference, candidate, 8
        decision = discover(*args) if method == "discovery" else baseline(*args, method)
        results[method] = dict(asdict(decision), wall_ns=time.perf_counter_ns()-wall,
                               cpu_ns=time.process_time_ns()-cpu)
    return results


def historical():
    path = Path("runs/20261223-phase-ii-history/raw/wires.json")
    data = json.loads(path.read_bytes())
    # Only output histograms are passed to the discovery adapter.
    def table(rows):
        bits = []
        for x in range(8):
            hist = rows[f"{x:03b}"[::-1]]["data"]["counts"]
            if hist not in ({"0": 1024}, {"1": 1024}):
                raise ValueError("requires deterministic outcomes")
            bits.append(next(iter(hist)))
        return "".join(bits)
    # Derive the target by classical simulation of the public, unoptimized SWAP.
    ref = "".join(str((x >> 2) & 1) for x in range(8))
    return {key: trial(3, ref, table(data[key]), True) for key in ("before", "after")}


def collect():
    cases = json.loads(Path("phase3/internal.json").read_bytes())
    if len(cases) != 12 or len({c["id"] for c in cases}) != 12:
        raise ValueError("missing or duplicate development cases")
    return {"internal": {c["id"]: trial(c["n"], c["reference"], c["candidate"])
                         for c in cases}, "historical": historical()}


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(json.dumps(collect(), sort_keys=True, default=str)+"\n")
