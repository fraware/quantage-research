"""Exploratory extension to arbitrary linear gain ramps over 4.852 us."""
import argparse
from fractions import Fraction as F
import json
from itertools import product
from math import factorial, lcm
from multiprocessing import Pool

from phase10.robust import SCALE, bernstein, exact_potential, inner, mult, sqrt_upper
from phase11.filter_certificate import _adjacent, _symmetry, FILTER_BIAS
from phase11.filter_design import REVERSE
from phase11.filter_kernel import N, Q, cubic

WIDTH = 5
DEGREE = 10
NODES = list(product(range(WIDTH),repeat=2))


def propagate(left,right,controls):
    """Integer residual for gain endpoints (198+left)/200,(198+right)/200."""
    energies = exact_potential()
    unit = 6*Q
    den = lcm(400*unit*N, *(r.denominator for r in energies))
    reps, inverse, masks = _symmetry()
    base = [int(energies[i]*den) for i in reps]
    if any(base[j] != energies[i]*den for i,j in enumerate(inverse)):
        raise ValueError("interaction violates symmetry")
    weights = [i.bit_count()*(den//unit) for i in reps]
    scale = den//(400*unit*N)
    zeros = [0]*len(reps)
    re, im = [SCALE]+zeros[1:], zeros
    error = 0
    for j,(a,d) in enumerate(controls):
        # t/T=(N-j-x)/N for reversed fractional time x on this interval.
        gain = ((198+right)*N+(left-right)*j)*scale
        slope = (left-right)*scale
        a0,a1,a2,a3,a4 = (gain*x+slope*y for x,y in zip((*a,0),(0,*a)))
        d0,d1,d2,d3 = d
        diag = [x-d0*w for x,w in zip(base,weights)]

        def advance(history, div):
            (u,v,p,q), (b,c,e,f,g) = history
            return [(h*x - w*(d1*y+d2*z+d3*t) + a0*i+a1*j+a2*k+a3*l+a4*m)//div
                    for h,w,x,y,z,t,i,j,k,l,m in zip(diag,weights,u,v,p,q,b,c,e,f,g)]

        def shift(history, coeff):
            xs,adj = history
            return (coeff,*xs[:3]), (_adjacent(coeff,masks),*adj[:4])

        initial = ((zeros,)*4,(zeros,)*5)
        real,imag = shift(initial,re), shift(initial,im)
        for order in range(1,DEGREE+6):
            div = 1000*den*order
            r,s = advance(imag,div), advance(real,-div)
            error += 23
            if order <= DEGREE:
                re = [x+y for x,y in zip(re,r)]
                im = [x+y for x,y in zip(im,s)]
            else:
                error += 2*sum(map(abs, r+s))
                r=s=zeros
            real,imag = shift(real,r), shift(imag,s)
    return [re[i] for i in inverse], [im[i] for i in inverse], F(error,SCALE)


def generate(workers):
    if not 1 <= workers <= 4:
        raise ValueError("choose 1 through 4 workers")
    controls = cubic(REVERSE)
    jobs = [(i,j,controls) for i,j in NODES]
    with Pool(workers) as pool:
        return pool.starmap(propagate,jobs,chunksize=1)


def lengths(controls):
    """Bound derivative lengths, including the 1/200 endpoint step."""
    mass = [12*abs(x) + 6*abs(y) + 4*abs(z) + 3*abs(w)
            for (x,y,z,w),_ in controls]
    # First endpoint factor (j+x)/N, last endpoint factor (N-j-x)/N.
    def bound(values):
        return F(8*sum((j+1)*v for j,v in enumerate(values)), 200*N*12*6000*Q)
    return bound(mass),bound(reversed(mass))


def _basis(start):
    """Exact local Bernstein weights, remainder product and Lebesgue bound."""
    nodes = range(WIDTH)
    omega = [F(1)]
    for j in nodes:
        omega = mult(omega,[start-j,1])
    coefficients = []
    for i in nodes:
        term = [F(1)]
        for j in nodes:
            if i != j:
                term = mult(term,[F(start-j,i-j),F(1,i-j)])
        coefficients.append(bernstein(term))
    basis = list(zip(*coefficients,strict=True))
    return (basis, max(map(abs,bernstein(omega)))/factorial(WIDTH),
            max(sum(map(abs,b)) for b in basis))


def _cell(gram,errors,lens,left,right):
    """Bound the interpolated effect via its operator-valued Bernstein net."""
    bx,mx,lx = left
    by,my,ly = right
    effect = propagation = F(0)
    for u,v in product(bx,by):
        weights = [x*y for x,y in product(u,v)]
        active = [(i,c) for i,c in enumerate(weights) if c]
        square = sum(c*d*gram[i][j] for i,c in active for j,d in active)
        effect = max(effect,sqrt_upper(square))
        propagation = max(propagation,sum(abs(c)*errors[i] for i,c in active))
    rx,ry = mx*lens[0]**WIDTH,my*lens[1]**WIDTH
    # Two independent univariate telescoping bounds, then the mixed bound.
    telescoping = min(rx+lx*ry,ry+ly*rx)/2
    mixed = (rx+ry+rx*ry)/2
    return effect,propagation,telescoping,mixed


def summarize(rows):
    from phase11.filter_ramp_sign import report
    if len(rows) != len(NODES):
        raise ValueError("wrong number of gain nodes")
    gram = [[inner(x,y) for y in rows] for x in rows]
    errors = [eps*(2+eps) for _,_,eps in rows]
    lens = lengths(cubic(REVERSE))
    basis = list(map(_basis,range(WIDTH-1)))
    cells = [_cell(gram,errors,lens,x,y) for x,y in product(basis,basis)]
    simple = max(e+p+t for e,p,t,_ in cells)+FILTER_BIAS
    bound = max(e+p+m for e,p,_,m in cells)+FILTER_BIAS
    if max(simple,bound) >= F(2,100):
        raise ArithmeticError("two-point error budget exceeded")
    return dict(bound=float(bound), numerator=bound.numerator, denominator=bound.denominator,
                telescoping_bound=float(simple), gain_endpoints=[.99,1.01],
                archived_sign=report(rows,basis,lens,FILTER_BIAS),
                derivative_lengths=list(map(float,lens)), filter_bias=float(FILTER_BIAS),
                node_state_error=[float(e) for _,_,e in rows],
                node_frobenius_lattice=[float(sqrt_upper(gram[j][j])) for j in range(len(rows))],
                cells_effect_propagation_telescoping_mixed=[list(map(float,row)) for row in cells])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,default=1)
    args = parser.parse_args()
    print(json.dumps(summarize(generate(args.workers)),indent=2,allow_nan=False))
