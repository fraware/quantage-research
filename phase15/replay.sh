#!/usr/bin/env bash
# Run from repository root with the numeric environment. Qiskit runs separately.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1
d=runs/20261228-phase-xv
out=${1:?supply an output directory}
mkdir -p "$out"
sha256sum -c "$d"/*.sha256 "$d"/final.freeze
python -m phase15.discover phase14/examples.json > "$out/dev.json"
python -m phase15.discover phase15/examples.json > "$out/predictions.json"
python -m phase15.discover phase15/examples.json --baseline > "$out/support.json"
python -m phase14.discover phase15/examples.json > "$out/previous.json"
python -m phase15.extend phase15/examples.json > "$out/refit.json"
for name in second comparison previous_e; do
    python -m phase15.batch "$name" > "$out/$name.json"
done
python -m phase15.contracts phase15/second.json > "$out/preparation.json"
python -m phase15.contracts phase15/third.json > "$out/third.json"
python -m phase15.controls > "$out/controls.json"
for name in dev predictions support previous refit second comparison previous_e preparation third controls; do
    diff "$d/$name.json" "$out/$name.json"
done
for name in repair physical design witness stage; do
    python -m "phase15.$name" > "$out/$name.json"
    diff "phase15/$name.json" "$out/$name.json"
done
python -m phase15.verify_design
python -m phase15.custody selftest
