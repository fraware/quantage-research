"""Retrospective gate-wire repair of the E09 preparation. Exact discrete semantics."""
from collections import Counter
import math
import itertools
import json
from pathlib import Path
from phase15.contracts import scan
from phase15.physical import require

ROOT=Path(__file__).resolve().parents[1]


def exact(wires):
    """Two equal branches. Represent the relative coefficient as a power of i."""
    h,p,first,second=wires
    word=1<<h
    power=int(p==h)
    for control,target in (first,second):
        if word&(1<<control):
            word^=1<<target
    return (word,power)


def search():
    rows=json.loads((ROOT/'phase15/second.json').read_text())
    e09,e10=[scan(row)['experiments'][0] for row in rows[8:]]
    gates=e09['trace']['gates']
    require([g[0] for g in gates]==['h','p','cx','cx'] and
            gates[1][2]==math.pi/2,'gate model changed')
    old=(gates[0][1][0],gates[1][1][0],tuple(gates[2][1]),tuple(gates[3][1]))
    require(exact(old)==(2,1),'original mismatch')
    require(e10['law']=={'000':.5,'111':.5},'control')
    sites=range(3)
    pairs=list(itertools.permutations(sites,2))
    hits=Counter()
    valid=[]
    total=0
    for new in itertools.product(sites,sites,pairs,pairs):
        total+=1
        if exact(new)==(7,1):
            cost=sum(x!=y for x,y in zip(old,new))
            hits[cost]+=1
            valid.append((cost,new))
    low=min(hits)
    require(low==2 and total==324,'search boundary')
    return dict(candidates=total,matched=dict(sorted(hits.items())),min_changed_calls=low,
                original=old,minimizers=[new for cost,new in valid if cost==low])


if __name__=='__main__':
    print(json.dumps(search(),indent=2))
