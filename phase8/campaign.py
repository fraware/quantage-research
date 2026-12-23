"""Matched finite-candidate Bayesian optimization. Run single-threaded BLAS."""
import json
import numpy as np
from scipy.linalg import cho_solve, solve_triangular
from scipy.spatial.distance import cdist
from scipy.special import ndtr
from phase6.current import spatial
from phase6.science import _ring_weights
from phase7.screen import matrices, scores, simulate

SEEDS = range(8200,8212)
W = matrices([spatial(positive_only=False),spatial(positive_only=True),
              _ring_weights(12,range(-6,7),4)])


def kernel(x,y):
    """Fixed isotropic Matern 5/2, length scale 0.4 on unit axes."""
    r = cdist(x,y)*(np.sqrt(5)/.4)
    return (1+r+r*r/3)*np.exp(-r)


def propose(x,y,pool):
    """One standardized scalar series per arm, with a fixed 0.1 SD nugget."""
    z = (y-y.mean())/max(y.std(),1e-10)
    L = np.linalg.cholesky(kernel(x,x)+.01*np.eye(len(y)))
    k = kernel(x,pool)
    diff = cho_solve((L,True),z)@k - z.max()
    sd = np.sqrt(np.maximum(1e-14,1-(solve_triangular(L,k,lower=True)**2).sum(0)))
    t = diff/sd
    return pool[np.argmax(diff*ndtr(t)+sd*np.exp(-.5*t*t)/np.sqrt(2*np.pi))]


def scale(x):
    return x*[1,1,1,2,2,2]-[0,0,0,1,1,1]


def run():
    # Three BO arms and one common random stream scored under each convention.
    rng = [np.random.default_rng(s) for s in SEEDS]
    x = np.empty((len(rng),4,120,6))
    y = np.empty((len(rng),4,120,3))
    for j in range(120):
        u = []
        for i,g in enumerate(rng):
            x[i,:,j] = g.random(6)
            if j>=30:
                pool = g.random((768,6))
                for k in range(3):
                    x[i,k,j] = propose(x[i,k,:j],y[i,k,:j,k],pool)
            u.extend([g.random(1000)]*4)
        p = simulate(scale(x[:,:,j].reshape(-1,6)))
        cdf = p.cumsum(axis=1)
        cdf[:,-1] = 1.
        shots = np.array([np.bincount(np.searchsorted(c,v,side="right"),minlength=4096)
                          for c,v in zip(cdf,u,strict=True)])
        y[:,:,j] = scores(shots/1000,W)[0].reshape(-1,4,3)
    return x,y


def winners(x,y):
    result = []
    for i,seed in enumerate(SEEDS):
        for method in ("bo","random"):
            for k in range(3):
                arm = k if method=="bo" else 3
                j = int(y[i,arm,:,k].argmax())
                result.append(dict(seed=seed,method=method,objective=k,iteration=j,
                                   params=scale(x[i,arm,j]).tolist(),observed=y[i,arm,j,k]))
    return result


if __name__ == "__main__":
    X,Y = run()
    np.savez_compressed("trace.npz",x=X,y=Y)
    print(json.dumps(winners(X,Y),separators=(",",":")))
