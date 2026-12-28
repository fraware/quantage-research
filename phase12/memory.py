"""Rigorous Gaussian memory bounds and a separate floating-point diagnostic.

Run from repository root with python -m phase12.memory. The default certificate
uses only rational arithmetic. The --probe option needs NumPy and SciPy.
"""
import argparse
import json
from fractions import Fraction as F
from functools import lru_cache

from phase11.filter_design import REVERSE

N = 4852
MAX_PREP = 100_000  # ns, includes gap
GAIN = F(101, 100)
DRIVE = 13
DET = 48
TINY = F(1, 10**60)
SCALE = 10**15
GAPS = (176, 184, 192, 196, 200, 204, 208, 224, 240, 256, 280, 300, 320, 352, 400)


def ceil_scaled(x, scale=SCALE):
    return -(-x.numerator * scale // x.denominator)


@lru_cache(None)
def tail(distance):
    """One-sided sum of the periodized Gaussian's unwrapped majorant."""
    if distance <= 0:
        raise ValueError("tail starts at positive integer distance")
    # exp(-x) <= (1+x/2^20)^(-2^20), round out after each square.
    base = 10**50
    v = ceil_scaled(1 / (1 + F(distance**2, 2200 * 2**20)), base)
    for _ in range(20):
        v = (v*v + base-1) // base
    return F(v, base*80) * (1 + F(2200, 2*distance+1))


def series(distance):
    """Second tail sum over samples receding from the source boundary."""
    return tail(distance) * (1 + F(2200, 2*distance+1))


def allowance(gap):
    """Universal extra absolute probability error in units of 10^-15."""
    if not 176 <= gap <= MAX_PREP:
        raise ValueError("gap outside certificate domain")
    alias = 2*tail(256) + TINY
    before_sum = series(438) + 2*series(256) + MAX_PREP*TINY
    after_sum = series(gap-84) + 6*series(256) + 2*N*TINY
    discrete = 5*(before_sum + after_sum)

    def candidate(width):
        local = tail(gap-84-width) + tail(437-width) + alias
        junction = 32*local + F(128, 2**width)
        area = discrete + junction/2
        return 4*(GAIN*DRIVE + DET)*area/1000, width
    error, width = min(candidate(w) for w in range(8, min(97, gap-84)))
    return dict(radius_ns=width, extra_upper=ceil_scaled(error))


def certificate():
    if len(REVERSE) != 54 or any(not 0 < a <= DRIVE*10**9 or
                                 abs(d) > DET*10**9 for a, d in REVERSE):
        raise ValueError("readout outside command bounds")
    rows = {}
    for gap in GAPS:
        row = allowance(gap)
        for key, base in (("static", 4216151), ("ramp", 13661049)):
            row[key + "_upper"] = base*10**6 + row["extra_upper"]
        rows[gap] = row
    if rows[208]["ramp_upper"] >= SCALE // 50:
        raise ArithmeticError("two-point target exceeded")
    return dict(scale=SCALE, max_preparation_ns=MAX_PREP, gaps_ns=rows)


def probe(native=False):
    """Compare global splines with two independently interpolated references."""
    import numpy as np
    from scipy.interpolate import CubicSpline

    def filter_channel(x, index):
        pad = 85*(index+1)
        padded = np.pad(x, pad)
        f = np.fft.fftfreq(len(padded))
        h = np.exp(-2*np.log(2)*(f/.008)**2)
        return np.fft.ifft(np.fft.fft(padded)*h).real[pad-85:pad-85+len(x)]

    def spline(command, phase):
        a, d = (filter_channel(x, i) for i, x in enumerate(command.T))
        z = np.column_stack((a*np.exp(1j*phase), d))
        return CubicSpline(np.arange(len(z)+1), np.pad(z, ((0,1),(0,0))))

    read = np.pad(np.repeat(np.asarray(REVERSE[::-1])/1e9, 80, axis=0),
                  ((352,180),(0,0)))
    # Both signs of detuning, a nonzero first amplitude, and phase across cut.
    hist = np.repeat([[12.,0.],[8.,-48.],[12.,48.]], [80,160,320], axis=0)
    phi = 8*np.pi/9
    ref = spline(read, np.full(N, phi))
    if native:
        return native_check(hist, read, filter_channel)
    values = {}
    for gap in (0, 120, 192, 208, 240, 256, 320):
        p = len(hist)+gap
        cmd = np.vstack((hist, np.zeros((gap,2)), read))
        phase = np.where(np.arange(len(cmd)) < p+182, 0., phi)
        full = spline(cmd, phase)
        cmd[p:] = 0.
        pre = spline(cmd, np.zeros_like(phase))
        t = np.arange(0,p+N,0.25)
        diff = abs(full(t) - np.vstack((pre(t[t<p]), ref(t[t>=p]-p))))
        # This is a sampled control envelope, not a measured fidelity error.
        cost = float(np.sum(1.01*diff[:,0]+diff[:,1])/1000)
        if gap in GAPS and cost > allowance(gap)["extra_upper"]/SCALE + 1e-10:
            raise ArithmeticError("control sample diagnostic exceeded allowance")
        values[gap] = cost
    return values


def native_check(hist, read, filter_channel):
    """Check all knots of two full Pulser schedules over all nine phases."""
    import numpy as np
    from pulser import Pulse, Register, Sequence
    from pulser.devices import AnalogDevice
    from pulser.sampler import sample
    from pulser_simulation import QutipBackendV2
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    runs = json.loads((root/"runs/20261227-phase-xii/continuous.json").read_text())

    points = [(1,0),(2,0),(2,1),(2,2),(1,2),(0,2),(0,1),(1,1)]
    reg = Register(dict(enumerate(5*np.array(points, float))))
    checks = {}
    for gap in (208, 320):
        cmd = np.vstack((hist, np.zeros((gap,2)), read))
        amp, det = (filter_channel(x, i) for i, x in enumerate(cmd.T))
        errors = []
        probabilities = []
        for phi in np.arange(9)*2*np.pi/9:
            seq = Sequence(reg, AnalogDevice)
            seq.declare_channel("ising","rydberg_global")
            for duration, a, d in ((80,12.,0.),(160,8.,-48.),(320,12.,48.)):
                seq.add(Pulse.ConstantPulse(duration,a,d,0.), "ising")
            seq.delay(gap+352, "ising")
            for a,d in reversed(REVERSE):
                seq.add(Pulse.ConstantPulse(80,a/1e9,d/1e9,float(phi)), "ising")
            seq.delay(180, "ising")
            if seq.get_duration(include_fall_time=True) != len(cmd):
                raise ValueError("unexpected concatenated duration")
            samples = sample(seq, modulation=True, extended_duration=len(cmd))
            ch = samples.channel_samples["ising"]
            actual = ch.amp.as_array()*np.exp(1j*ch.phase.as_array())
            phase = np.where(np.arange(len(cmd)) < len(hist)+gap+182, 0., phi)
            errors.append(float(max(abs(actual-amp*np.exp(1j*phase)).max(),
                                    abs(ch.det.as_array()-det).max())))
            config = QutipBackendV2.default_config.with_changes(with_modulation=True)
            out = QutipBackendV2(seq,config=config).run().final_state
            probabilities.append(float(out.bitstring_probabilities(cutoff=0.).get("00000000",0.)))
        direct = next(r["probabilities"] for r in runs if r["gap"]==gap and not r["ramp"])
        solver_error = float(np.max(np.abs(np.array(probabilities)-direct)))
        if not np.isfinite(solver_error) or solver_error > 2e-5:
            raise ArithmeticError(f"solver mismatch {solver_error}, {probabilities}")
        if not np.isfinite(errors).all() or max(errors) > 1e-8:
            raise ArithmeticError(f"modulation discrepancy {errors}")
        checks[gap] = dict(duration_ns=len(cmd), max_error=max(errors),
                           probabilities=probabilities, solver_error=solver_error)
    return checks


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--probe", action="store_true")
    parser.add_argument("--native", action="store_true")
    args = parser.parse_args()
    print(json.dumps(probe(args.native) if args.probe or args.native else certificate(),
                     indent=2, allow_nan=False))
