"""Sharp fixed-population ambiguity of real complementary coherences.

Each partition describes a complete setting family with common axes
within its cells. Different partitions need not refine each other.
The solver is numerical. Exactness is a property of the written theorem.
"""
from itertools import combinations
import json
import numpy as np
from scipy.optimize import linprog


def incidence(partition):
    """Rows identify charge classes up to simultaneous sign reversal."""
    n = len(partition)
    if not 1<=n<=12:
        raise ValueError("use 1..12 sites")
    words = np.arange(2**(n-1))
    digits = 1-2*((words[:,None]>>np.arange(n-1,-1,-1))&1)
    group = np.array([[x==g for g in dict.fromkeys(partition)] for x in partition])
    charges = digits@group
    labels = [min(tuple(r),tuple(-r)) for r in charges]
    _,indices = np.unique(labels,axis=0,return_inverse=True)
    return np.eye(int(indices.max())+1)[indices.ravel()].T


def diameter(p,w,partitions):
    """Return two-sided diameter, indistinguishable shift and dual coefficients."""
    p,w = np.asarray(p,float),np.asarray(w,float)
    if not partitions or p.shape!=(2**len(partitions[0]),) or w.shape!=(len(p)//2,):
        raise ValueError("dimensions")
    if min(p)<0 or not np.isfinite(w).all() or abs(p.sum()-1)>1e-10 or not np.isfinite(p).all():
        raise ValueError("invalid input")
    r = np.sqrt(p[:len(w)]*p[::-1][:len(w)])
    a = np.vstack([incidence(g) for g in partitions])
    primal = linprog(-w,A_eq=a,b_eq=np.zeros(len(a)),bounds=list(zip(-r,r)),method="highs")
    if not primal.success:
        raise ArithmeticError(primal.message)
    d = primal.x
    dual = -primal.eqlin.marginals
    upper = float(r@abs(w-a.T@dual))
    np.testing.assert_allclose(a@d,0,atol=1e-8)
    np.testing.assert_allclose(w@d,upper,atol=1e-8,rtol=0)
    if np.max(abs(d)-r)>1e-8:
        raise ArithmeticError("positivity")
    return 2*upper,d,dual


def routing(p,w,menu,tolerance=1e-9):
    """Minimize the number of families from a small menu. Empty set allowed."""
    if len(menu)>12 or not menu or tolerance<0:
        raise ValueError("small nonempty menu and nonnegative tolerance required")
    base = 2*np.sqrt(np.asarray(p)*np.asarray(p)[::-1])[:len(w)]@np.abs(w)
    if base<=tolerance:
        return [],float(base)
    for k in range(1,len(menu)+1):
        for chosen in combinations(range(len(menu)),k):
            width,_,_ = diameter(p,w,[menu[i] for i in chosen])
            if width<=tolerance:
                return list(chosen),width
    return None,diameter(p,w,menu)[0]


def validate():
    """Independent median solution and explicit output probabilities for witnesses."""
    rng = np.random.default_rng(45102)
    comparisons = 0
    worst = 0.
    for n in range(2,7):
        for _ in range(12):
            p = rng.dirichlet(np.ones(2**n))
            w = rng.integers(-4,5,2**(n-1))
            groups = [rng.integers(0,k,n).tolist() for k in (1,2,3)]
            r = np.sqrt(p[:len(w)]*p[::-1][:len(w)])
            for j in (1,2,3):
                value,d,_ = diameter(p,w,groups[:j])
                if j==1:
                    hand = 0.
                    for row in incidence(groups[0]):
                        ids = np.where(row)[0]
                        hand += min(2*r[ids]@abs(w[ids]-z) for z in w[ids])
                    np.testing.assert_allclose(value,hand,atol=1e-8)
                rho = np.diag(p)+np.diag(np.r_[d,d[::-1]])[:,::-1]
                if np.linalg.eigvalsh(rho).min() < -1e-8:
                    raise ArithmeticError("witness")
                for group in groups[:j]:
                    basis = {}
                    for g in set(group):
                        z = rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
                        basis[g] = np.linalg.qr(z)[0]
                    u = np.ones((1,1))
                    for g in group:
                        u = np.kron(u,basis[g])
                    diff = 2*(rho-np.diag(p))
                    worst = max(worst,float(abs(np.diag(u@diff@u.conj().T)).max()))
                    comparisons+=1
    if worst>1e-8:
        raise ArithmeticError("distinguishable")
    return dict(lp_pairs=180,unitary_checks=comparisons,worst_discrepancy=worst)


if __name__=="__main__":
    print(json.dumps(validate(),indent=2))
