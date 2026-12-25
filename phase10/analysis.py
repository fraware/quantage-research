"""Fresh replication. Keep optimizer uncertainty separate from readout sampling."""
import argparse
import json
from pathlib import Path
import numpy as np
from phase9.audit import independent
from phase9.campaign import GEOMETRIES
from phase10.campaign import GAINS,SEEDS,RUN,select,run


def seed_report(x):
    means = x.mean(axis=0)
    loo = (x.sum(axis=0)-x)/(len(x)-1)
    return dict(mean=means.tolist(),negative=(x<0).sum(axis=0).tolist(),
                leave_one_out=[loo.min(0).tolist(),loo.max(0).tolist()],
                per_seed=x.tolist())


def decision(psi):
    """Fixed primary comparison with independent simulated ideal measurements.

    psi has seed, condition, objective, word axes. Score indicators are
    aggregated over all selected inputs, including any repeated commands.
    """
    rng = np.random.default_rng(25122501)
    weight = np.array([i.bit_count() for i in range(256)])
    total = psi.shape[0]*psi.shape[1]
    result = {}
    estimate = 0.
    expected = 0.
    for k,sign in ((1,1),(0,-1)):
        rows = psi[:,:,k].reshape(-1,256)
        p = abs(rows)**2
        target = p[:,85]+p[:,170]
        leak = np.maximum(0.,p[:,weight==4].sum(1)-target)
        parity = ((rows[:,::-1].conj()*rows)@np.exp(
            1j*np.outer(8-2*weight,np.arange(5)*np.pi/5))).real
        z = np.stack([rng.multinomial(500,[a,b,max(0.,1-a-b)])
                      for a,b in zip(target,leak,strict=True)])
        x = rng.binomial(100,np.clip(.5+.5*parity,0,1))
        estimate += ((sign*z[:,0]+z[:,1]).mean()/500+sign*(x.mean()/50-1))/2
        expected += (sign*(target.mean()+parity.mean())+leak.mean())/2
        result[str(k)] = dict(z=z.tolist(),parity_positive=x.tolist())
    radius = np.sqrt(np.log(20)*3.25/(2*500*total))
    return dict(shots=total*2000,expected=expected,estimate=estimate,
                radius=radius,upper=estimate+radius,decline=bool(estimate+radius<0),counts=result)


def report(path=RUN,full=False):
    with np.load(RUN/"campaign10.npz",allow_pickle=False) as archive:
        x,y = archive["x"],archive["y"]
    choices = select(x,y)
    np.testing.assert_array_equal(choices,json.loads((RUN/"choices.json").read_text()))
    if full:
        for i,coords in enumerate(GEOMETRIES):
            a,b = run(coords)
            np.testing.assert_array_equal(a,x[i])
            np.testing.assert_allclose(b,y[i],rtol=0,atol=1e-12)
    with np.load(path/"amplitudes.npz",allow_pickle=False) as archive:
        psi = archive["state"]
    if psi.shape!=(3,len(SEEDS),len(GAINS),2,3,256):
        raise ValueError(psi.shape)
    out = np.stack([independent(psi[i],coords) for i,coords in enumerate(GEOMETRIES)])
    frozen = np.array(json.loads((path/"outcomes.json").read_text())["values"])
    np.testing.assert_allclose(out,frozen,rtol=0,atol=1e-12)
    bo = out[:,:,:,0]
    diff = bo[:,:,:,1]-bo[:,:,:,0]
    result = decision(psi[2,:,:,0])
    if result["expected"]+1e-12<diff[2,:,:,1].mean():
        raise ValueError("invalid upper envelope")
    return dict(metrics=["mass","phase-zero fidelity","bond defects"],
                objectives=["signed","periodic","mass"],methods=["bayesian","uniform"],
                means=out.mean((0,1,2)).tolist(),by_geometry=bo.mean((1,2)).tolist(),
                primary=seed_report(diff[2,:,:,1].mean(1)),
                interaction=seed_report((diff[2]-diff[1])[:,:,1].mean(1)),
                cut_by_condition=diff[2].mean(0).tolist(),
                direct_minus_signed=seed_report((bo[:,:,:,2]-bo[:,:,:,0]).mean((0,2))),
                measurement=result)


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--path",type=Path,default=RUN)
    parser.add_argument("--full",action="store_true")
    args = parser.parse_args()
    print(json.dumps(report(args.path,args.full),indent=2,allow_nan=False))
