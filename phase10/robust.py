"""Uniform-in-gain readout bound via integer propagation and interpolation.

Run python -m phase10.robust [--workers N] from the repository root.
No optimizer, random samples or native emulation enter the certificate.
"""
import argparse
from fractions import Fraction as F
import json
from math import comb, factorial, isqrt, lcm
from multiprocessing import Pool

from phase10.repair_device import IDLE, STEP, UNIT, exact_potential

# Reverse chronological order. Each pair is amplitude, detuning in 10^-9 rad/us.
REVERSE = [
    (1359188000, -19726385000),
    (4331896000, -13248726000),
    (1227668000, -19579093000),
    (4045837000, -21368219000),
    (5822932000, -21947557000),
    (9012289000, -19181711000),
    (5925728000, -15186000000),
    (8189326000, -15299724000),
    (960875000, -25535836000),
    (68170000, -27110142000),
    (2806734000, -12371357000),
    (1953980000, -23649868000),
    (12372417000, -16490930000),
    (12326729000, -13879793000),
    (10628642000, 6358419000),
    (12499014000, -6027821000),
    (8865363000, 9571929000),
    (9114216000, -1859612000),
    (8112167000, -2217383000),
    (8433126000, -10057653000),
    (8669196000, -15472796000),
    (8363404000, -14004402000),
    (10668804000, -16824793000),
    (6392507000, 10125358000),
    (7909805000, -19331647000),
    (7019209000, 17231433000),
    (8902549000, -5380053000),
    (7997202000, 2190067000),
    (9328503000, 3873358000),
    (12550000000, -5610063000),
    (9750311000, 3330763000),
    (11046510000, -28173062000),
    (7938039000, 2513514000),
    (12549979000, -21721574000),
    (7818999000, 10157239000),
    (5513606000, 15378150000),
    (8119652000, -12469672000),
    (3504087000, 31904945000),
    (8468902000, 4079577000),
    (6721178000, 23729751000),
    (9350796000, 14531509000),
    (7294036000, 23113662000),
    (8904281000, 8797147000),
    (6133795000, 24563291000),
    (6230302000, 20531651000),
    (6235166000, 10879226000),
    (5759948000, 23147466000),
    (8921608000, 16410887000),
    (8803080000, 21635010000),
    (10703207000, 21165860000),
    (9848449000, 20522751000),
    (7862219000, 24870274000),
    (5122509000, 29300830000),
    (4420859000, 9501090000),
]
SCALE = 10**20
DEGREE = 18
NODES = 9
GAIN_STEP = F(1, 400)


def propagate(node):
    """Fixed-point polynomial propagation at gain 0.99 + node/400."""
    energies = exact_potential()
    den = lcm(800*UNIT, *(r.denominator for r in energies))
    base = [int(x*den) for x in energies]
    masks = [tuple(i ^ (1 << b) for b in range(8)) for i in range(256)]
    re, im = [SCALE]+[0]*255, [0]*256
    error = 0
    for a,d,duration in [(*pair, STEP) for pair in REVERSE] + [(0,0,IDLE)]:
        drive = a*(396+node)*(den//(800*UNIT))
        diag = [x-d*(den//UNIT)*i.bit_count() for i,x in enumerate(base)]

        def multiply(u, divisor):
            if not drive:
                return [x*y//divisor for x,y in zip(diag,u)]
            return [(x*y + drive*(u[b]+u[c]+u[e]+u[f]+u[g]+u[h]+u[j]+u[k]))//divisor
                    for x,y,(b,c,e,f,g,h,j,k) in zip(diag,u,masks)]
        if duration % 2:
            raise ValueError("two-nanosecond substep required")
        for _ in range(duration//2):
            r, s = re, im
            for order in range(1,DEGREE+1):
                div = 500*den*order
                r, s = multiply(s,div), multiply(r,-div)
                re = [x+y for x,y in zip(re,r)]
                im = [x+y for x,y in zip(im,s)]
            div = 500*den*(DEGREE+1)
            tail = multiply(s,div) + multiply(r,-div)
            error += 23*(DEGREE+1) + sum(map(abs,tail))
    return re,im,F(error,SCALE)


def inner(left,right):
    """Frobenius product of two approximate twirled effects minus the target."""
    x,y,_ = left
    u,v,_ = right
    real,imag = [0]*9,[0]*9
    for i in range(256):
        k = i.bit_count()
        real[k] += x[i]*u[i]+y[i]*v[i]
        imag[k] += x[i]*v[i]-y[i]*u[i]
    gram = sum(a*a+b*b for a,b in zip(real,imag))
    overlap = sum((a[85]+a[170])**2 for a in (x,y,u,v))
    return 1+F(gram,SCALE**4)-F(overlap,2*SCALE**2)


def mult(p,q):
    """Power series product, coefficients in ascending order."""
    out = [F(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            out[i+j] += a*b
    return out


def bernstein(p):
    """Power to Bernstein coefficients on the local unit interval."""
    d = len(p)-1
    return [sum(F(comb(i,j),comb(d,j))*p[j] for j in range(i+1))
            for i in range(d+1)]


def sqrt_upper(q):
    if q < 0:
        raise ArithmeticError("negative squared bound")
    return F(isqrt((q.numerator*SCALE**2)//q.denominator)+1,SCALE)


def interpolate(gram, errors, start):
    """Bound expectation errors on node coordinates [start,start+1]."""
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
    length = F(8*STEP*sum(a for a,_ in REVERSE), 1000*UNIT)*GAIN_STEP
    remainder = max(map(abs,bernstein(omega)))*length**NODES/(2*factorial(NODES))
    return effect, propagation, remainder


def certify(workers):
    if not 1 <= workers <= NODES:
        raise ValueError("choose 1 through 9 workers")
    if len(REVERSE)!=54 or not all(0<a<=12550000000 and abs(d)<=48000000000 for a,d in REVERSE):
        raise ValueError("invalid schedule")
    if workers == 1:
        rows = list(map(propagate,range(NODES)))
    else:
        with Pool(workers) as pool:
            rows = pool.map(propagate,range(NODES))
    gram = [[inner(x,y) for y in rows] for x in rows]
    errors = [x[2] for x in rows]
    intervals = [interpolate(gram,errors,j) for j in range(NODES-1)]
    bound = max(map(sum,intervals))
    if bound >= F(2,100):
        raise ArithmeticError("two-point error budget exceeded")
    return dict(bound=float(bound), numerator=bound.numerator, denominator=bound.denominator,
                node_state_error=list(map(float,errors)),
                node_frobenius=[float(sqrt_upper(gram[j][j])) for j in range(NODES)],
                per_interval_effect_propagation_remainder=[list(map(float,row)) for row in intervals])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,default=1)
    print(json.dumps(certify(parser.parse_args().workers),indent=2))
