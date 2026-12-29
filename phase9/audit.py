"""Cross-check state observables and summarize paired sensitivity contrasts."""
import argparse
import json
from pathlib import Path
import numpy as np
from phase9.campaign import (GEOMETRIES, GAIN, RUN, geometry, run, select, simulate)


def independent(state,coords):
    """Use labelled word strings and an explicit normalized target vector."""
    words = [format(i,"08b") for i in range(256)]
    target = np.array([all((int(word[i])+x+y)%2==(int(word[0])^(sum(coords[0])%2))
                           for i,(x,y) in enumerate(coords)) for word in words])
    if target.sum()!=2:
        raise ValueError("checkerboard degeneracy")
    bonds = [(i,j) for i,(x,y) in enumerate(coords) for j,(u,v) in enumerate(coords[:i])
             if abs(x-u)+abs(y-v)==1]
    defects = [sum(w[i]==w[j] for i,j in bonds)/len(bonds) for w in words]
    p = state.real**2+state.imag**2
    return np.stack((p@target,abs(state@(target/np.sqrt(2)))**2,p@defects),axis=-1)


def paired(delta,index):
    """Resample whole seeds, never individual shots or geometry/noise cells."""
    means = delta[index].mean(axis=1)
    return dict(mean=delta.mean(axis=0).tolist(),
                percentile=np.quantile(means,[.025,.975],axis=0).tolist())


def analyze(path=RUN,full=False):
    with np.load(RUN/"campaign9.npz",allow_pickle=False) as archive:
        x,y = archive["x"],archive["y"]
    choices = select(x,y)
    np.testing.assert_array_equal(choices,json.loads((RUN/"choices.json").read_text()))
    with np.load(path/"amplitudes.npz",allow_pickle=False) as archive:
        state = archive["state"]
    np.testing.assert_allclose((abs(state)**2).sum(-1),1,atol=1e-12,rtol=0)
    outcomes = np.stack([independent(state[g],coords) for g,coords in enumerate(GEOMETRIES)])
    frozen = np.array(json.loads((RUN/"outcomes.json").read_text())["values"])
    np.testing.assert_allclose(outcomes,frozen,atol=1e-5,rtol=0)
    # This is a diagnostic on selected points, not a bound on optimization error.
    distances = []
    for g,coords in enumerate(GEOMETRIES):
        if full:
            replay_x,replay_y = run(coords)
            np.testing.assert_array_equal(x[g],replay_x)
            np.testing.assert_allclose(y[g],replay_y,atol=1e-12,rtol=0)
        gains = np.broadcast_to(np.array(GAIN)[None,:,None,None],(8,3,2,3))
        p = simulate(choices[g].reshape(-1,6),geometry(coords)[0],gains.ravel())
        tv = abs(p-abs(state[g].reshape(-1,256))**2).sum(-1)/2
        distances.append([float(np.mean(tv)),float(np.max(tv))])
    bo = outcomes[:,:,:,0]
    indices = np.random.default_rng(9188).integers(0,8,(50000,8))
    delta = bo[:,:,:,2]-bo[:,:,:,0]
    return dict(order=["checkerboard","even_cat","bond_defects"],
                sensitivity=bo.mean(1).tolist(),overall=outcomes.mean((0,1,2)).tolist(),
                by_geometry=bo.mean((1,2)).tolist(),by_condition=bo.mean((0,1)).tolist(),
                periodic_minus_signed=paired(delta.mean((0,2)),indices),
                contrasts_per_geometry=[paired(z.mean(1),indices) for z in delta],
                interaction_cut_minus_rectangle=paired((delta[2]-delta[1]).mean(1),indices),
                optimizer_minus_uniform=paired((bo-outcomes[:,:,:,1]).mean((0,2)),indices),
                tv_mean_max=distances)


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--path",type=Path,default=RUN)
    args = parser.parse_args()
    print(json.dumps(analyze(args.path,args.full),indent=2))
