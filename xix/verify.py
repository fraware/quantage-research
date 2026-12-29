"""Check saved limiting-risk certificates without an optimizer or floating point."""
from fractions import Fraction as F
import json
from itertools import combinations, product
from pathlib import Path
from xix.robust import adverse, channel, TABLE


def require(cond):
    if not cond:
        raise ArithmeticError('certificate failed')


def validate(case):
    rows,d = channel(case['menu'],F(case['replace']),F(case['flip']))
    events = [t for k in range(1,9) for t in combinations(range(8),k)]
    subsets = {''.join(s) for k in range(1,5) for s in combinations('0123',k)}
    require(set(case['centers'])==subsets)
    thresholds = {}
    for key,parts in case['centers'].items():
        require(set(parts)==set(rows))
        for setting,witness in parts.items():
            r = F(witness['radius'])
            q = list(map(F,witness['row']))
            require(len(q)==8 and sum(q)==1 and min(q)>=0)
            ps = [[F(line[int(i)],d) for line in rows[setting]] for i in key]
            for p in ps:
                require(sum(max(0,x-y) for x,y in zip(p,q,strict=True))<=r)
            dual = {events[int(j)-1]:F(w) for j,w in witness['events'].items()}
            require(sum(dual.values())==1 and min(dual.values())>=0)
            for i in range(8):
                value=sum(w*(max(sum(p[j] for j in event) for p in ps)-int(i in event))
                          for event,w in dual.items())
                require(value>=r)
        thresholds[key]=max(F(p['radius']) for p in parts.values())
    require(set(map(F,case['curve']))==set(thresholds.values()))
    prior=case['prior']
    for eps,v in case['curve'].items():
        edges = [e for e,r in thresholds.items() if r<=F(eps)]
        s=list(map(F,v['success']))
        weights={e:F(w) for e,w in v['cover'].items()}
        require(len(s)==4 and min(s)>=0 and min(weights.values())>=0)
        require(set(weights)<=set(edges))
        require(all(sum(s[int(i)] for i in e)<=1 for e in edges))
        require(all(sum(w for e,w in weights.items() if str(i) in e)>=prior[i] for i in range(4)))
        require(sum(x*y for x,y in zip(s,prior,strict=True))==sum(weights.values()))
        require(F(v['error'])==1-sum(weights.values())/sum(prior))


def check():
    saved=json.loads(Path('xix/limit.json').read_text())
    require(len(saved)==4)
    for case in saved:
        validate(case)
    # Independent exhaustive three-word transportation grid for the worst-case backup.
    laws=[p for p in product(range(5),repeat=3) if sum(p)==4]
    checked=0
    for p,c,b in product(laws,product(range(4),repeat=3),range(5)):
        expected=max(sum(x*y for x,y in zip(q,c)) for q in laws
                     if sum(abs(x-y) for x,y in zip(p,q))<=2*b)
        require(expected==adverse(p,c,b))
        checked+=1
    print('checked',checked,'TV backups and',sum(len(x['centers'])*len(x['menu']) for x in saved),'centers')


if __name__=='__main__':
    check()
