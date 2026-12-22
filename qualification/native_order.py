"""Exercise a pinned, local, noiseless runner on two known preparations."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from quantage.rydberg_contract import Observable, estimate_from_counts

PIN = "ee644ccf3cd2d854a354695291efc5228b4b4ccb"
FILES = {
    "idea-to-spec/support/validate_spec.py": "55d7ccf37711f93d84bf3f30b0e66f3b9a13a67c260379719ac936eadf0bf95f",
    "validate-emu/support/run_local_scan.py": "08263bc62806525d0e9ea8410469bcf8722827dbc36786ba06cf33779d5374c1",
    "validate-emu/support/spec_noise.py": "f29f66c1b9166782451e02839ec341ec9146cd32abb4d7820ba98ca5a213ef53",
}
SPEC = {
    "experiment_name": "order_control", "device": "MockDevice",
    "register": {"N_atoms": 2, "geometry": "custom"},
    "scan": {"variable": "reverse", "values": [0, 1]},
    "pulse": {"omega_max_mhz": 0.5}, "shots_per_point": 256, "output_dir": "out",
}


def check(directory, stdout):
    histograms = [json.loads(line.split(" ", 1)[1]) for line in stdout.splitlines()
                  if line.startswith("ORDER_COUNTS ")]
    result = json.loads((directory / "emu_noiseless.json").read_text())
    verdict = json.loads((directory / "verdict.json").read_text())
    if verdict["gates_hardware"] is not False or verdict["go"] is not False:
        raise ValueError("unexpected noiseless retention verdict")
    for index, (order, counts, record) in enumerate(zip(
            [("z", "a"), ("a", "z")], histograms, result["records"], strict=True)):
        if (record["scan_value"] != index or record["n_shots"] != 256
                or sum(counts.values()) != 256):
            raise ValueError("incomplete or misordered observations")
        def population(site):
            return estimate_from_counts(Observable("site_population", (site,)), order, counts)
        if (population("z") < 0.95 or population("a") > 0.05
                or float(population(order[0])) != record["observable"]):
            raise ValueError(f"order control failed for {order}: {counts}")
        print(order, counts, "z", population("z"), "a", population("a"))


def run(root, validate_only=False):
    with TemporaryDirectory() as tmp:
        directory = Path(tmp)
        for relative, digest in FILES.items():
            source = (root / "skills" / relative).read_bytes()
            if sha256(source).hexdigest() != digest:
                raise ValueError(f"unexpected toolkit bytes: {relative}")
            (directory / Path(relative).name).write_bytes(source)
        spec = directory / "spec.json"
        spec.write_text(json.dumps(SPEC))
        subprocess.run([sys.executable, "validate_spec.py", spec], check=True,
                       cwd=directory, timeout=15)
        if validate_only:
            return
        fixture = Path(__file__).resolve().with_name("order_fixture.py")
        proc = subprocess.run(
            [sys.executable, "run_local_scan.py", "--spec", spec, "--seq-file", fixture,
             "--out-dir", "out", "--noiseless-only", "--max-atoms", "2", "--shots", "256"],
            cwd=directory, timeout=120, text=True, stdout=subprocess.PIPE)
        print(proc.stdout)
        proc.check_returncode()
        check(directory / "out", proc.stdout)


if __name__ == "__main__":
    run(Path(sys.argv[1]))
