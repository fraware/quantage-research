"""Exploratory adjoint optimization. Build the phase13 C++ kernel first."""
from ctypes import CDLL, c_int, c_double
from pathlib import Path
import sys
import json
import numpy as np
from scipy.optimize import minimize
from scipy.interpolate import CubicSpline
from phase12.continuous import V
from phase11.filter_design import REVERSE

ROOT=Path(__file__).resolve().parents[1]
SCALE=np.array([12.55,60.])
CUT=1636
READ_START=1800
GUARD=360
N=6000

def filter5(signal, column):
    pad=136*(column+1)
    y=np.pad(signal,pad)
    f=np.fft.rfftfreq(len(y))
    out=np.fft.irfft(np.fft.rfft(y)*np.exp2(-80000*f**2), n=len(y))
    return out[pad-136:pad-136+N]

def objective(library,step,prep):
    score=CDLL(library).score
    score.argtypes=[c_int,c_double]+5*[np.ctypeslib.ndpointer(np.float64,1,flags="C_CONTIGUOUS")]
    score.restype=c_double
    M=[]
    t=np.arange(step/2,CUT,step) if prep else np.arange(N-step/2,CUT,-step)
    size=60 if prep else 48
    wave=np.zeros((N,size))
    if prep:
        wave[:1200]=np.eye(size).repeat(20,axis=0)
    else:
        wave[READ_START:N-GUARD]=np.eye(size).repeat(80,axis=0)
    for i in range(2):
        impulse=np.stack([filter5(v,i) for v in wave.T],axis=1)
        spline=CubicSpline(np.arange(N+1),np.pad(impulse,((0,1),(0,0))))
        M.append(spline(t)*SCALE[i])
    def value(x):
        a,d=x.reshape(-1,2).T
        ga=np.empty(len(t))
        gd=np.empty(len(t))
        f=score(len(t),step/1000.,V,M[0]@a,M[1]@d,ga,gd)
        g=np.stack([M[0].T@ga,M[1].T@gd],axis=1)
        return -f,-g.ravel()
    return value

def run(library,prep,seed):
    rng=np.random.default_rng(16)
    src=np.array(json.loads((ROOT/'phase13/prep.json').read_text())['commands']) if prep else np.array(REVERSE[::-1])/1e9
    size=60 if prep else 48
    init=np.stack([np.interp(np.linspace(0,len(src)-1,size),np.arange(len(src)),v) for v in src.T],axis=1)
    if seed:
        if seed==1:
            init=np.vstack([src,np.tile([.32,25.],(size-len(src),1))])
        elif seed==2:
            init=np.column_stack([np.full(size,12.55),np.linspace(-12,39,size)])
        elif seed==3:
            init=np.column_stack([1+11*np.sin(np.linspace(0,np.pi,size)),np.linspace(-20,25,size)])
        init[0,1]=0
    x=(init/SCALE).ravel()
    bounds=[(.32/12.55,1),(-1,1)]*size
    if prep:
        bounds[1]=(0,0)
    log=[]
    for step,nit in [(4,300),(2,120),(1,40)]:
        fun=objective(library,step,prep)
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
        print(prep,log[-1],file=sys.stderr,flush=True)
        data=dict(commands=(x.reshape(-1,2)*SCALE).round(6).tolist(),trace=log)
        Path(sys.argv[3]).write_text(json.dumps(data,indent=2)+'\n')

if __name__=="__main__":
    run(sys.argv[1],{'prep':True,'read':False}[sys.argv[2]],int(sys.argv[4]))
