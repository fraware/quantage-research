"""Independent full-space propagation and gain stress tests, outside the certificate.

A separate adaptive DOP853 integrator uses SciPy's cubic spline, an
uncompressed 256-component vector and actual site distances. The kernel
comparison against native samples is performed by filter_native separately.
"""
import json
from itertools import product
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from phase11.filter_native import filtered, probes, N, COORDS
from phase11.filter_design import REVERSE
from phase10.robust import REVERSE as OLD

BITS = ((np.arange(256)[:,None] >> np.arange(7,-1,-1)) & 1)
WEIGHT = BITS.sum(1)
SHIFTS = np.arange(256)[:,None] ^ (1 << np.arange(8))
PHASES = np.exp(-2j*np.pi*np.outer(np.arange(9),WEIGHT)/9)
CAT = np.zeros(256)
CAT[[85,170]] = 1/np.sqrt(2)


def row(schedule, start=1., stop=1., detuning=0., tolerance=2e-10):
    positions = np.array(COORDS)*5.
    potential = sum(865723.02 * BITS[:,i]*BITS[:,j] /
                    np.linalg.norm(positions[i]-positions[j])**6
                    for i in range(8) for j in range(i))
    waveform = CubicSpline(np.arange(N+1),np.vstack([filtered(schedule),[0.,0.]]))

    def rhs(t,u):
        amplitude,delta = waveform(t)
        gain = start + (stop-start)*t/N
        return 1j*.001*((potential-(delta+detuning)*WEIGHT)*u
                         + (.5*gain*amplitude)*u[SHIFTS].sum(1))

    initial = np.zeros(256,complex)
    initial[0] = 1.
    solution = solve_ivp(rhs,(N,0),initial,method="DOP853",t_eval=[0.],
                         rtol=tolerance,atol=tolerance/100,max_step=3.)
    if not solution.success:
        raise ArithmeticError(solution.message)
    u=solution.y[:,-1]
    if abs(np.linalg.norm(u)-1)>1e-7:
        raise ArithmeticError("norm drift")
    return u


def evaluate(rows):
    # Work in the span of the nine effects and the target projector.
    mat = np.vstack([rows/3,CAT])
    q,r = np.linalg.qr(mat.conj().T)
    block = (r*np.array([1]*9+[-1]))@r.conj().T
    values,vectors = np.linalg.eigh(block)
    idx = np.argmax(abs(values))
    psi = q@vectors[:,idx]
    return float(abs(values[idx])),psi


def main():
    report={}
    bank=[]
    for label,schedule,g0,g1,offset in [
        ("original",OLD,1,1,0),("low",REVERSE,.99,.99,0),
        ("nominal",REVERSE,1,1,0),("high",REVERSE,1.01,1.01,0),
        ("up",REVERSE,.99,1.01,0),("down",REVERSE,1.01,.99,0),
        ("plus_detuning",REVERSE,1,1,.01),("minus_detuning",REVERSE,1,1,-.01)]:
        u=row(schedule,g0,g1,offset)
        rows=PHASES*u
        if label in ("low","high"):
            bank.append(rows)
        report[label]=dict(operator_error=evaluate(rows)[0],
                           estimates=(abs(probes()@rows.T)**2).mean(1).tolist())
    bank=np.array(bank)
    def worst(sequence):
        rows=bank[list(sequence),np.arange(9)]
        return evaluate(rows)[0]
    settings=max(product(range(2),repeat=9),key=worst)
    rows=bank[list(settings),np.arange(9)]
    bias,psi=evaluate(rows)
    random_effect=np.mean([abs(v@psi)**2 for v in bank],axis=1)
    report["phase_locked"]=dict(low_high=list(settings),operator_error=bias,
            true=float(abs(CAT@psi)**2),observed=float(np.mean(abs(rows@psi)**2)),
            randomized=float(np.mean(random_effect[list(settings)])),
            witness=[[float(z.real),float(z.imag)] for z in psi])
    print(json.dumps(report,indent=2,allow_nan=False))


if __name__=="__main__":
    main()
