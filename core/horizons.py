"""Generate and independently validate an all-horizon Bayes-risk certificate."""
from collections import Counter
from functools import lru_cache
import json
from core.decision import TABLE

# Each entry gives the anchor masses in P,L,C,D order and coefficients (a,b)
# for the lower bound 2^-h (a + b 2^-h) on the unnormalized error.
ANCHORS = {
    'O': ((1,1,1,1), 4,-1),
    'K': ((0,1,2,1), 3,-1),
    'B': ((2,1,2,1), 4, 0),
    'T': ((2,1,2,2), 5, 0),
    'R': ((1,1,0,0), 1, 0),
    'S': ((0,0,1,1), 1, 0),
    'D': ((0,1,0,1), 0, 1),
}


@lru_cache(None)
def pack(mass):
    """Choose one simultaneous decomposition. Optimal packing is unnecessary."""
    best = (0,0,'')
    for key, (p,a,b) in ANCHORS.items():
        remaining = tuple(x-y for x,y in zip(mass,p,strict=True))
        if min(remaining) < 0:
            continue
        u,v,w = pack(remaining)
        best = max(best,(a+u,a+b+v,key+w))
    return best


def generate():
    return {key: {s: [pack(tuple(x*y for x,y in zip(p,row,strict=True)))[2]
                      for row in rows] for s,rows in TABLE.items()}
            for key,(p,a,b) in ANCHORS.items()}


def verify(certificate):
    """Check all inequalities directly, independent of the packing algorithm."""
    if set(certificate) != set(ANCHORS) or len(TABLE) != 8:
        raise ValueError('incomplete anchor or setting list')
    checks = 0
    for key,(p,a,b) in ANCHORS.items():
        if sum(p)-max(p) < a+b or set(certificate[key]) != set(TABLE):
            raise ValueError(('base or setting mismatch',key))
        for s,rows in TABLE.items():
            words = certificate[key][s]
            if len(words) != 8 or len(rows) != 8:
                raise ValueError(('outcome count',key,s))
            for row,word in zip(rows,words,strict=True):
                for i in range(4):
                    if sum(ANCHORS[j][0][i] for j in word) > p[i]*row[i]:
                        raise ArithmeticError(('overpacking',key,s,i))
            counts = Counter(''.join(words))
            for t in (0,1):
                lower = sum(n*(ANCHORS[j][1]+t*ANCHORS[j][2]) for j,n in counts.items())
                if lower < 4*a+2*b*t:
                    raise ArithmeticError(('induction',key,s,t))
            checks += 1
    return checks


if __name__ == '__main__':
    data = generate()
    print(json.dumps(dict(checks=verify(data),certificate=data),indent=2))
