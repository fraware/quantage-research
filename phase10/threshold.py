"""Sharp biseparable ceilings for the truncated GHZ phase scan, exact expectations."""
import json
import numpy as np


def ceiling(n,k):
    """Return ceiling, maximizing cut, and two local phases in radians."""
    if type(n)!=int or n<2 or type(k)!=int or k<3:
        raise ValueError("require integer n>=2, k>=3")
    t = 2*np.pi*np.arange(k)/k
    best = None
    for m in range(1,n//2+1):
        harmonic = np.exp(1j*(1-2*m/n)*t)
        a = np.mean(harmonic*np.exp(-1j*t))
        b = np.mean(harmonic*np.exp(1j*t))
        beta = (np.angle(b)-np.angle(a))/2
        h = np.mean(harmonic*np.cos(t-beta))
        alpha,delta = (beta-np.angle(h))/2,(beta+np.angle(h))/2
        score = .5+(abs(a)+abs(b))/4
        parity = np.cos(m*t/n-alpha)*np.cos((n-m)*t/n-delta)
        direct = .25+abs(np.mean(parity*np.exp(-1j*t)))
        np.testing.assert_allclose(direct,score,rtol=0,atol=2e-14)
        if best is None or score>best["score"]:
            best = dict(n=n,k=k,score=float(score),cut=m,alpha=float(alpha),delta=float(delta))
    return best


def decoder(n,k):
    """Complex linear inverse on the existing partial grid. Reject unstable rank."""
    if k<n+1:
        raise ValueError("too few samples for full spectrum")
    t = 2*np.pi*np.arange(k)/(k*n)
    a = np.exp(1j*np.outer(t,n-2*np.arange(n+1)))
    row = np.linalg.pinv(a)[0]
    np.testing.assert_allclose(row@a,np.eye(n+1)[0],atol=1e-10,rtol=0)
    return row


if __name__=="__main__":
    print(json.dumps(dict(maxima=[ceiling(n,8) for n in range(2,33)],
                          inverse_l1=[float(abs(decoder(n,8)).sum()) for n in range(2,8)]),indent=2))
