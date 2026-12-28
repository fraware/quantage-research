"""Full-space forward propagation from the ground state, no phase reduction."""
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from phase11.filter_design import REVERSE
from phase11.filter_native import N
from phase12.memory import certificate

WORDS = np.arange(256)
BITS = (WORDS[:,None] >> np.arange(7,-1,-1)) & 1
WEIGHT = BITS.sum(1)
POINTS = 5*np.array([(1,0),(2,0),(2,1),(2,2),(1,2),(0,2),(0,1),(1,1)])
V = sum(865723.02 * BITS[:,i]*BITS[:,j] / np.linalg.norm(POINTS[i]-POINTS[j])**6
        for i in range(8) for j in range(i))
ADJ = WORDS[:,None] ^ (1 << np.arange(7,-1,-1))
HIST = np.repeat([[12.,0.],[8.,-48.],[12.,48.]],[80,160,320],axis=0)
READ = np.pad(np.repeat(np.array(REVERSE[::-1])/1e9,80,axis=0),((352,180),(0,0)))


def filter_samples(a, pad):
    values = np.pad(a,pad)
    f = np.fft.rfftfreq(len(values))
    response = np.exp2(-31250*f**2)
    return np.fft.irfft(np.fft.rfft(values)*response,n=len(values))[pad-85:pad-85+len(a)]


def evolve(gap, phase, ramp, tol):
    cut = len(HIST)+gap
    cmd = np.vstack((HIST,np.zeros((gap,2)),READ))
    if phase is None:
        cmd[cut:] = 0
    rotation = np.exp(1j*np.where(np.arange(len(cmd))<cut+182,0,phase or 0))
    controls = np.column_stack((filter_samples(cmd[:,0],85)*rotation,
                                filter_samples(cmd[:,1],170)))
    waveform = CubicSpline(np.arange(len(cmd)+1),np.vstack((controls,[0,0])))
    def rhs(t,state):
        a,d = waveform(t)
        gain = .99+.02*max(t-cut,0)/N if ramp else 1.
        neighbors = state[ADJ]
        drive = a.real*neighbors.sum(axis=1)+1j*a.imag*(signed*neighbors).sum(axis=1)
        return -.001j*((V-d.real*WEIGHT)*state+.5*gain*drive)
    signed = 2*BITS-1
    end = cut if phase is None else len(cmd)
    psi = np.zeros(256,complex)
    psi[0] = 1
    ans = solve_ivp(rhs,(0,end),psi,t_eval=[end],method="DOP853",
                    atol=tol/100,rtol=tol,max_step=3)
    if not ans.success or abs(np.linalg.norm(ans.y[:,-1])-1)>1e-7:
        raise ArithmeticError("integration failure")
    out = ans.y[:,-1]
    if phase is None:
        return float(abs(out[85]+out[170])**2/2)
    return float(abs(out[0])**2)


def main():
    report = []
    cert = certificate()
    for gap, ramp in [(208,False),(208,True),(320,False)]:
        truth = evolve(gap,None,ramp,1e-10)
        values = [evolve(gap,2*np.pi*k/9,ramp,1e-10) for k in range(9)]
        delta = float(np.mean(values)-truth)
        limit = cert["gaps_ns"][gap]["ramp_upper" if ramp else "static_upper"]/cert["scale"]
        if abs(delta)>limit+1e-7:
            raise ArithmeticError("outside bound")
        report.append(dict(gap=gap,ramp=ramp,truth=truth,probabilities=values,bias=delta))
    print(json.dumps(report,indent=2,allow_nan=False))


if __name__=="__main__":
    main()
