"""Reevaluate all frozen winners with the notebook's backend and no sampling."""
from pathlib import Path
import json
import sys
import numpy as np
from phase7.native import notebook
from phase7.contract import weights
from phase7.screen import BITS, OMEGA, matrices, scores

RUN = Path("runs/20261223-phase-viii")


def evaluate(root,out):
    from pulser_simulation import QutipBackendV2
    env = notebook(root)
    w = matrices(weights(root))
    choices = json.loads((RUN/"winners.json").read_text())
    cache = {}
    raw = []
    for item in choices:
        key = tuple(item["params"])
        if key not in cache:
            p = np.array(key)*OMEGA*[1,1,1,2,2,2]
            if not all(lo<=x<=hi for x,(lo,hi) in zip(p,env["bounds"],strict=True)):
                raise ValueError("outside notebook bounds")
            seq = env["Sequence"](env["reg"],env["device"])
            seq.declare_channel("ising","rydberg_global")
            seq.add(env["create_interp_pulse"](p[:3],p[3:]),"ising")
            if seq.get_duration()!=1000:
                raise ValueError("wrong duration")
            state = QutipBackendV2(seq).run().final_state
            dist = state.bitstring_probabilities(cutoff=0.)
            v = np.array([dist.get(format(i,"012b"),0.) for i in range(4096)])
            np.testing.assert_allclose(v.sum(),1,rtol=0,atol=1e-6)
            if np.any(v<0):
                raise ValueError("negative probability")
            cache[key] = v/v.sum()
        raw.append(cache[key])
    raw = np.array(raw)
    np.savez_compressed(out/"states.npz",p=raw)
    report = summarize(raw,w)
    print("Unique native evaluations",len(cache))
    (out/"results.json").write_text(json.dumps(report,indent=2)+"\n")


def summarize(raw,w):
    if raw.shape!=(72,4096):
        raise ValueError(raw.shape)
    p = raw.reshape(12,2,3,4096)
    return dict(checkerboard=p[:,:,:,[1365,2730]].sum(-1).tolist(),
                excitations=(p@BITS.sum(1)).tolist(),
                scores=scores(raw,w)[0].reshape(12,2,3,3).tolist(),
                tv=(abs(p[:,:,:,None,:]-p[:,:,None,:,:]).sum(-1)/2).tolist())


if __name__ == "__main__":
    evaluate(Path(sys.argv[1]),Path(sys.argv[2]))
