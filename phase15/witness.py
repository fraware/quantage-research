"""One-sided, ideal testing of an unpropagated phase against a phase cat."""
from itertools import product
import json
import numpy as np
from phase15.physical import require


def states(n):
    # Relabel the site holding the phase first. Both pure states are known.
    actual=np.zeros(2**n,complex)
    target=actual.copy()
    actual[0],actual[2**(n-1)]=1,1j
    target[0],target[-1]=1,1j
    return np.array([target,actual])/np.sqrt(2)


def adaptive(n):
    psi=states(n).reshape(2,2,-1)
    # First remove the phase at that site with S dagger.
    psi[:,1,:]*=-1j
    X=np.array([[0,1],[1,0]])
    Z=np.diag([1,-1])
    _,basis=np.linalg.eigh((Z-X)/np.sqrt(2))
    masses=np.zeros(2)
    for u in basis.T:
        first=np.einsum('i,aij->aj',u,psi)
        for outcomes in product([1,-1],repeat=n-2):
            pair=first
            for sign in outcomes:
                pair=np.einsum('i,aij->aj',np.array([1,sign])/np.sqrt(2),pair.reshape(2,2,-1))
            accept=np.array([u[0],np.prod(outcomes)*u[1]])
            masses+=abs(pair@accept)**2
    np.testing.assert_allclose(masses,[1,.25],rtol=0,atol=2e-12)
    return 2**(n-1)


def fixed(n):
    # Among fixed Cartesian settings accept exactly the target support.
    bases={'Z':np.eye(2),'X':np.array([[1,1],[1,-1]])/np.sqrt(2),
           'Y':np.array([[1,-1j],[1,1j]])/np.sqrt(2)}
    probs=[]
    for labels in product(bases,repeat=n):
        arr=states(n).reshape((2,)+(2,)*n)
        for i,k in enumerate(labels,1):
            arr=np.moveaxis(np.tensordot(bases[k],arr,axes=(1,i)),0,i)
        p,q=abs(arr.reshape(2,-1))**2
        probs.append(sum(q[p>1e-12]))
    require(abs(min(probs)-.5)<1e-12,'fixed Pauli comparator')
    return len(probs)


if __name__=='__main__':
    print(json.dumps(dict(adaptive_branches={n:adaptive(n) for n in range(2,11)},
                          fixed_settings={n:fixed(n) for n in range(2,7)},
                          target_acceptance=1,actual_acceptance=.25,fixed_pauli_best=.5),indent=2))
