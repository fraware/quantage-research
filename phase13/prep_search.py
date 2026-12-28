"""Exploratory search. See PREP.md for build and replay commands."""
from ctypes import CDLL, c_int, c_double
from pathlib import Path
import sys
import json
import numpy as np
from scipy.optimize import minimize
from scipy.interpolate import CubicSpline
from phase12.continuous import filter_samples,V

SCALE=np.array([12.55,48.])
SIZE=47
CUT=1148


def objective(library,step):
    score=CDLL(library).score
    score.argtypes=[c_int,c_double]+5*[np.ctypeslib.ndpointer(np.float64,1,flags="C_CONTIGUOUS")]
    score.restype=c_double
    M=[]
    t=np.arange(step/2,CUT,step)
    wave=np.zeros((6000,SIZE))
    wave[:940]=np.eye(SIZE).repeat(20,axis=0)
    for i,pad in enumerate([85,170]):
        impulse=np.stack([filter_samples(v,pad) for v in wave.T],axis=1)
        spline=CubicSpline(np.arange(6001),np.pad(impulse,((0,1),(0,0))))
        M.append(spline(t)*SCALE[i])
    def value(x):
        a,d=x.reshape(-1,2).T
        ga=np.empty(len(t))
        gd=np.empty(len(t))
        f=score(len(t),step/1000.,V,M[0]@a,M[1]@d,ga,gd)
        g=np.stack([M[0].T@ga,M[1].T@gd],axis=1)
        return -f,-g.ravel()
    return value


def run(library,seed):
    rng=np.random.default_rng(seed)
    t=np.linspace(0,1,SIZE)
    a,d=[
        (np.ones(SIZE),-15+50*t),
        (.1+.9*np.sin(np.pi*t),-20+45*t),
        (np.ones(SIZE),-6+31*t),
    ][seed%3]
    if seed>=3:
        a=a+rng.normal(0,.35,SIZE)
        d=d+rng.normal(0,18,SIZE)
    d[0]=0
    x=np.stack((a,d/48),axis=1).ravel()
    bounds=[(.001,1),(-1,1)]*SIZE
    bounds[1]=(0,0)
    log=[]
    for step,nit in [(4,250),(1,130)]:
        fun=objective(library,step)
        f,g=fun(x)
        v=rng.normal(size=len(x))
        h=1e-6
        err=abs((fun(x+h*v)[0]-fun(x-h*v)[0])/(2*h)-v@g)
        if err>1e-6:
            raise ArithmeticError(err)
        opt=minimize(fun,x,jac=True,bounds=bounds,method="L-BFGS-B",
                     options=dict(maxiter=nit,ftol=1e-13,gtol=1e-8))
        x=opt.x
        log.append(dict(step=step,error=float(err),initial=-f,best=-opt.fun,
                        evaluations=opt.nfev,termination=opt.message))
        print(seed,log[-1],file=sys.stderr,flush=True)
    return dict(seed=seed,commands=(x.reshape(-1,2)*SCALE).round(6).tolist(),trace=log)


if __name__=="__main__":
    print(json.dumps(run(sys.argv[1],int(sys.argv[2]))))
