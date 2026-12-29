"""Audit archived states and paired differences without using optimization scores as outcomes."""
import argparse
from itertools import combinations
import json
import numpy as np
from phase8.native import RUN, summarize
from phase8.campaign import SEEDS, W, winners, propose, scale
from phase7.screen import simulate, scores


def contrast(x, resamples):
    low,high = np.quantile(x[resamples].mean(axis=1),[.025,.975])
    return dict(mean=float(x.mean()),ci=[float(low),float(high)],
                wins=int((x>1e-12).sum()),ties=int((abs(x)<=1e-12).sum()))


def replay(x,y):
    """Regenerate every pool, proposal, empirical objective and common shot stream."""
    for i,seed in enumerate(SEEDS):
        g = np.random.default_rng(seed)
        u = []
        for j in range(120):
            trial = g.random(6)
            np.testing.assert_array_equal(x[i,3,j],trial)
            if j>=30:
                pool = g.random((768,6))
                for k in range(3):
                    np.testing.assert_array_equal(x[i,k,j],propose(x[i,k,:j],y[i,k,:j,k],pool))
            else:
                for k in range(3):
                    np.testing.assert_array_equal(x[i,k,j],trial)
            u.append(g.random(1000))
        for arm in range(4):
            p = simulate(scale(x[i,arm]))
            cdf = p.cumsum(axis=1)
            cdf[:,-1] = 1.
            hist = np.array([np.bincount(np.searchsorted(c,v,side="right"),minlength=4096)
                             for c,v in zip(cdf,u,strict=True)])
            np.testing.assert_allclose(scores(hist/1000,W)[0],y[i,arm],atol=1e-10,rtol=0)


def audit(full=False, path=RUN):
    with np.load(RUN/"trace.npz",allow_pickle=False) as data:
        x,y = data["x"],data["y"]
    choices = winners(x,y)
    if choices != json.loads((RUN/"winners.json").read_text()):
        raise ValueError("winner mismatch")
    if full:
        replay(x,y)
    with np.load(path/"states.npz",allow_pickle=False) as data:
        raw = data["p"]
    if not np.all(raw>=0):
        raise ValueError("invalid state")
    np.testing.assert_allclose(raw.sum(1),1,atol=1e-12,rtol=0)
    report = summarize(raw,W)
    frozen = json.loads((RUN/"results.json").read_text())
    for name in report:
        np.testing.assert_allclose(report[name],frozen[name],atol=1e-5,rtol=0)
    # Independent parity predicate and covariance calculation from labelled outcomes.
    bits = np.array([[int(b) for b in format(j,"012b")] for j in range(4096)])
    good = (np.diff(bits,axis=1)!=0).all(axis=1)
    p = raw[:,good].sum(1).reshape(12,2,3)
    np.testing.assert_allclose(p,report["checkerboard"])
    for row,ref in zip(raw,np.reshape(report["scores"],(-1,3)),strict=True):
        cov = np.cov(bits.T,aweights=row,ddof=0)
        np.testing.assert_allclose((W*cov).sum((1,2)),ref,atol=1e-10,rtol=0)
    resamples = np.random.default_rng(8233).integers(0,12,(50000,12))
    bo = p[:,0]
    tv = np.array(report["tv"])[:,0]
    return dict(mean=p.mean(0).tolist(),median=np.median(p,axis=0).tolist(),
                mean_excitations=np.mean(report["excitations"],axis=0).tolist(),
                bo_vs_random=[contrast(v,resamples) for v in (bo-p[:,1]).T],
                pairs=[dict(arms=[j,i],tv=float(tv[:,i,j].mean()),
                            **contrast(bo[:,j]-bo[:,i],resamples))
                       for i,j in combinations(range(3),2)])


if __name__ == "__main__":
    from pathlib import Path
    parser = argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--path",type=Path,default=RUN)
    args = parser.parse_args()
    print(json.dumps(audit(args.full,args.path),indent=2))
