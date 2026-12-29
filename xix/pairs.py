"""Exploratory domain refinement for Bell claims on spent measured paths."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import re
from core.states import states, norm, kind


def best_bell(v,i,j):
    """Trace out spectator bits, then maximize over the four canonical projectors."""
    a,b = 1<<i,1<<j
    if i==j or min(i,j)<0 or max(a,b)>=len(v):
        raise ValueError('invalid pair')
    scores={}
    for name,x,y in [('Phi',0,a+b),('Psi',a,b)]:
        for sign in (-1,1):
            value=sum((v[t+x]+sign*v[t+y])**2 for t in range(len(v)) if not t&(a+b))
            scores[name+('+' if sign==1 else '-')]=Fraction(value,2*norm(v))
    return max(scores.values())


def screen(paths):
    """Require a Bell reference in the function identifier or a local test.

    Absence of an exact canonical pair does not refute noncanonical entanglement.
    """
    groups=defaultdict(list)
    for record in paths:
        for p in record['paths']:
            if 'unsupported' in p or p.get('limit') or p.get('n',0)<2:
                continue
            scope=p['scope']
            text=' '.join([scope]+[v.get('text','') for v in p['tests']])
            if not re.search(r'(?<![a-z])bell(?![a-z])',text.lower()):
                continue
            n=p['n']
            v=list(states(n,p['gates']))[-1]
            pairs=[best_bell(v,i,j) for i,j in combinations(range(n),2)]
            groups[(record['id'],scope)].append(dict(width=n,stage=p['stage'],
                pairs=len(pairs),best=str(max(pairs)),state=kind(v)))
    return [dict(case=k[0],scope=k[1],paths=g,
                 mixed_domain=any(p['best']=='1' for p in g) and any(p['best']!='1' for p in g))
            for k,g in sorted(groups.items())]


if __name__=='__main__':
    source=Path('runs/20261229-phase-xviii/records.jsonl')
    report=screen(map(json.loads,source.read_text().splitlines()))
    print(json.dumps(report,indent=2))
