"""Regression checks for the pinned A08 reconstruction in CI."""
import json
from pathlib import Path
import numpy as np


def check():
    run = Path(__file__).resolve().parents[1]/"runs/20261227-phase-xiii"
    def read(base,name):
        return json.loads((base/name).read_text())
    folder = Path("notebook")
    data = read(folder,"notebook_null.json")
    reference = read(run,"notebook_null.json")
    if data["seed"] != reference["seed"] or data["replicates"] != 1000:
        raise ValueError("null simulation configuration changed")
    if data["example"]["zeros"] != reference["example"]["zeros"]:
        raise ValueError("different random stream")
    # Nonlinear optimizer convergence varies across linear algebra builds.
    if abs(data["flags"]-reference["flags"])>20:
        raise ValueError("null flag count shifted by more than two points")
    new, old = (read(p,"reconstruction.json") for p in (folder,run))
    if new["A07"]["after"]["gates"] != old["A07"]["after"]["gates"]:
        raise ValueError("compilation changed")
    for a,b in zip(new["A08"],old["A08"],strict=True):
        np.testing.assert_allclose(a["control"],b["control"],atol=1e-12,rtol=0)


if __name__=="__main__":
    check()
