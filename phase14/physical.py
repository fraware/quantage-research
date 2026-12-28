"""Model sensitivity and exact correlated readout bounds for Phase XIII."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
import json
import math
from pathlib import Path
from phase11.filter_design import REVERSE

ROOT = Path(__file__).resolve().parents[1]
PREP = json.loads((ROOT/'phase13/prep.json').read_text())
WITNESS = json.loads((ROOT/'phase13/prep_witness.json').read_text())
P, Q = map(F, (WITNESS['null_upper'], WITNESS['alternative_lower']))


def waveform(bw, reference=False):
    """Fixed command window, cropping any extra tail."""
    import numpy as np
    from phase12.continuous import READ
    prefix = np.repeat(PREP['commands'], 20, axis=0)
    cmd = np.vstack((prefix, np.zeros((208, 2)), READ))
    if reference:
        cmd[1148:] = 0
    lag = round(480 * math.sqrt(2) / bw)
    result = []
    for i, x in enumerate(cmd.T):
        y = np.pad(x, lag * (i+1))
        f = np.fft.rfftfreq(len(y))
        mod = np.fft.irfft(np.fft.rfft(y)*np.exp2(-2*(1000*f/bw)**2), n=len(y))
        result.append(mod[i*lag:i*lag+6000])
    return np.array(result).T


def propagate(job):
    """Same full-space dynamics as phase12.continuous, no noise."""
    import numpy as np
    from scipy.integrate import solve_ivp
    from scipy.interpolate import CubicSpline
    from phase12.continuous import ADJ, BITS, V, WEIGHT
    bw, k, tol = job
    controls = waveform(bw, k < 0).astype(complex)
    if k >= 0:
        controls[1500 if bw == 5 else 1330:, 0] *= np.exp(2j*np.pi*k/9)
    waveform_spline = CubicSpline(np.arange(6001), np.vstack((controls, [0, 0])))
    signed = 2*BITS-1
    end = 1148 if k < 0 else 6000

    def rhs(t, state):
        a, d = waveform_spline(t)
        neighbors = state[ADJ]
        drive = a.real*neighbors.sum(axis=1)+1j*a.imag*(signed*neighbors).sum(axis=1)
        return -.001j*((V-d.real*WEIGHT)*state+.5*drive)

    psi = np.zeros(256, complex)
    psi[0] = 1
    ans = solve_ivp(rhs, (0, end), psi, t_eval=[end], method="DOP853",
                    atol=tol/100, rtol=tol, max_step=3)
    if not ans.success or abs(np.linalg.norm(ans.y[:, -1])-1)>1e-7:
        raise ArithmeticError("integration failure")
    out = ans.y[:, -1]
    return float(abs(out[85]+out[170])**2/2 if k < 0 else abs(out[0])**2)


def surrogate():
    import numpy as np
    delta = waveform(5)-waveform(8)
    report = dict(peak_abs=np.max(abs(delta),axis=0).tolist(),
                  rms=np.mean(delta**2,axis=0)**.5, final=waveform(5)[-1].tolist())
    report['rms'] = report['rms'].tolist()
    with ProcessPoolExecutor(3) as pool:
        for bw, tol in [(5, 1e-10), (5, 1e-12), (8, 1e-10)]:
            truth, *values = pool.map(propagate, [(bw,k,tol) for k in range(-1,9)])
            if bw == 8:
                expected = [PREP['truth'], *PREP['probabilities']]
            elif tol == 1e-10:
                previous = [truth, *values]
                expected = previous
            else:
                expected = previous
            np.testing.assert_allclose([truth,*values], expected, atol=1e-7, rtol=0)
            report[f'{bw}MHz_{tol}'] = dict(reference=truth, phases=values,
                                           mean=float(np.mean(values)))
    return report


def require(valid):
    if not valid:
        raise ArithmeticError("physical audit invariant failed")


def native():
    """Validate layout with stock device and a restricted filling proxy."""
    from dataclasses import replace
    from pulser.devices import AnalogDevice
    from pulser.register import RegisterLayout
    from phase12.continuous import POINTS
    proxy = replace(AnalogDevice, min_layout_traps=60, max_layout_traps=217,
                    min_layout_filling=.35, max_layout_filling=.55,
                    pre_calibrated_layouts=())
    grid = [(5*i-17.5, 5*j-17.5) for i in range(8) for j in range(8)
            if i not in (0,7) or j not in (0,7)]
    result = {}
    for points in (grid, grid+[(-17.5,-17.5)]):
        layout = RegisterLayout(points)
        traps = layout.get_traps_from_coordinates(*(POINTS-2.5))
        reg = layout.define_register(*traps)
        AnalogDevice.validate_register(reg)
        proxy.validate_layout(layout)
        try:
            proxy.validate_layout_filling(reg)
        except Exception as exc:
            if len(points) != 61 or type(exc).__name__ != 'MinQubitNumberError':
                raise
            result[61] = type(exc).__name__
        else:
            require(len(points) == 60)
            result[60] = list(map(int,traps))
    return result


A, B = F(1,100), F(5,100)


def endpoints(e):
    return P*(1-A+e)+(1-P)*(B+e), Q*(1-8*(A+e))


U, L = endpoints(0)
CRITICAL = (L-U)/(1+8*Q)


def distribution(null, e, *, fp=A, fn=B, alternative=Q):
    """Extremizing joint law. Nonzero true words have weight 1 or 8."""
    a, b = (fp-e, fn+e) if null else (fp, fn)
    s = (7*a-b)/7
    h = 0 if null else ((fp-e)/(1-alternative)-s)/(1-8*b/7-s)
    require(0 <= h <= 1)
    singles = [1 << i for i in range(8)]
    p = P if null else alternative
    inputs = {0:p, 255:(1-p)*h, **{x:(1-p)*(1-h)/8 for x in singles}}
    result = [F(0)]*256
    for x, mass in inputs.items():
        if not mass:
            continue
        if x == 0:
            row = {0:1-a, 255:a} if null else {
                0:1-8*(fp+e), **{y:fp+e for y in singles}}
        elif x == 255:
            row = {255:1-8*b/7, **{y:b/7 for y in singles}}
        elif null:
            row = {0:b, 255:a, x:1-a-b}
        else:
            row = {255:s, x:1-b-s, **{y:b/7 for y in singles if y != x}}
        require(sum(row.values()) == 1 and min(row.values()) >= 0)
        for mask in singles:
            rate = sum(v for y,v in row.items() if (x^y)&mask)
            require(abs(rate-(fn if x&mask else fp)) <= e)
        for y, v in row.items():
            result[y] += mass*v
    require(sum(result) == 1 and result[255] == fp-e)
    return result


def exact():
    report = []
    for e in [F(0), F(1,1000), F(2,1000), CRITICAL, F(3,1000)]:
        u, l = endpoints(e)
        x, y = [distribution(flag,min(e,CRITICAL)) for flag in (True,False)]
        tv = sum(abs(i-j) for i,j in zip(x,y))/2
        require(tv == max(0,l-u))
        shots = math.ceil(6/tv**2) if tv else None
        report.append(dict(tolerance=e, null_ceiling=u, alternative_floor=l,
                           minimum_tv=tv, shots=shots,
                           threshold=(l+u)/2 if tv else None))
    # Counterexample to reusing the independent-detector threshold.
    high, low = F(95,94)**8, F(5,94)**8
    cutoff = math.ceil(1200*(F(573,1000)-low)/(high-low))
    a, d = U.numerator, U.denominator
    tail = F(sum(math.comb(1200,i)*a**i*(d-a)**(1200-i)
                 for i in range(cutoff,1201)), d**1200)
    require(tail > F(9,10))
    # Published example marginals. Enlarge the alternative vacuum mass
    # until its disjoint-error lower envelope meets the null ceiling.
    fp, fn = F(1,40), F(1,10)
    q_star = (P*(1-fp)+(1-P)*fn)/(1-8*fp)
    require(Q <= q_star < 1)
    null, alt = [distribution(flag, F(0), fp=fp, fn=fn, alternative=q_star)
                 for flag in (True,False)]
    require(null == alt)
    collision = dict(alternative=q_star, vacuum=null[0], singleton=null[1], ones=null[-1])
    return dict(snapshot_collision=collision, critical=CRITICAL, rows=report, old_cutoff=cutoff,
                old_false_positive_ppm_floor=int(tail*10**6),
                below_min_prep=[i for i,(a,_) in enumerate(PREP['commands']) if 0<a<math.pi/10],
                below_min_read=[i for i,(a,_) in enumerate(REVERSE[::-1]) if 0<a/1e9<math.pi/10])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--native', action='store_true')
    mode.add_argument('--surrogate', action='store_true')
    args = parser.parse_args()
    action = native if args.native else surrogate if args.surrogate else exact
    print(json.dumps(action(), indent=2, default=str, allow_nan=False))
