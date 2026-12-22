"""Collect pinned local scans. The extra initial build is the toolkit's size probe."""
from hashlib import sha256
from importlib.metadata import version
import json
from math import factorial
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from qualification.native_order import FILES, PIN, SPEC


def encode(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def scan(directory, n, fixture):
    indices = list(range(factorial(n) * 2**n))
    spec = dict(SPEC, experiment_name=f"basis_{n}", register={"N_atoms": n, "geometry": "custom"},
                scan={"variable": "index", "values": indices, "fixed_params": {"n": n}},
                pulse={"omega_max_mhz": 5}, output_dir=f"out{n}")
    path = directory / "spec.json"
    path.write_bytes(encode(spec))
    subprocess.run([sys.executable, "validate_spec.py", path], check=True,
                   cwd=directory, timeout=15)
    out = directory / spec["output_dir"]
    proc = subprocess.run(
        [sys.executable, "run_local_scan.py", "--spec", path, "--seq-file", fixture,
         "--out-dir", out, "--noiseless-only", "--max-atoms", "4", "--shots", "256"],
        cwd=directory, timeout=300, text=True, stdout=subprocess.PIPE, check=True)
    events = [(line.split(" ", 1)[0], json.loads(line.split(" ", 1)[1]))
              for line in proc.stdout.splitlines() if line.startswith(("BUILT ", "COUNTS "))]
    if [tag for tag, _ in events] != ["BUILT"] + ["BUILT", "COUNTS"] * len(indices):
        raise ValueError("missing or reordered toolkit events")
    if events[0] != events[1]:
        raise ValueError("initial size probe changed")
    result = json.loads((out / "emu_noiseless.json").read_bytes())
    verdict = json.loads((out / "verdict.json").read_bytes())
    rows = [dict(events[1 + 2*i][1], counts=events[2 + 2*i][1]) for i in indices]
    print(f"Captured {len(rows)} native histograms for n={n}", flush=True)
    return dict(spec=spec, rows=rows, result=result, verdict=verdict)


def sources():
    paths = ["qualification/basis_fixture.py", "qualification/capture.py",
             "qualification/replay.py", "qualification/native_order.py",
             "qualification/challenges.py", ".github/workflows/lean-check.yml",
             "quantage/rydberg_contract.py", "lean-toolchain"]
    paths += [str(p) for p in sorted(Path("formal").glob("*.lean"))]
    return {p: sha256(Path(p).read_bytes()).hexdigest() for p in paths}


def capture(root, destination):
    with TemporaryDirectory() as tmp:
        directory = Path(tmp)
        for relative, digest in FILES.items():
            source = (root / "skills" / relative).read_bytes()
            if sha256(source).hexdigest() != digest:
                raise ValueError(f"unrecognized toolkit file {relative}")
            (directory / Path(relative).name).write_bytes(source)
        fixture = directory / "basis_fixture.py"
        fixture.write_bytes(Path("qualification/basis_fixture.py").read_bytes())
        payload = dict(toolkit=PIN, files=FILES, sources=sources(),
                       commit=subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
                       versions={p: version(p) for p in ("pulser", "pulser-simulation", "qutip")},
                       scans=[scan(directory, n, fixture) for n in range(1, 5)])
        destination.write_bytes(encode(payload))
        digest = sha256(encode(payload)).hexdigest()
        destination.with_suffix(".sha256").write_text(digest + "\n")
        print("Capture SHA256", digest)


if __name__ == "__main__":
    capture(Path(sys.argv[1]), Path(sys.argv[2]))
