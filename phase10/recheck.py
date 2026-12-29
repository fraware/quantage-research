"""Standalone boundary reader. No search imports, replay on sets of pieces.

Run on the chain of files starting at depth 31. Use after the separate
phase6.check replay for depths 0..30. Theorem dependencies are explicit.
"""
import gzip
import json
from math import isqrt
from pathlib import Path
import sys


def split(rows,sizes,mask,yes):
    # Discard zero populations. An incident loop is a genuine hypothesis.
    pieces = [(i,k,t) for t in (True,False) for i,w in enumerate(sizes)
              if (k := mask[i] if t else w-mask[i])]
    neighborhoods = [set() for _ in pieces]
    for i,(a,_,s) in enumerate(pieces):
        for j,(b,_,t) in enumerate(pieces[:i+1]):
            if rows[a] & (1<<b) and (s and t)==yes:
                neighborhoods[i].add(j)
                neighborhoods[j].add(i)
    groups = {}
    for (_,size,_),hood in zip(pieces,neighborhoods,strict=True):
        if hood:
            groups[frozenset(hood)] = groups.get(frozenset(hood),0)+size
    reps = [neighborhoods.index(hood) for hood in groups]
    return (tuple(sum(2**j for j,x in enumerate(reps) if x in hood)
                  for hood in groups),tuple(groups.values()))


def audit(path,h,caps):
    with gzip.open(path,"rt") as f:
        data = json.load(f)
    plan = {}
    for a,b,d,q in data:
        if any(type(v)!=int for v in [*a,*b,d,*q]):
            raise ValueError("non-integer")
        key = tuple(a),tuple(b),d
        if key in plan:
            raise ValueError("duplicate")
        plan[key] = q
    del data
    seen = {}
    def walk(r,s,d):
        key = (r,s,d)
        if key in seen:
            return seen[key]
        if not s or min(s)<1 or len(r)!=len(s) or not 0<=d<h:
            raise ValueError("shape")
        mass = sum(a*b for i,a in enumerate(s) for j,b in enumerate(s[:i]) if r[i]>>j&1)
        mass += sum(x*(x+1)//2 for i,x in enumerate(s) if r[i]>>i&1)
        if not 1<=mass<=2**d:
            raise ValueError("capacity")
        terminal = mass==1 or r==(2,1) or (r==(1,) and s[0]<=caps[d])
        if r in ((3,1),(2,3)):
            hubs = s[r.index(3)]
            terminal |= hubs<5 or (hubs in (5,6) and mass<=2**d-2)
        if not terminal:
            q = plan.pop(key)
            if len(q)!=len(s) or not all(0<=x<=n for x,n in zip(q,s)):
                raise ValueError("query")
            if sum(walk(*split(r,s,q,v),d-1) for v in (False,True))!=mass:
                raise ValueError("missing hypotheses")
        seen[key] = mass
        return mass
    w,b = caps[h],caps[h-1]
    result = walk((3,1),(w-b,b),h-1)
    if plan or result+b*(b+1)//2!=w*(w+1)//2:
        raise ValueError("incomplete or unused policy")
    return [h,w,result,len(seen)]


if __name__=="__main__":
    caps = [1]
    for h in range(1,36):
        b = caps[-1]
        caps.append((isqrt((2*b+1)**2+4*(1<<h))-1)//2)
    if len(sys.argv)<2:
        raise SystemExit("provide paths starting at depth 31")
    for h,path in enumerate(sys.argv[1:],31):
        print(audit(Path(path),h,caps))
