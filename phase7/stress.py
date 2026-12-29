"""Exploratory follow-up. Challenge both proposed single-term explanations."""
from hashlib import sha256
from pathlib import Path
import json
import sys
import time
import numpy as np
from phase6.current import NEEL, PINS
from phase6.science import _ring_weights
from phase7.contract import weights
from phase7.native import notebook
from phase7.screen import OMEGA, matrices, scores, simulate


def select(w):
    """Reuse the original population, requiring all four periodic rankings."""
    rng = np.random.default_rng(71223)
    params = rng.uniform([0]*3+[-1]*3,1,size=(256,6))
    values,se = scores(simulate(params),w)
    delta = (values[:,None]-values[None,:])*[1,1,-1,-1,-1,-1]
    margins = np.min(delta/np.hypot(se[:,None],se[None,:]),axis=2)
    i,j = np.unravel_index(margins.argmax(),margins.shape)
    if (i,j) != (249,54) or int((margins>0).sum()) != 1865:
        raise ValueError("follow-up screen changed")
    return params[[i,j]]


def trace_score(score,params):
    """Observe return locals of the pinned function without replacing its backend."""
    recorded = {}
    def capture(frame,event,value):
        if event == "return" and frame.f_code is score.__code__:
            recorded.update(frame.f_locals)
    previous = sys.getprofile()
    try:
        sys.setprofile(capture)
        loss = score(params)
    finally:
        sys.setprofile(previous)
    if recorded["seq"].get_duration() != 1000:
        raise ValueError("incorrect duration")
    prob = recorded["results"].final_state.bitstring_probabilities(cutoff=0.)
    def ordered(mapping):
        return np.array([mapping.get(format(i,"012b"),0) for i in range(4096)])
    return float(loss), ordered(prob), ordered(recorded["sampling"])


def evaluate(root,out):
    from pulser_simulation import QutipBackendV2
    env = notebook(root)
    env.update(time=time,QutipBackendV2=QutipBackendV2,N_samples=1000)
    cells = json.loads((root/"tutorials"/(NEEL[0]+".ipynb")).read_bytes())["cells"]
    for i in (31,33):
        src = "".join(cells[i]["source"])
        if cells[i]["cell_type"] != "code" or sha256(src.encode()).hexdigest() != PINS[i]:
            raise ValueError("unreviewed objective")
        exec(compile(src,f"notebook:{i}","exec"),env)
    np.testing.assert_allclose(env["S_max"],13)
    forms = list(weights(root))
    for omitted in ({0},{6},{0,6}):
        forms.append(_ring_weights(12,[k for k in range(-6,7) if k not in omitted],4))
    w = matrices(forms)
    normalized = select(w)
    params = normalized*OMEGA*[1,1,1,2,2,2]
    np.random.seed(71226)
    runs = []
    for p in params:
        if not all(lo<=x<=hi for x,(lo,hi) in zip(p,env["bounds"],strict=True)):
            raise ValueError("out of domain")
        runs.append(trace_score(env["score"],p))
    losses,raw,counts = map(np.array,zip(*runs))
    np.testing.assert_allclose(raw.sum(1),1,atol=1e-6,rtol=0)
    np.testing.assert_array_equal(counts.sum(1),[1000,1000])
    pop = scores(raw/raw.sum(1,keepdims=True),w)[0]
    sample = scores(counts/1000,w)[0]
    np.testing.assert_allclose(losses,1-sample[:,2]/13,atol=1e-10,rtol=0)
    np.savez_compressed(out/"stress.npz",probabilities=raw,counts=counts)
    report = dict(indices=[249,54],normalized=normalized.tolist(),population=pop.tolist(),
                  single_sample=sample.tolist(),notebook_loss=losses.tolist())
    print("STRESS",json.dumps(report),flush=True)
    (out/"stress.json").write_text(json.dumps(report,indent=2)+"\n")
    if not np.all((pop[0]-pop[1])*[1,1,-1,-1,-1,-1]>0):
        raise ValueError("joint population reversal failed")


if __name__ == "__main__":
    evaluate(Path(sys.argv[1]),Path(sys.argv[2]))
