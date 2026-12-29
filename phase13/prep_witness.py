"""Rational check of a conditional one-sided entanglement test. No samples."""
from fractions import Fraction as F
import json
from pathlib import Path
from phase12.memory import certificate


def log_lower(x):
    """Truncate the odd arctanh series with its absolute geometric tail."""
    if x <= 0:
        raise ValueError("log domain")
    z=(x-1)/(x+1)
    return 2*(z+z**3/3+z**5/5-abs(z)**7/(7*(1-z*z)))


def entropy_lower(t,p):
    return t*log_lower(t/p)+(1-t)*log_lower((1-t)/(1-p))


def witness():
    cert=json.loads(Path(__file__).with_name('prep_cert.json').read_text())
    memory=certificate()
    gain_floor=F(cert["arbitrary_gain_lower"],cert["scale"])
    measurement=F(memory["gaps_ns"][208]["ramp_upper"],memory["scale"])
    gamma=kappa=F(1,4000)
    cost=4*gamma+8*kappa
    fidelity=gain_floor-F(1148,1000)*cost
    bias=measurement+F(4852,1000)*cost
    under_null=F(1,2)+bias
    under_alt=fidelity-bias
    width=F(95,94)**7*F(100,94)
    threshold=F(573,1000)
    low=-F(95,94)**7*F(5,94)
    p,t,q=[(x-low)/width for x in (under_null,threshold,under_alt)]
    if not 0<p<t<q<1:
        raise ArithmeticError("invalid test")
    shots=1200
    kl=min(entropy_lower(t,p),entropy_lower(t,q))*shots
    margin=min(threshold-under_null,under_alt-threshold)
    exponent=2*1300*margin**2/width**2
    if margin <= 0 or exponent <= 3 or kl <= 3:
        raise ArithmeticError("insufficient separation")
    return dict(shots=shots,threshold=str(threshold),rates_per_us=str(gamma),
                fidelity_lower=str(fidelity),bias_upper=str(bias),
                null_upper=str(under_null),alternative_lower=str(under_alt),
                width=str(width),hoeffding_1300=str(exponent),
                chernoff_1200_lower_millionths=int(kl*10**6))


if __name__=="__main__":
    print(json.dumps(witness(),indent=2))
