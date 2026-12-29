"""Replay the exact fixed-design theorem using integer likelihood products."""
from collections import Counter
from itertools import combinations_with_replacement
from fractions import Fraction
import json
from core.decision import TABLE


def formula(h, k):
    y = Fraction(1, 2**k)
    z = Fraction(1, 2**(h-k))
    return (y + y*z + z*z + (1-y)*min(y*z,z*z))/4


def risk(schedule):
    """Combine equally likely vectors, dropping outcomes that identify the state."""
    counts = {(1,1,1,1): 1}
    for action in schedule:
        updated = Counter()
        for (a,b,c,d), count in counts.items():
            for i,j,k,l in TABLE[action]:
                row = (a*i,b*j,c*k,d*l)
                if row.count(0) < 3:
                    updated[row] += count
        counts = updated
    mass = sum(n*(sum(row)-max(row)) for row,n in counts.items())
    return Fraction(mass,4*8**len(schedule))


def verify():
    checked = 0
    for h in range(101):
        values = [formula(h,k) for k in range(h+1)]
        best = [k for k,v in enumerate(values) if v == min(values)]
        if best != ([1,2] if h == 3 else [2*h//3]):
            raise ArithmeticError((h,best))
        if h <= 8:
            for k,v in enumerate(values):
                if risk(['XXX']*k+['XZZ']*(h-k)) != v:
                    raise ArithmeticError(('attainment',h,k))
            for schedule in combinations_with_replacement(TABLE,h):
                if risk(schedule) < values[schedule.count('XXX')]:
                    raise ArithmeticError(schedule)
                checked += 1
    return dict(multisets=checked, exhaustive_through=8, minimizer_through=100)


if __name__ == '__main__':
    print(json.dumps(verify(),indent=2))
