"""Mutation checks on fresh native evidence, before digest verification."""
from copy import deepcopy
import json
from pathlib import Path
import sys

from qualification.replay import check_row, plan, require


def challenges(payload):
    scan = payload["scans"][1]
    # Reverse order (a,z), excite only z. First-bit and named-z populations differ.
    row, record = scan["rows"][5], scan["result"]["records"][5]
    args = (5, "za", ("a", "z"), "z")
    check_row(row, record, *args)
    checks = [
        ("stale bits", dict(row, counts={"10": 256}), dict(record, n_unique=1)),
        ("wrong order", dict(row, order=["z", "a"]), record),
        ("adjusted duration", dict(row, duration=104), record),
        ("wrong observable", row, dict(record, observable=1)),
        ("dropped shot", dict(row, counts={"01": 255}), record),
        ("invalid key", dict(row, counts={"01": 256, "xx": 0}), record),
        ("Boolean count", dict(row, counts={"01": 255, "00": True}), record),
    ]
    for name in ("target", "pulse", "register", "basis", "device", "protocol"):
        seq = json.loads(row["sequence"])
        if name == "target":
            seq["operations"][0]["target"] = 0
        elif name == "pulse":
            seq["operations"][1]["amplitude"]["duration"] += 4
        elif name == "register":
            seq["register"][0]["x"] += 1
        elif name == "device":
            seq["device"]["rydberg_level"] += 1
        elif name == "protocol":
            seq["operations"][1]["protocol"] = "no-delay"
        else:
            seq["measurement"] = "digital"
        checks.append((name, dict(row, sequence=json.dumps(seq)), record))
    for label, bad, output in checks:
        try:
            check_row(bad, output, *args)
        except ValueError:
            continue
        raise AssertionError(f"undetected {label}")
    for label in ("source", "omission", "duplicate", "hardware"):
        bad = deepcopy(payload)
        first = bad["scans"][0]
        if label == "source":
            bad["sources"]["qualification/basis_fixture.py"] = "0"*64
        elif label == "omission":
            first["rows"].pop()
        elif label == "duplicate":
            first["rows"][1] = first["rows"][0]
        else:
            first["verdict"]["gates_hardware"] = True
        try:
            list(plan(bad))
        except ValueError:
            continue
        raise AssertionError(f"undetected {label}")
    require(len(checks) == 13, "challenge count")
    print("All 17 negative controls rejected")


if __name__ == "__main__":
    challenges(json.loads(Path(sys.argv[1]).read_bytes()))
