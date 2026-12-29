"""Finite likelihood-tree checks of counting-only adaptive X versus Z probes."""
from math import hypot, sqrt, isclose
import json


def risk(a, b, depth):
    """Unnormalized Bayes error under the specified policy, including all outcomes."""
    if depth==0 or min(a,b)==0:
        return min(a,b)
    radius = hypot(a,b)
    total = 0.
    for sign in (-1,1):
        # Rationalize both rare outcomes to avoid cancellation near the poles.
        u = a*((radius+a) if sign>0 else b*b/(radius+a))/(2*radius)
        v = b*((radius+b) if sign<0 else a*a/(radius+b))/(2*radius)
        if not isclose(u*v/(u+v)**2, a*b/(2*(a+b)**2), abs_tol=1e-14, rel_tol=1e-12):
            raise ArithmeticError('posterior product')
        total += risk(u,v,depth-1)
    return total


def run():
    for k in range(13):
        for i in range(17):
            a,b = i/16,1-i/16
            target = (1-sqrt(1-4*a*b*2**(-k)))/2
            if abs(risk(a,b,k)-target)>1e-14:
                raise ArithmeticError((k,i))
    s = (sqrt(5)-1)/4
    return dict(cases=221, equal_prior_two_shots=dict(
        original=1/8, repeated_one_shot_optimum=(1-1/sqrt(2))/2,
        best_identical=(1-sqrt(.5-s*s)*(1+s))/2, adaptive=risk(.5,.5,2)))


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
