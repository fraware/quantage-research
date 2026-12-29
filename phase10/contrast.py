"""Post-hoc deterministic contrast bound for the archived amplitudes.

The physical readout gain must be common to both arms and all selections.
All input rows are interpreted as normalized versions of the stored data.
"""
from fractions import Fraction as F
import json
from math import ceil, log
import numpy as np
from phase10.campaign import RUN
from phase10.robust import sqrt_upper


def report():
    with np.load(RUN / "amplitudes.npz", allow_pickle=False) as archive:
        states = archive["state"][2, :, :, 0, :2].reshape(48, 2, 256)
    if not np.isfinite(states).all() or abs(states).max() > 2:
        raise ValueError("invalid input amplitudes")
    scale = 2**26
    # Scaling by a power of two is exact here. Integer dot products fit
    # in int64 since 96*2*(2*scale)^2 < 2^63.
    a = (states.real * scale).astype(np.int64)
    b = (states.imag * scale).astype(np.int64)
    for x,y in zip(a.reshape(-1,256), b.reshape(-1,256), strict=True):
        norm2 = sum(int(t)**2 for t in [*x,*y])
        if abs(norm2-scale**2)*10**6 > scale**2:
            raise ValueError("unexpected norm")
    def gram(x,y):
        return x[:,1].T @ y[:,1] - x[:,0].T @ y[:,0]
    real = gram(a,a)+gram(b,b)
    imag = gram(b,a)-gram(a,b)
    weights = np.array([i.bit_count() for i in range(256)])
    mask = weights[:,None] == weights[None,:]
    den = 48*scale**2
    square = sum(int(t)**2 for t in [*real[mask],*imag[mask]])
    value = F(sum(int(real[i,j]) for i in (85,170) for j in (85,170)),2*den)
    rounding = F(12,10**6)
    size = sqrt_upper(F(square,den**2)) + rounding
    # For exact effect interpolation use the Gram/Frobenius bound.
    # For residuals use the sum of the two trace norms (at most two).
    if size >= F(63,1000):
        raise ArithmeticError("contrast norm exceeded")
    intervals = json.loads((RUN / "robust.json").read_text())["per_interval_effect_propagation_remainder"]
    if len(intervals) != 8 or any(e >= .0114249 or p + r >= .00015699 for e,p,r in intervals):
        raise ArithmeticError("check interpolation bounds against robust certificate")
    bias = F(63,1000)*F(11425,10**6) + 2*F(157,10**6)
    if value + rounding + bias >= 0:
        raise ArithmeticError("sign unresolved")
    # Independent calibrated asymmetric readout. Bound a one-sided tail.
    span = F(95,94)**7 * F(100,94)
    gap = -(value + rounding + bias)
    per_setting = ceil(float(span)**2 * log(20)/(48*9*float(gap)**2))
    return dict(contrast=float(value),rounding=float(rounding),norm_upper=float(size),
                bias=float(bias),upper=float(-gap),range=float(span),
                planning_shots_per_setting=per_setting,total=2*48*9*per_setting)


if __name__ == "__main__":
    print(json.dumps(report(),indent=2))
