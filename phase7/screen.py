"""Exploratory ideal coherent evolution. Final confirmation uses Pulser itself."""
import json
from itertools import combinations
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.sparse import csr_matrix
from phase6.current import SQUARE, spatial
from phase6.science import _ring_weights

WORDS = np.arange(4096)
BITS = ((WORDS[:,None] >> np.arange(11,-1,-1)) & 1).astype(float)
OMEGA = min(4*np.pi*(1-1e-6),865723.02/6**6)


def matrices(terms):
    out = np.zeros((len(terms),12,12))
    for matrix,table in zip(out,terms,strict=True):
        for (i,j),v in table.items():
            matrix[i,j] += float(v)
    return (out+out.transpose(0,2,1))/2


def scores(p,w):
    """Plug-in covariance scores and influence-function shot standard errors."""
    mean = p@BITS
    values = np.einsum("ni,kij,nj->nk",BITS,w,BITS)
    corr = p@values-np.einsum("ni,kij,nj->nk",mean,w,mean)
    err = []
    for i,mat in enumerate(w):
        influence = values[:,i] - (mean@(2*mat))@BITS.T
        var = (p*influence**2).sum(1)-(p*influence).sum(1)**2
        err.append(np.sqrt(np.maximum(0,var)/1000))
    return corr,np.array(err).T


def orbit():
    """Amplitudes per labelled word in the exact square-symmetry subspace."""
    labels = np.arange(12)
    images = [np.roll(v,shift) for v in (labels,(-labels)%12) for shift in range(0,12,3)]
    smallest = np.minimum.reduce([BITS[:,idx]@(2**labels) for idx in images])
    _,rep,group,size = np.unique(smallest,return_index=True,return_inverse=True,return_counts=True)
    flips = group[rep[:,None] ^ (1<<labels)]
    drive = csr_matrix((np.ones(flips.size), (np.repeat(np.arange(len(rep)),12),
                                               flips.ravel())),shape=(len(rep),)*2)
    positions = np.array(SQUARE)*5
    pairs = np.zeros((12,12))
    for i,j in combinations(labels,2):
        pairs[i,j] = 865723.02 / np.linalg.norm(positions[i]-positions[j])**6
    potential = np.einsum("ni,ij,nj->n",BITS,pairs,BITS)
    if not np.allclose(potential[rep[group]],potential,rtol=0,atol=1e-10):
        raise AssertionError("interaction violates orbit compression")
    return drive, group, size, potential[rep], BITS[rep].sum(1)


def simulate(params, steps=250):
    """Strang splitting with a short Taylor series for transverse evolution."""
    drive,group,size,V,number = orbit()
    psi = np.zeros((len(size),len(params)),complex)
    psi[group[0]] = 1
    t = (np.arange(steps)+0.5)/steps
    knots = np.linspace(0,1,5)
    edge = np.full((len(params),1),1e-9)
    amp = PchipInterpolator(knots,np.hstack([edge,params[:,:3]*OMEGA,edge]).T)(t)
    det = PchipInterpolator(knots,2*OMEGA*np.column_stack(
        [-np.ones(len(params)),params[:,3:],np.ones(len(params))]).T)(t)
    for a,d in zip(amp,det,strict=True):
        diag = np.exp((-0.5j/steps)*(V[:,None]-number[:,None]*d))
        base = psi*diag
        psi = base
        for k in range(7,0,-1):
            psi = base+(drive@psi)*((-0.5j/(steps*k))*a)
        psi *= diag
    prob = np.abs(psi[group].T)**2
    if np.max(abs(prob.sum(1)-1)) > 2e-5:
        raise ArithmeticError("norm drift")
    return prob/prob.sum(1,keepdims=True)


def screen():
    rng = np.random.default_rng(71223)
    params = rng.uniform([0]*3+[-1]*3,1,size=(256,6))
    terms = [spatial(positive_only=False),spatial(positive_only=True),
             _ring_weights(12,range(-6,7),4)]
    values,se = scores(simulate(params),matrices(terms))
    differences = (values[:,None]-values[None,:])*[1,1,-1]
    margins = np.min(differences/np.hypot(se[:,None],se[None,:]),axis=2)
    i,j = np.unravel_index(margins.argmax(),margins.shape)
    if margins[i,j] <= 0:
        raise RuntimeError("no concordant reversal")
    return dict(seed=71223,indices=[int(i),int(j)],count=int((margins>0).sum()),
                margin=float(margins[i,j]),normalized=params[[i,j]].tolist(),
                scores=values[[i,j]].tolist(),se=se[[i,j]].tolist())


if __name__ == "__main__":
    print(json.dumps(screen(),indent=2))
