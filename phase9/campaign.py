"""Blocked, paired optimisation on eight-site geometries with readout channels."""
from pathlib import Path
from itertools import combinations
import json
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.sparse import csr_matrix
from phase7.screen import OMEGA
from phase8.campaign import propose, scale

RUN = Path("runs/20261223-phase-ix")
RIM = ((0,0),(1,0),(2,0),(2,1),(2,2),(1,2),(0,2),(0,1))
GEOMETRIES = (RIM, ((0,0),(1,0),(2,0),(3,0),(3,1),(2,1),(1,1),(0,1)),
              RIM[1:]+((1,1),))
SEEDS = range(9100,9108)
GAIN = (1.,1.,.96)
BITS = ((np.arange(256)[:,None]>>np.arange(7,-1,-1))&1).astype(float)
FLIP = np.arange(256)[:,None] ^ (1<<np.arange(8))
DRIVE = csr_matrix((np.ones(2048),(np.repeat(np.arange(256),8),FLIP.ravel())),shape=(256,256))


def channel():
    """Each row maps a true word to the reported distribution."""
    p = np.array([[.99,.01],[.05,.95]])
    matrix = np.ones((1,1))
    for _ in range(8):
        matrix = np.kron(matrix,p)
    return matrix


def geometry(coords):
    points = 5*np.array(coords)
    potential = np.zeros(256)
    bins = {}
    weights = np.zeros((3,8,8))
    for i,j in combinations(range(8),2):
        energy = 865723.02/np.linalg.norm(points[i]-points[j])**6
        potential += energy*BITS[:,i]*BITS[:,j]
    for i,(x,y) in enumerate(coords):
        for j,(u,v) in enumerate(coords):
            if i!=j:
                bins.setdefault((x-u,y-v),[]).append((i,j))
        for k in range(-4,5):
            weights[2,i,(i+k)%8] += .5*(-1)**k
    for (a,b),pairs in bins.items():
        for i,j in pairs:
            weights[0,i,j] = 4*(-1)**(a+b)/len(pairs)
            if a>0 and b>0:
                weights[1,i,j] = weights[0,i,j]
    return potential,weights


def simulate(params,potential,gains,steps=250):
    """Second-order splitting, degree-seven transverse Taylor polynomial."""
    psi = np.zeros((256,len(params)),complex)
    psi[0] = 1.
    knots = np.linspace(0,1,5)
    times = (np.arange(steps)+.5)/steps
    edge = np.full((len(params),1),1e-9)
    amp = PchipInterpolator(knots,np.hstack([edge,params[:,:3]*OMEGA*gains[:,None],edge]).T)(times)
    det = PchipInterpolator(knots,2*OMEGA*np.column_stack(
        [-np.ones(len(params)),params[:,3:],np.ones(len(params))]).T)(times)
    number = BITS.sum(1)
    for a,d in zip(amp,det,strict=True):
        diag = np.exp((-0.5j/steps)*(potential[:,None]-number[:,None]*d))
        base = psi*diag
        psi = base
        for k in range(7,0,-1):
            psi = base+(DRIVE@psi)*((-0.5j/(steps*k))*a)
        psi *= diag
    prob = np.abs(psi.T)**2
    np.testing.assert_allclose(prob.sum(1),1,atol=2e-5,rtol=0)
    return prob/prob.sum(1,keepdims=True)


def scores(p,w):
    mean = p@BITS
    return p@np.einsum("ni,kij,nj->nk",BITS,w,BITS)-np.einsum("ni,kij,nj->nk",mean,w,mean)


def run(coords):
    potential,w = geometry(coords)
    readout = channel()
    rng = [np.random.default_rng(s) for s in SEEDS]
    x = np.empty((8,3,4,120,6))
    y = np.empty((8,3,4,120,3))
    gains = np.broadcast_to(np.array(GAIN)[None,:,None],(8,3,4)).ravel()
    for j in range(120):
        u = []
        for i,g in enumerate(rng):
            x[i,:,:,j] = g.random(6)
            if j>=30:
                pool = g.random((768,6))
                for c in range(3):
                    for k in range(3):
                        x[i,c,k,j] = propose(x[i,c,k,:j],y[i,c,k,:j,k],pool)
            u.extend([g.random(1000)]*12)
        p = simulate(scale(x[:,:,:,j].reshape(-1,6)),potential,gains).reshape(8,3,4,256)
        p[:,1:] = p[:,1:]@readout
        cdf = p.reshape(-1,256).cumsum(axis=1)
        cdf[:,-1] = 1.
        shots = np.array([np.bincount(np.searchsorted(c,v,side="right"),minlength=256)
                          for c,v in zip(cdf,u,strict=True)])
        y[:,:,:,j] = scores(shots/1000,w).reshape(8,3,4,3)
    return x,y


def select(x,y):
    """Output axes geometry, seed, condition, method, objective, parameter."""
    out = np.empty((3,8,3,2,3,6))
    for g,i,c,m,k in np.ndindex(out.shape[:-1]):
        arm = k if m==0 else 3
        j = int(y[g,i,c,arm,:,k].argmax())
        out[g,i,c,m,k] = scale(x[g,i,c,arm,j])
    return out


if __name__ == "__main__":
    x,y = (np.stack(t) for t in zip(*(run(coords) for coords in GEOMETRIES)))
    np.savez_compressed("campaign9.npz",x=x,y=y)
    print(json.dumps(select(x,y).tolist(),separators=(",",":")))
