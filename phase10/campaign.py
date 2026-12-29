"""Fresh paired experiment. Preserve the full replay archive outside the checkout."""
import json
from pathlib import Path
import numpy as np
from phase9.campaign import GEOMETRIES, channel, geometry, scores, simulate, propose, scale

RUN = Path("runs/20261225-phase-x")
SEEDS = range(25100,25112)
GAINS = (1.,1.,.96,.96)


def run(coords):
    potential,w = geometry(coords)
    readout = channel()
    rng = [np.random.default_rng(s) for s in SEEDS]
    x = np.empty((len(rng),4,4,120,6))
    y = np.empty(x.shape[:-1]+(3,))
    gains = np.broadcast_to(np.array(GAINS)[None,:,None],x.shape[:3]).ravel()
    for j in range(120):
        u = []
        for i,g in enumerate(rng):
            x[i,:,:,j] = g.random(6)
            if j>=30:
                pool = g.random((768,6))
                for c in range(4):
                    for k in range(3):
                        x[i,c,k,j] = propose(x[i,c,k,:j],y[i,c,k,:j,k],pool)
            u.extend([g.random(1000)]*16)
        p = simulate(scale(x[:,:,:,j].reshape(-1,6)),potential,gains).reshape(len(rng),4,4,256)
        p[:,1::2] = p[:,1::2]@readout
        cdf = p.reshape(-1,256).cumsum(axis=1)
        cdf[:,-1] = 1.
        shots = np.array([np.bincount(np.searchsorted(c,v,side="right"),minlength=256)
                          for c,v in zip(cdf,u,strict=True)])/1000
        y[:,:,:,j] = np.column_stack((scores(shots,w)[:,[0,2]],shots[:,85]+shots[:,170])).reshape(len(rng),4,4,3)
    return x,y


def select(x,y):
    """Geometry, seed, condition, method, objective, parameter."""
    out = np.empty((3,len(SEEDS),4,2,3,6))
    for g,i,c,m,k in np.ndindex(out.shape[:-1]):
        arm = k if m==0 else 3
        j = int(y[g,i,c,arm,:,k].argmax())
        out[g,i,c,m,k] = scale(x[g,i,c,arm,j])
    return out


if __name__ == "__main__":
    x,y = (np.stack(t) for t in zip(*(run(coords) for coords in GEOMETRIES)))
    np.savez_compressed("campaign10.npz",x=x,y=y)
    print(json.dumps(select(x,y).tolist(),separators=(",",":")))
