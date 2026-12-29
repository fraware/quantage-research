"""Cross-check grouped Lean rows and exact Bayes error against ordered likelihoods."""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd
from pathlib import Path
import re
from core.decision import TABLE
from core.fixed import risk


def compressed():
    lines=Path('formal/FixedRisk.lean').read_text().splitlines()
    result={}
    for s,rows in TABLE.items():
        if s=='XXX':
            continue
        name='xxz' if s=='XZX' else s.lower()
        line,=[r for r in lines if r.startswith('  | .'+name+' => f ')]
        def number(term,letter):
            if term=='0':
                return 0
            if term==letter:
                return 1
            if term in [f'({i}*{letter})' for i in range(2,5)]:
                return int(term[1])
            raise ValueError(term)
        group=[tuple(number(t,l) for t,l in zip(term.split()[1:],'pld',strict=True))
               for term in line.split(' => ')[1].split(' + ')]
        def rays(values):
            counts=Counter()
            for v in values:
                g=gcd(*v)
                if g:
                    counts[tuple(x//g for x in v)]+=g
            return counts
        if rays(rows)!=rays((2*p,2*l,2*d,2*d) for p,l,d in group):
            raise ArithmeticError(s)
        result[s]=group
    return result


def compare():
    groups=compressed()
    count=0
    for h in range(9):
        for schedule in combinations_with_replacement(TABLE,h):
            k=schedule.count('XXX')
            K=2**k
            counts={(1,1,1):1}
            for s in schedule[k:]:
                following=Counter()
                for (p,l,d),w in counts.items():
                    for a,b,c in groups[s]:
                        following[p*a,l*b,d*c]+=w
                counts=following
            value=0
            for (p,l,d),w in counts.items():
                for x,y in [(0,0),(0,1),(1,0),(1,1)]:
                    weights=(K*p*x,l,K*d*y,d)
                    value+=w*(K-1)**(2-x-y)*(sum(weights)-max(weights))
            if Fraction(value,4**(h+1))!=risk(schedule):
                raise ArithmeticError(schedule)
            count+=1
    print(count,'compressed fixed designs matched')


if __name__=='__main__':
    compare()
