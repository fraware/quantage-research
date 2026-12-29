"""Exploratory time-axis controls and one-sided trend statistic.

The target is a decrease in a chosen moment, not a drift-mechanism label.
"""
import json
from pathlib import Path
import numpy as np


def main():
    report = json.loads((Path(__file__).resolve().parents[1]/
                         "runs/20261227-phase-xiii/reconstruction.json").read_text())
    # Integer weights sum to zero. A fair or stationary coin is a null.
    w = np.arange(11,-12,-2)
    shots = 8192
    reps = 1000
    assert w.sum()==0 and w@w==572
    # Threshold 0.75. Hoeffding one-sided exponent exceeds log(40).
    threshold = .75
    exponent = shots*threshold**2/(2*(w@w))
    assert exponent>3.7
    rng = np.random.default_rng(271213)
    counts = rng.binomial(shots,.5,(reps,2,12))
    null = (2*counts/shots-1)@w
    out = dict(seed=271213,shots=shots,repetitions=reps,threshold=threshold,
               union_bound=float(2*np.exp(-exponent)),
               original_family_flags=int(np.any(null>=threshold,axis=1).sum()),
               original_b_flags=int((null[:,1]>=threshold).sum()),controls=[])
    for row in report["A08"]:
        n=row["n"]
        raw = np.asarray(row["control"])
        fixed = np.repeat(raw[:1,1],12)
        for label,mean in [("time_only_Z",raw[:,0]),("basis_only",fixed),
                           ("time_and_basis",raw[:,1])]:
            samples = rng.binomial(shots,(1+mean)/2,(reps,12))
            stat = (2*samples/shots-1)@w
            out["controls"].append(dict(n=n,label=label,expected=float(mean@w),
                                        flags=int((stat>=threshold).sum())))
    print(json.dumps(out,indent=2))


if __name__=="__main__":
    main()
