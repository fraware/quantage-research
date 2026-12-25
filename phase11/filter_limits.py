"""Model sensitivity and an early-time obstruction for bounded effects."""
from fractions import Fraction as F
import json

from phase11.filter_certificate import length
from phase11.filter_design import REVERSE
from phase11.filter_kernel import N, Q, cubic


def report():
    """All inequalities use rational arithmetic. Rates in inverse us."""
    control = cubic(REVERSE)
    prefix_ns = 330
    duration = F(N,1000)
    prefix = F(prefix_ns,1000)
    area = length(control[-prefix_ns:]) + F(8,Q)*prefix
    error = 4*F(101,100)*area
    # e^(-z) <= 1-z+z^2/2 at the threshold. Decay increases above it.
    threshold = F(128,1000)
    z = prefix*threshold
    lower = (z-z*z/2)/2 - error
    if lower <= F(2,100):
        raise ArithmeticError("decoherence obstruction inconclusive")
    detuning = 4*duration
    gain = 4*(length(control) + F(8,Q)*duration)
    # Independent site errors in the two flip probabilities, in absolute units.
    calibration = {}
    for rate in (F(1,10000),F(1,100000)):
        calibration[str(rate)] = float((1+rate/F(94,100))**8-1)
    return dict(prefix_ns=prefix_ns, drive_area_upper=float(area),
                prefix_trace_distance_cost_upper=float(error),
                threshold_8gamma_plus_4kappa_per_us=float(threshold),
                bias_lower=float(lower),bias_lower_numerator=lower.numerator,
                bias_lower_denominator=lower.denominator,
                extra_bias_coefficients=dict(gain_residual=float(gain),
                    detuning_rad_per_us=float(detuning),gamma_per_us=float(4*duration),
                    kappa_per_us=float(8*duration)),calibration_bias=calibration)


if __name__ == "__main__":
    print(json.dumps(report(),indent=2))
