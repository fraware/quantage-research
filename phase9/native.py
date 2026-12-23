"""Simulate frozen winners without readout noise. Preserve complex amplitudes."""
import json
from pathlib import Path
import sys
import numpy as np
from phase7.native import notebook
from phase9.campaign import RUN,GEOMETRIES,GAIN,BITS,OMEGA


def metrics(state,coords):
    """Checkerboard subspace, even cat state, equal-neighbour defect fraction."""
    p = abs(state)**2
    np.testing.assert_allclose(p.sum(-1),1,atol=1e-6,rtol=0)
    colors = np.sum(coords,axis=1)%2
    index = int(colors @ (1<<np.arange(7,-1,-1)))
    bonds = [(i,j) for i in range(8) for j in range(i)
             if np.sum((np.array(coords[i])-coords[j])**2)==1]
    equal = np.mean([BITS[:,i]==BITS[:,j] for i,j in bonds],axis=0)
    return np.stack((p[...,index]+p[...,255-index],
                     abs(state[...,index]+state[...,255-index])**2/2,
                     p@equal),axis=-1)


def evaluate(root,out):
    from pulser_simulation import QutipBackendV2
    env = notebook(root)
    choices = np.array(json.loads((RUN/"choices.json").read_text()))
    if choices.shape != (3,8,3,2,3,6):
        raise ValueError(choices.shape)
    table = np.empty(choices.shape[:-1]+(256,),complex)
    distinct = []
    for g,coords in enumerate(GEOMETRIES):
        reg = env["Register"]({i:xy for i,xy in enumerate(5*np.array(coords,dtype=float))})
        cache = {}
        for i,c,m,k in np.ndindex(8,3,2,3):
            p = choices[g,i,c,m,k]*OMEGA
            p[:3] *= GAIN[c]
            p[3:] *= 2
            key = tuple(p)
            if key not in cache:
                if not all(lo<=x<=hi for x,(lo,hi) in zip(p,env["bounds"],strict=True)):
                    raise ValueError("outside pulse bounds")
                seq = env["Sequence"](reg,env["device"])
                seq.declare_channel("ising","rydberg_global")
                seq.add(env["create_interp_pulse"](p[:3],p[3:]),"ising")
                if seq.get_duration()!=1000:
                    raise ValueError("wrong duration")
                state = QutipBackendV2(seq).run().final_state
                vec = state.to_qobj().full().reshape(256)
                # QuTiP uses the excited state first. Check the word mapping.
                prob = state.bitstring_probabilities(cutoff=0.)
                ordered = np.array([prob.get(format(j,"08b"),0.) for j in range(256)])
                np.testing.assert_allclose(abs(vec[::-1])**2,ordered,atol=1e-7,rtol=0)
                cache[key] = vec[::-1]/np.linalg.norm(vec)
            table[g,i,c,m,k] = cache[key]
        distinct.append(len(cache))
        print("geometry",g,"unique sequences",len(cache),flush=True)
    np.savez_compressed(out/"amplitudes.npz",state=table)
    values = np.stack([metrics(table[g],coords) for g,coords in enumerate(GEOMETRIES)])
    (out/"outcomes.json").write_text(json.dumps(dict(unique=distinct,values=values.tolist()))+"\n")


if __name__=="__main__":
    evaluate(Path(sys.argv[1]),Path(sys.argv[2]))
