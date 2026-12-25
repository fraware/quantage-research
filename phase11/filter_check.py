"""Independent numerical and exact polynomial diagnostics for the filter proof."""
from fractions import Fraction as F
import json
from math import comb, factorial, prod

import numpy as np
from scipy.interpolate import CubicSpline

from phase11.filter_design import REVERSE
from phase11.filter_drift import _basis, lengths, WIDTH
from phase11.filter_kernel import cubic, samples, Q, N
from phase11.filter_native import filtered
from phase11.stress import row, PHASES


def check_basics():
    """Compare integer controls to SciPy and FFT reconstruction."""
    exact = np.array(samples(REVERSE),float)/Q
    fft = np.vstack((filtered(REVERSE),[0.,0.]))
    spline = CubicSpline(np.arange(N+1),fft)
    coeff = np.array(cubic(REVERSE),float)/(6*Q)
    diff = 0.
    for x in np.linspace(0,1,11):
        value = coeff @ (x**np.arange(4))
        expected = spline(N-np.arange(N)-x)
        diff = max(diff,float(np.max(abs(value-expected))))
    if diff > 8e-12:
        raise ArithmeticError("waveform test mismatch")
    return dict(sample_max=float(abs(exact-fft).max()), cubic_max=diff)


def check_basis():
    """Exact reproduction of degree k-1. Verify the limiting degree-k error."""
    k = WIDTH
    for j in range(k-1):
        matrix,bound,lebesgue = _basis(j)
        for t in (F(i,10) for i in range(11)):
            basis = [comb(k-1,i)*t**i*(1-t)**(k-1-i) for i in range(k)]
            weights = [sum(a*b for a,b in zip(column,basis)) for column in zip(*matrix)]
            if sum(map(abs,weights)) > lebesgue:
                raise ArithmeticError("Lebesgue constant")
            for degree in range(k+1):
                error = (j+t)**degree - sum(w*i**degree for i,w in enumerate(weights))
                target = prod(j+t-i for i in range(k)) if degree==k else 0
                if error != target or abs(error) > bound*factorial(k):
                    raise ArithmeticError("polynomial reproduction")
    return True


def check_ramps():
    """Compare off-grid effects to tensor interpolation using full-space ODE."""
    k = WIDTH
    lens = list(map(float,lengths(cubic(REVERSE))))
    nodes = range(k)
    def effect(x,y):
        r = row(REVERSE,.99+x/200,.99+y/200)
        a = PHASES*r
        return a.conj().T@a/9
    table = np.array([[effect(i,j) for j in nodes] for i in nodes])
    def weights(x):
        return np.array([prod((x-j)/(i-j) for j in nodes if i!=j) for i in nodes])
    tests = []
    for x,y in [(.37,3.54),(3.68,.42),(1.5,2.52)]:
        predicted = np.einsum("i,j,ijkl->kl",weights(x),weights(y),table)
        error = float(abs(np.linalg.eigvalsh(predicted-effect(x,y))).max())
        rx,ry = [abs(prod(z-j for j in nodes))*v**k/factorial(k)
                 for z,v in zip((x,y),lens)]
        limit = (rx+ry+rx*ry)/2
        if error > limit:
            raise ArithmeticError("off-grid residual")
        tests.append(dict(start=.99+x/200,stop=.99+y/200,error=error,limit=limit))
    return tests


if __name__ == "__main__":
    print(json.dumps(dict(basic=check_basics(),basis=check_basis(),ramps=check_ramps()),indent=2))
