"""Uniform bias guarantee for the filtered readout. See FILTER.md."""
import argparse
from fractions import Fraction as F
import json
from math import factorial, lcm
from multiprocessing import Pool

from phase10.device import COORDS
from phase10.robust import (GAIN_STEP, NODES, REVERSE as OLD, SCALE, bernstein,
                            exact_potential, inner, mult, sqrt_upper)
from phase11.filter_kernel import N, Q, cubic

DEGREE = 13
FILTER_BIAS = (4*F(101,100)+8)*F(N,1000)*F(8,Q)


def _symmetry():
    """Reflection across the register diagonal commutes with every H(t)."""
    perm = [COORDS.index((y,x)) for x,y in COORDS]
    if [perm[i] for i in perm] != list(range(8)):
        raise ValueError("invalid reflection")
    words = []
    for i in range(256):
        img = int("".join(f"{i:08b}"[j] for j in perm), 2)
        words.append(min(i,img))
    reps = sorted(set(words))
    inverse = [reps.index(i) for i in words]
    masks = [tuple(inverse[i ^ (1 << b)] for b in range(8)) for i in reps]
    return reps, inverse, masks


def _adjacent(u, masks):
    return [u[a]+u[b]+u[c]+u[d]+u[e]+u[f]+u[g]+u[h]
            for a,b,c,d,e,f,g,h in masks]


def propagate(node, controls):
    """Polynomial residual bound for the transposed propagator at one gain."""
    energies = exact_potential()
    unit = 6*Q
    den = lcm(800*unit, *(r.denominator for r in energies))
    reps, inverse, masks = _symmetry()
    base = [int(energies[i]*den) for i in reps]
    if any(base[j] != energies[i]*den for i,j in enumerate(inverse)):
        raise ValueError("interaction violates symmetry")
    weights = [i.bit_count()*(den//unit) for i in reps]
    scale = (396+node)*(den//(800*unit))
    zeros = [0]*len(reps)
    re, im = [SCALE]+zeros[1:], zeros
    error = 0
    for a,d in controls:
        a0,a1,a2,a3 = (x*scale for x in a)
        d0,d1,d2,d3 = d
        diag = [x-d0*w for x,w in zip(base,weights)]

        def advance(history, div):
            (u,v,p,q), (b,c,e,f) = history
            return [(h*x - w*(d1*y+d2*z+d3*t) + a0*i+a1*j+a2*k+a3*l)//div
                    for h,w,x,y,z,t,i,j,k,l in zip(diag,weights,u,v,p,q,b,c,e,f)]

        def shift(history, coeff):
            xs,adj = history
            return (coeff,*xs[:3]), (_adjacent(coeff,masks),*adj[:3])

        initial = ((zeros,)*4, (zeros,)*4)
        real,imag = shift(initial,re), shift(initial,im)
        for order in range(1,DEGREE+5):
            div = 1000*den*order
            r,s = advance(imag,div), advance(real,-div)
            error += 23
            if order <= DEGREE:
                re = [x+y for x,y in zip(re,r)]
                im = [x+y for x,y in zip(im,s)]
            else:
                # Missing coefficients are zero, so only the defect is charged.
                # Each representative describes at most two words.
                error += 2*sum(map(abs, r+s))
                r=s=zeros
            real,imag = shift(real,r), shift(imag,s)
    return [re[i] for i in inverse], [im[i] for i in inverse], F(error,SCALE)


def length(controls):
    """Bound integral of the absolute lattice drive by power coefficients."""
    return F(sum(12*abs(x) + 6*abs(y) + 4*abs(z) + 3*abs(w)
                 for (x,y,z,w),_ in controls), 12*6000*Q)


def interpolate(gram, errors, start, area):
    """Enclose the effect and expose the scalar interpolation weights."""
    omega = [F(1)]
    for j in range(NODES):
        omega = mult(omega,[start-j,1])
    lagrange = []
    propagation = F(0)
    for i,err in enumerate(errors):
        term = [F(1)]
        for j in range(NODES):
            if i != j:
                term = mult(term,[F(start-j,i-j),F(1,i-j)])
        lagrange.append(term)
        propagation += max(map(abs,bernstein(term)))*err*(2+err)

    square = [F(0)]*(2*NODES-1)
    for i,p in enumerate(lagrange):
        for j,q in enumerate(lagrange):
            for k,coef in enumerate(mult(p,q)):
                square[k] += gram[i][j]*coef
    effect = sqrt_upper(max(bernstein(square)))
    remainder = max(map(abs,bernstein(omega)))*(8*area*GAIN_STEP)**NODES/(2*factorial(NODES))
    return effect, propagation, remainder, list(zip(*map(bernstein,lagrange)))


def summarize(old, rows, area):
    """Compare old and new designs. Only the new design is gain-enclosed."""
    gram = [[inner(x,y) for y in rows] for x in rows]
    errors = [x[2] for x in rows]
    intervals = [interpolate(gram,errors,j,area) for j in range(NODES-1)]
    bound = max(sum(row[:3]) for row in intervals) + FILTER_BIAS
    if bound >= F(2,100):
        raise ArithmeticError("two-point error budget exceeded")
    r,s,err = old
    overlap = F((r[85]+r[170])**2+(s[85]+s[170])**2, 2*SCALE**2)
    witness = 1 - overlap - err*(2+err) - FILTER_BIAS
    if witness <= F(128,1000):
        raise ArithmeticError("old design failure unconfirmed")
    result = dict(gain=[0.99,1.01], bound=float(bound), numerator=bound.numerator, denominator=bound.denominator,
                  old_cat_abs_bias_lower=float(witness), old_state_error=float(err),
                  old_frobenius_lattice=float(sqrt_upper(inner(old,old))),
                  area_upper=float(area), filter_bias=float(FILTER_BIAS),
                  node_state_error=list(map(float,errors)),
                  node_frobenius_lattice=[float(sqrt_upper(gram[j][j])) for j in range(NODES)],
                  per_interval_effect_propagation_remainder=[list(map(float,row[:3])) for row in intervals])
    return result, intervals


def certify(workers, destination=None):
    """Replay the old nominal point and nine new nodes by integer arithmetic."""
    from phase11.filter_design import REVERSE
    from phase11.filter_sign import report

    if not 1 <= workers <= 4:
        raise ValueError("choose 1 through 4 workers")
    if GAIN_STEP != F(1,400) or NODES != 9:
        raise ValueError("unexpected interpolation rule")
    p = cubic(REVERSE)
    jobs = [(4,cubic(OLD))] + [(n,p) for n in range(NODES)]
    with Pool(workers) as pool:
        old,*rows = pool.starmap(propagate,jobs)
    result, intervals = summarize(old,rows,length(p))
    result["archived_sign"] = report(rows,intervals,FILTER_BIAS)
    if destination:
        with open(destination,"w") as out:
            json.dump([[x,y,float(err)] for x,y,err in rows],out)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,default=1)
    parser.add_argument("--rows",help="also write the nine integer rows and numerical error estimates")
    args = parser.parse_args()
    print(json.dumps(certify(args.workers,args.rows),indent=2,allow_nan=False))
