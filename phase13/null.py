"""Reconstruct the A08 decision on independent binomial null observations."""
import argparse
from collections import Counter
import json
from multiprocessing import Pool
import warnings
import numpy as np
from scipy.optimize import curve_fit, OptimizeWarning

T = np.linspace(0,5,12)


def decay(t,a,g):
    return a*np.exp(-g*t)


def drift(t,a,g,b,h):
    return decay(t,a,g)+b*(1-np.exp(-h*t))


def fit(pair):
    a,b = pair/4096-1
    with warnings.catch_warnings(record=True) as flags:
        warnings.simplefilter("always",OptimizeWarning)
        try:
            curve_fit(decay,T,a,p0=[1.,.5])
            clean = curve_fit(decay,T,b,p0=[1.,.5])[0]
            alt = curve_fit(drift,T,b,p0=[0.,.1,0.,.1],
                            bounds=([-.1,0,-.1,0],[.1,np.inf,.1,np.inf]),maxfev=20000)[0]
        except (RuntimeError, ValueError, FloatingPointError):
            return "failed",False,None
    rss = [np.sum((b-f(T,*p))**2) for f,p in [(decay,clean),(drift,alt)]]
    if min(rss)<=0 or not np.isfinite(rss).all():
        return "degenerate",bool(flags),None
    improvement = len(T)*np.log(rss[0]/rss[1])
    decision = "both" if improvement>2*np.log(len(T)) else "aic" if improvement>4 else "neither"
    return decision,bool(flags),float(alt[2])


def simulate(workers):
    draws = np.random.default_rng(271213).binomial(8192,.5,(1000,2,12))
    with Pool(workers) as pool:
        result = pool.map(fit,draws)
    tab = Counter()
    witness = None
    for i,(label,warn,k) in enumerate(result):
        tag = "failure" if k is None else "flag" if abs(k)>=.001 else "quiet"
        tab[label+"_"+tag]+=1
        if label=="neither" and tag=="flag" and not warn and witness is None:
            witness=dict(index=i,zeros=draws[i].tolist(),kappa=k)
    return dict(seed=271213,replicates=len(draws),table=dict(sorted(tab.items())),
                flags=sum(v for k,v in tab.items() if k.endswith("_flag")),
                warned=sum(int(x[1]) for x in result),example=witness)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--workers",type=int,choices=(1,2,3),default=2)
    print(json.dumps(simulate(p.parse_args().workers),indent=2,allow_nan=False))
