"""Constructive lower envelopes for R(a,b). No failure implies infeasibility."""
import json
from math import isqrt


def advance(previous, depth):
    """Return maximum certified b per positive a, with -1 for no witness."""
    budget = 1 << (depth-1)
    width = (isqrt(16*budget+1)-1)//2
    table = [-1]*(width+1)
    for a in range(1,width+1):
        if a < len(previous) and previous[a] >= 0:
            table[a] = previous[a]+budget//a
        for x in range(max(1,a-len(previous)+1),min(a,len(previous))):
            table[a] = max(table[a], min(previous[x],previous[a-x]-x))
    return table


def report():
    previous = [-1,0]
    rows = []
    for h in range(1,21):
        previous = advance(previous,h)
        # One more column than this integer deficit always suffices.
        deficits = [((1<<h)-a*(a+1)//2)//a - b
                    for a,b in enumerate(previous) if a]
        rows.append(dict(h=h,width=len(deficits),missing=previous.count(-1)-1,
                         max_deficit=max(deficits),first_argmax=1+deficits.index(max(deficits))))
    return rows


if __name__ == "__main__":
    print(json.dumps(report(),indent=2))
