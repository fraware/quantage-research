"""Verify trusted local scan evidence without loading Pulser or any callback."""
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from math import pi, isclose
from pathlib import Path
import subprocess
import sys

from qualification.capture import encode, sources
from qualification.native_order import FILES, PIN
from quantage.rydberg_contract import Observable, estimate_from_counts


def require(ok, message):
    if not ok:
        raise ValueError(message)


def requests(names):
    yield "d", Observable("mean_density", ())
    for site in names:
        yield "s," + site, Observable("site_population", (site,))
    for pair in combinations(names, 2):
        yield "p," + ",".join(pair), Observable("pair_coexcitation", pair)


def check_schedule(sequence, order, names, targets):
    """Check the emitted operation stream against an independent pulse prescription."""
    # Pinned from the first passing full scan, not inferred from the candidate.
    require(sha256(encode(sequence["device"])).hexdigest() ==
            "2d6ddc29c760d1eb6534385c6470939344c38ec9b8edf7e1b977dd3a3038531a",
            "unexpected device configuration")
    require(sequence["version"] == "1" and sequence["pulser_version"] == "1.9.0"
            and sequence["variables"] == {}, "unexpected sequence schema")
    expected = [{"name": s, "x": names.index(s) * 100, "y": 0} for s in order]
    require(sequence["register"] == expected, "register mismatch")
    require(sequence["measurement"] == "ground-rydberg" and
            sequence["channels"] == {"local": "rydberg_local"}, "measurement or channel")
    ops = sequence["operations"]
    active = targets or names[:1]
    require(len(ops) == 2 * len(active), "unexpected operation count")
    for pos, site in enumerate(active):
        target, pulse = ops[2*pos:2*pos+2]
        require(target["op"] == "target" and target["target"] == order.index(site)
                and target["channel"] == "local", "wrong pulse target")
        require(pulse["op"] == "pulse" and pulse["channel"] == "local"
                and pulse["protocol"] == "min-delay"
                and pulse["phase"] == pulse["post_phase_shift"] == 0, "pulse phase")
        for field, value in (("amplitude", 10*pi if targets else 0), ("detuning", 0)):
            wave = pulse[field]
            require(wave["kind"] == "constant" and wave["duration"] == 100
                    and isclose(wave["value"], value, rel_tol=1e-12), "waveform mismatch")


def expanded(order, obs, counts):
    """Independent shot-wise oracle. Input mass is checked before expansion."""
    total = 0
    for bits, count in counts.items():
        excited = {s for s, bit in zip(order, bits, strict=True) if bit == "1"}
        value = len(excited) if not obs.sites else int(set(obs.sites) <= excited)
        for _ in range(count):
            total += value
    return total, 256 * (1 if obs.sites else len(order))


def check_row(row, record, index, names, order, targets):
    require(row["index"] == record["scan_value"] == index, "wrong scan point")
    require(tuple(row["order"]) == order, "stale register order")
    require(row["duration"] == max(1, len(targets))*100, "adjusted duration")
    check_schedule(json.loads(row["sequence"]), order, names, targets)
    counts = row["counts"]
    require(isinstance(counts, dict) and all(
        len(bits) == len(order) and set(bits) <= {"0", "1"} and type(k) is int and k >= 0
        for bits, k in counts.items()), "invalid histogram")
    require(sum(counts.values()) == record["n_shots"] == 256 and
            len(counts) == record["n_unique"], "shot accounting")
    ideal = "".join("1" if s in targets else "0" for s in order)
    require(counts.get(ideal, 0) >= 244, "wrong basis state or stale bits")
    first = Observable("site_population", (order[0],))
    require(Fraction(record["observable"]) == estimate_from_counts(first, order, counts),
            "callback mismatch")


def plan(payload):
    require(payload["toolkit"] == PIN and payload["files"] == FILES and
            payload["sources"] == sources(), "source identity")
    require(payload["versions"] == {"pulser": "1.9.0", "pulser-simulation": "1.9.0",
                                    "qutip": "5.3.1"}, "runtime identity")
    for n, scan in zip(range(1, 5), payload["scans"], strict=True):
        names = "zayb"[:n]
        # Independent enumeration: least significant bit belongs to the first name.
        cases = [(order, "".join(s for s, b in zip(names, flags[::-1]) if b))
                 for order in permutations(names) for flags in product((0, 1), repeat=n)]
        result, verdict = scan["result"], scan["verdict"]
        spec = scan["spec"]
        require(spec["device"] == "MockDevice" and spec["shots_per_point"] == 256 and
                spec["register"] == {"N_atoms": n, "geometry": "custom"} and
                spec["scan"] == {"variable": "index", "values": list(range(len(cases))),
                                 "fixed_params": {"n": n}} and spec["pulse"] == {"omega_max_mhz": 5},
                "scan contract")
        require(result["backend"] == "qutip_local_noiseless" and result["n_atoms"] == n
                and result["shots"] == 256 and result["device"].startswith("MockDevice ")
                and result["experiment"] == spec["experiment_name"]
                and result["scan_variable"] == "index" and result["seq_kwargs"] == {"n": n}
                and verdict["go"] is False and verdict["gates_hardware"] is False, "native scope")
        for index, ((order, targets), row, record) in enumerate(zip(
                cases, scan["rows"], result["records"], strict=True)):
            check_row(row, record, index, names, order, targets)
            counts = row["counts"]
            for tag, obs in requests(names):
                pair = expanded(order, obs, counts)
                require(estimate_from_counts(obs, order, counts) == Fraction(*pair),
                        "production estimator disagrees with shot oracle")
                line = " ".join([",".join(order), tag] + [f"{s}:{k}" for s, k in counts.items()])
                yield line, f"{pair[0]}/{pair[1]}"


def verify(payload):
    planned = list(plan(payload))
    require(len(planned) == 4596, "incomplete coverage")
    proc = subprocess.run(["lean", "-DwarningAsError=true", "--run", "formal/MeasurementRunner.lean"],
                          input="".join(line+"\n" for line, _ in planned),
                          text=True, stdout=subprocess.PIPE, timeout=120, check=True)
    for (line, expected), actual in zip(planned, proc.stdout.splitlines(), strict=True):
        require(actual == expected, f"{line}: Lean {actual}, expanded {expected}")
    print("442 histograms, 33 orders, 4596 exact Lean/Python/shot comparisons")
    return encode(planned)


if __name__ == "__main__":
    data = Path(sys.argv[1]).read_bytes()
    require(sha256(data).hexdigest() == sys.argv[2], "capture digest mismatch")
    payload = json.loads(data)
    require(encode(payload) == data, "noncanonical capture or duplicate keys")
    report = verify(payload)
    Path(sys.argv[3]).write_bytes(report)
    print("Replay SHA256", sha256(report).hexdigest())
