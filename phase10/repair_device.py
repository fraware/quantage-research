"""Exploratory phase-cycled fidelity measurement, certified in a square-pulse model.

Run python -m phase10.repair_device for the exact-integer bound and diagnostics.
Add the pinned Pulser checkout as a positional argument to emulate two probes.
"""
import argparse
from fractions import Fraction
from itertools import combinations
import json
from math import isqrt, lcm
from pathlib import Path

import numpy as np

from phase10.device import COORDS, DRIVE, TARGET, WEIGHT, geometry, inputs, notebook

# Amplitude and detuning in 10^-9 rad/us, in REVERSE chronological order.
REVERSE = [
    (4907935000, -19261052000),
    (6884743000, -15443352000),
    (3151473000, -21527933000),
    (12587000, -23313029000),
    (2692365000, -17338099000),
    (6173813000, -15156499000),
    (6955813000, -16476448000),
    (5974356000, -16948593000),
    (2728789000, -23663709000),
    (322379000, -24587058000),
    (5966838000, -14476819000),
    (7343850000, -19200578000),
    (12424813000, -16687278000),
    (10905629000, -13631328000),
    (10398707000, -662409000),
    (11664684000, -4053606000),
    (10655711000, 7592257000),
    (12550000000, -4505913000),
    (11519476000, 3074766000),
    (12550000000, -10351321000),
    (12543541000, -11250127000),
    (10746073000, -8700949000),
    (8404779000, -6067373000),
    (8085532000, 3953459000),
    (10272715000, -165510000),
    (10934549000, -1892746000),
    (10323870000, 7753500000),
    (12550000000, -7387637000),
    (10876588000, 8874212000),
    (12288005000, -2602322000),
    (10258592000, 3473899000),
    (10138701000, -2417976000),
    (12446486000, -8489482000),
    (12547701000, -8122149000),
    (11423987000, -4892917000),
    (10661210000, 10590167000),
    (10407517000, 8067252000),
    (8680002000, 17457036000),
    (9086295000, 15661673000),
    (7946564000, 19651064000),
    (8947226000, 17562856000),
    (8759776000, 17438953000),
    (8698939000, 19897460000),
    (8232877000, 17442537000),
    (7914347000, 17597596000),
    (8434373000, 16809657000),
    (7820787000, 20461101000),
    (8377334000, 17317794000),
    (7867159000, 26795220000),
    (7350501000, 16576887000),
    (4966690000, 27273082000),
    (5128047000, 33171836000),
    (3724106000, 10341338000),
    (723213000, 12939496000),
]
UNIT = 10**9
IDLE = 352
STEP = 80
PHASES = np.arange(9) * (2*np.pi/9)


def exact_potential():
    """Exact diagonal in rad/us on 5 um coordinates with C6=865723.02."""
    energies = [Fraction(0)]*256
    for i, j in combinations(range(8), 2):
        r2 = sum((x-y)**2 for x, y in zip(COORDS[i], COORDS[j]))*25
        coupling = Fraction(86572302, 100*r2**3)
        mask = (128 >> i) | (128 >> j)
        for word in range(256):
            if word & mask == mask:
                energies[word] += coupling
    return energies


