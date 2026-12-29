"""Score archived development traces without importing the historical software."""
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import sys
import time

from phase2.adjudicate import judge
from phase2.probes import basis, distinguish, minimum_suite
from phase2.reference import probability
from quantage.rydberg_contract import Observable


def valid(counts, n, shots):
    return (isinstance(counts, dict) and all(
        type(k) is str and len(k) == n and set(k) <= {"0", "1"}
        and type(v) is int and v >= 0 for k, v in counts.items())
        and sum(counts.values()) == shots)


def pooled(rows):
    counts = Counter()
    for row in rows:
        counts.update(row)
    return sum(v for s, v in counts.items() if s.count("1") >= 3)


def costs(rows):
    return {key: sum(row[key] for row in rows) for key in ("cpu_ns", "wall_ns")}


def sampling(trace):
    cases = {k: v["data"] for k, v in trace.items()}
    batch = cases.pop("batch")
    decisions = judge(cases)
    if not isinstance(batch, list) or len(batch) != 1 or not valid(batch[0], 8, 2000):
        raise ValueError("unavailable batch comparator")
    if not isinstance(cases["tail"], list) or not all(valid(r, 8, 1) for r in cases["tail"]):
        raise ValueError("unavailable singleton comparison")
    single_hits, batch_hits = pooled(cases["tail"]), pooled(batch)
    return dict(decisions=decisions, tail_hits=single_hits, batch_hits=batch_hits,
                exceptions={k: v["error"] for k, v in cases.items() if isinstance(v, dict)},
                format_accept={k: isinstance(v, list) and all(
                    valid(row, 8 if k == "tail" else 10, 2 if k == "uniform2" else 1)
                    for row in v) for k, v in cases.items()},
                batch_review_accept=abs(single_hits-batch_hits) < 40,
                single_cost=costs([trace["tail"]]), batch_cost=costs([trace["batch"]]))


def wires(trace):
    # Independent deterministic construction: propagate the measured site
    # backwards through SWAP in the fixed original [loose, q0, q1] order.
    order = ("loose", "q0", "q1")
    intended = Observable("site_population", ("q1",))
    if set(trace) != {"source", "before", "after"}:
        raise ValueError("incomplete wire manifest")
    answer = {}
    for version, rows in trace.items():
        if set(rows) != set(basis(3)):
            raise ValueError("incomplete preparation table")
        targets = {v["data"]["wire"] for v in rows.values()}
        if len(targets) != 1 or any(type(i) is not int or i not in range(3) for i in targets):
            raise ValueError("pass does not have a fixed valid measurement map")
        wire = targets.pop()
        predicted = {}
        for bits, row in rows.items():
            counts = row["data"]["counts"]
            if not valid(counts, 1, 1024):
                raise ValueError("invalid counts")
            predicted[bits] = counts == {bits[2]: 1024}
        # In the original circuit the SWAP is still present.
        target = (0, 2, 1)[wire] if version == "source" else wire
        candidate = Observable("site_population", (order[target],))
        witness = distinguish(order, intended, candidate)
        if witness and predicted[witness[0]]:
            raise ValueError("wire witness did not reproduce on the simulator")
        answer[version] = dict(
            correct=predicted, wire=wire, reported_case=rows["001"]["data"]["counts"],
            format_accept=True, endpoints_accept=predicted["000"] and predicted["111"],
            wire_review_accept=target == 2, witness=witness[0] if witness else None,
            cost=costs(rows.values()))
    return answer


def transitions(before, after):
    if before.keys() != after.keys():
        raise ValueError("unmatched controls")
    return dict(Counter(("preserved" if b else "regressed") if a else
                        ("corrected" if b else "unresolved")
                        for k, a in before.items() for b in [after[k]]))


def evaluate(directory):
    def load(name):
        return json.loads((directory / (name+".json")).read_bytes())

    sampling_runs = {v: sampling(load(v)) for v in ("before", "after")}
    wire_runs = wires(load("wires"))
    decisions = [{k: d == "pass" for k, d in sampling_runs[v]["decisions"].items()}
                 for v in ("before", "after")]
    return dict(sampling=sampling_runs, reference=str(probability(8, Fraction(1, 10), 3)),
                wires=wire_runs, sampling_changes=transitions(*decisions),
                wire_changes=transitions(wire_runs["before"]["correct"], wire_runs["after"]["correct"]),
                suites={n: minimum_suite("zayb"[:n]) for n in range(1, 5)})


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    start, cpu = time.perf_counter_ns(), time.process_time_ns()
    report = evaluate(directory)
    report["scoring"] = dict(wall_ns=time.perf_counter_ns()-start, cpu_ns=time.process_time_ns()-cpu)
    (directory / "report.json").write_text(json.dumps(report, indent=2, sort_keys=True)+"\n")
    print("REPLAY", report["sampling_changes"], report["wire_changes"])
