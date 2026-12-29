"""Independent integer Bellman replay using closed form three-site probabilities."""
from itertools import product
from functools import lru_cache
import json
import re
from collections import Counter
from pathlib import Path


def likelihoods(setting):
    """Integer masses in eighths. Output columns are original, local, GHZ, mixture."""
    a,b,c = setting
    for i,j,k in product(range(2),repeat=3):
        # Original +00 and graph on first two sites tensored with zero.
        first = (8 if i==0 else 0) if a=='X' else 4
        if b=='Z' and j==1:
            first = 0
        if b=='X':
            first //= 2
        second = 2 if a==b else 4*int(i==j)
        if c=='X':
            first //= 2
            second //= 2
        elif k:
            first = second = 0
        z = {bit for bit,basis in zip((i,j,k),setting) if basis=='Z'}
        mixed = 0 if len(z)>1 else (1 if not z else 4>>setting.count('X'))
        coherent = mixed if z else 2*int((i+j+k)%2==0)
        yield first,second,coherent,mixed


SETTINGS = [''.join(s) for s in product('XZ',repeat=3)]
TABLE = {s:list(likelihoods(s)) for s in SETTINGS}


def advance(prior, s):
    for line in TABLE[s]:
        post = tuple(a*b for a,b in zip(prior,line,strict=True))
        if sum(post):
            yield post


@lru_cache(None)
def error(prior,remaining):
    if remaining==0:
        return sum(prior)-max(prior)
    return min(sum(error(p,remaining-1) for p in advance(prior,s)) for s in SETTINGS)


@lru_cache(None)
def sequence(prior,schedule):
    if not schedule:
        return sum(prior)-max(prior)
    return sum(sequence(p,schedule[1:]) for p in advance(prior,schedule[0]))


def compare_tables():
    """Compare exact eighths with the Lean action rows modulo outcome grouping."""
    source = (Path(__file__).resolve().parents[1]/'formal/Decision.lean').read_text()
    def grouped(rows):
        masses = Counter()
        for row in rows:
            if any(row):
                # Remove irrelevant variation in the conditional draw given a likelihood ray.
                from math import gcd
                divisor = gcd(*row)
                masses[tuple(v//divisor for v in row)] += divisor
        return masses
    result = {}
    for key,table in TABLE.items():
        name = 'xxz' if key=='XZX' else key.lower()
        line, = [line for line in source.splitlines() if line.startswith('def '+name+' :')]
        scale = 1 if name=='zxz' else 2
        encoded = [tuple(int(v)*scale for v in x.split(',')) for x in re.findall(r'⟨([0-9,]+)⟩',line)]
        if grouped(encoded)!=grouped(table):
            raise ArithmeticError(key)
        result[key] = [sum(min(t[i],t[j]) for t in table) for i,j in [(0,1),(2,3),(1,3)]]
        a,b,c = result[key]
        if a<4 or b!=(4 if key=='XXX' else 8) or c<(8 if key=='XXX' else 2):
            raise ArithmeticError('overlap lemma')
    return result


def replay():
    for table in TABLE.values():
        if list(map(sum,zip(*table)))!=[8]*4:
            raise ArithmeticError('normalization')
    start = (1,1,1,1)
    rows = []
    for h in range(1,5):
        repeated = [sequence(start,s) for s in product(SETTINGS,repeat=h)]
        optimum = error(start,h)
        # Uniform prior. XZZ until resolved or cat pair, then XXX parity.
        policy = 4*8**h//2**h - 8**h//4**h
        if policy!=optimum:
            raise ArithmeticError('policy suboptimal')
        rows.append(dict(horizon=h,denominator=4*8**h,fixed=min(repeated),adaptive=optimum,
                         schedules=len(repeated)))
    return dict(horizons=rows,overlaps=compare_tables())


if __name__=='__main__':
    print(json.dumps(replay(),indent=2))