def certify():
    """Bound the error on every input density matrix by integer arithmetic.

    A polynomial with rounded Taylor coefficients solves the Schrodinger
    equation up to a residual bounded by coefficient defects. Unitarity
    makes these absolute errors additive. See REPAIR_DEVICE.md for details.
    """
    energies = exact_potential()
    den = lcm(2*UNIT, *(r.denominator for r in energies))
    base = [int(x*den) for x in energies]
    masks = [tuple(i ^ (1 << b) for b in range(8)) for i in range(256)]
    scale = 10**21
    degree = 18
    re, im = [scale]+[0]*255, [0]*256
    error = 0
    for a,d,duration in [(*pair, STEP) for pair in REVERSE] + [(0,0,IDLE)]:
        drive = a*(den//(2*UNIT))
        diag = [x-d*(den//UNIT)*i.bit_count() for i,x in enumerate(base)]

        def multiply(u, divisor):
            if not drive:
                return [x*y//divisor for x,y in zip(diag,u)]
            return [(x*y + drive*(u[b]+u[c]+u[e]+u[f]+u[g]+u[h]+u[j]+u[k]))//divisor
                    for x,y,(b,c,e,f,g,h,j,k) in zip(diag,u,masks)]
        for _ in range(duration):
            r, s = re, im
            for order in range(1,degree+1):
                div = 1000*den*order
                r, s = multiply(s,div), multiply(r,-div)
                re = [x+y for x,y in zip(re,r)]
                im = [x+y for x,y in zip(im,s)]
            div = 1000*den*(degree+1)
            tail = multiply(s,div) + multiply(r,-div)
            error += 23*(degree+1) + sum(map(abs,tail))

    # Off-diagonal entries only. The correction exactly cancels the diagonal
    # of the approximate projector in the measured computational populations.
    sq = scale**2
    total = 0
    for i,j in combinations(range(256),2):
        if i.bit_count() == j.bit_count():
            real = re[i]*re[j] + im[i]*im[j] - int((i,j)==(85,170))*(sq//2)
            imag = re[i]*im[j] - im[i]*re[j]
            total += 2*(real*real + imag*imag)
    upper = isqrt(total) + 1 + error*(2*scale+error)
    if 100*upper >= sq:
        raise ArithmeticError("one percentage point budget exceeded")
    coeff = [int(i in (85,170))*(sq//2)-x*x-y*y
             for i,(x,y) in enumerate(zip(re,im))]
    certificate = dict(scale=scale, degree=degree, state_error_numerator=error,
                       bound_numerator=upper, bound_denominator=sq,
                       bound=upper/sq, z_numerators=coeff,
                       z_range=(max(coeff)-min(coeff))/sq)
    return certificate, np.array(coeff,dtype=float)/float(sq)


def model(z, psi, gain=1., interaction=1., idle=IDLE):
    """Independent dense diagonalization and fixed-calibration stress tests."""
    v = geometry(COORDS)[0]*interaction
    row = np.eye(256)[0]
    for a,d in REVERSE:
        h = DRIVE.toarray()*(gain*a/(2*UNIT))+np.diag(v-WEIGHT*(d/UNIT))
        eig, vec = np.linalg.eigh(h)
        row = vec @ (np.exp(-1j*STEP*1e-3*eig)*(vec.T@row))
    row *= np.exp(-1j*idle*1e-3*v)
    amplitudes = row[None,:]*np.exp(-1j*np.outer(PHASES, WEIGHT))
    obs = amplitudes.conj().T@amplitudes/len(PHASES) + np.diag(z)
    diff = obs - np.outer(TARGET, TARGET)*.5
    probs = abs(psi@amplitudes.T)**2
    return dict(spectral_error=float(abs(np.linalg.eigvalsh(diff)).max()),
                frobenius_error=float(np.linalg.norm(diff)),
                probabilities=probs.tolist(),
                estimates=(probs.mean(1)+abs(psi)**2@z).tolist())


def native(root, pulses):
    """Check only the first two selected pulses, recording exact emulator means."""
    from pulser_simulation import QutipBackendV2

    env = notebook(root)
    reg = env["Register"]({i: xy for i,xy in enumerate(5*np.array(COORDS,float))})
    config = QutipBackendV2.default_config.with_changes(with_modulation=False)
    result = []
    for p in pulses:
        probs = []
        for phase in PHASES:
            seq = env["Sequence"](reg, env["device"])
            seq.declare_channel("ising", "rydberg_global")
            seq.add(env["create_interp_pulse"](p[:3],p[3:]),"ising")
            seq.delay(IDLE,"ising")
            for a,d in reversed(REVERSE):
                pulse = env["Pulse"].ConstantPulse(STEP,a/UNIT,d/UNIT,float(phase))
                seq.add(pulse,"ising")
            if seq.get_duration() != 1000 + IDLE + STEP*len(REVERSE):
                raise ValueError("unaccounted scheduler delay")
            final = QutipBackendV2(seq,config=config).run().final_state
            probs.append(float(final.bitstring_probabilities(cutoff=0.).get("00000000",0.)))
        result.append(probs)
    return np.array(result)


def evaluate(root=None):
    """Diagnostic on frozen states, keeping systematic and sampling errors separate."""
    certificate,z = certify()
    pulses,psi = inputs()
    truth = abs(psi[:,TARGET].sum(1))**2/2
    analytic = model(z,psi)
    probs = np.array(analytic["probabilities"])
    if analytic["frobenius_error"] > certificate["bound"] + 1e-10:
        raise ArithmeticError("independent model inconsistent with integer bound")
    p = abs(psi)**2
    estimates = probs.mean(1)+p@z
    np.testing.assert_allclose(estimates,truth,atol=certificate["bound"],rtol=0)
    # Confidence radius for the fixed 8-pair mean difference, fresh ideal shots.
    radius = np.sqrt(np.log(20)*(1/900+np.ptp(z)**2/100)/8)
    report = dict(certificate=certificate, model=analytic, truth=truth.tolist(),
                  estimator_bias=(estimates-truth).tolist(), contrast_radius=float(radius),
                  contrast_total_allowance=float(radius+2*certificate["bound"]),
                  stress={})
    for key,kw in (("plus_clock",dict(idle=IDLE+4)),("low_gain",dict(gain=.99)),
                   ("high_gain",dict(gain=1.01)),("high_interaction",dict(interaction=1.001))):
        test = model(z,psi,**kw)
        report["stress"][key] = dict(spectral_error=test["spectral_error"],
            max_selected_error=float(abs(np.array(test["estimates"])-truth).max()))
    if root is not None:
        measured = native(root,pulses[:2])
        result = measured.mean(1)+p[:2]@z
        report["native"] = dict(probabilities=measured.tolist(), estimates=result.tolist(),
            error=(result-truth[:2]).tolist(),
            max_probability_delta=float(abs(measured-probs[:2]).max()))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path, nargs="?")
    args = parser.parse_args()
    print(json.dumps(evaluate(args.checkout), indent=2, allow_nan=False))
