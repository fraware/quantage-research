"""Generate and independently replay residual policies. A prior prefix is mandatory."""
import argparse
from functools import lru_cache
import gzip
import hashlib
import json
from pathlib import Path
from phase5.twins import _branches, _count, next_capacity
from phase6.search import moves
from phase6.check import child, count


def widths(h):
    out = [1]
    for d in range(1,h+1):
        out.append(next_capacity(out[-1],d))
    return out


def generate(h):
    """The search uses previous-depth certificates as terminal rules."""
    caps = widths(h)
    plan = {}
    @lru_cache(None)
    def visit(r,s,d):
        n = _count(r,s)
        if n>1<<d:
            return False
        if n==1 or r==(2,1):
            return True
        if r in ((3,1),(2,3)):
            a = s[r.index(3)]
            if a<=6:
                return a<5 or n+1!=1<<d
        if r==(1,) and s[0]<=caps[d]:
            return True
        for q in moves(r,s,n,1<<(d-1)):
            l,k = _branches(r,s,q)
            if visit(*l,d-1) and visit(*k,d-1):
                plan[r,s,d] = q
                return True
        return False

    root = ((3,1),(caps[-1]-caps[-2],caps[-2]),h-1)
    if not visit(*root):
        raise RuntimeError("no witness in this search")
    return plan


def replay(h,plan,trim=False):
    """Use a separate graph transition and require a nonempty exact partition."""
    if h not in (31,32,33,34,35):
        raise ValueError("unsupported dependency chain")
    caps = widths(h)
    used = {}
    terminals = {}
    @lru_cache(None)
    def walk(r,s,d):
        n = count(r,s)
        if d<0 or not 1<=n<=1<<d or len(r)!=len(s) or min(s)<1:
            raise ValueError("invalid graph or budget")
        reason = None
        if n==1:
            reason = "leaf"
        elif r==(2,1):
            reason = "rectangle"
        elif r in ((3,1),(2,3)):
            a = s[0] if r[0]==3 else s[1]
            if a<=6 and (a<=4 or n!=2**d-1):
                reason = "R"+str(a)
        elif r==(1,) and s[0]<=caps[d]:
            reason = "prefix"
        if reason:
            terminals[reason] = terminals.get(reason,0)+1
            return n
        key = r,s,d
        q = plan[key]
        if len(q)!=len(s) or any(type(x) is not int or not 0<=x<=b for x,b in zip(q,s)):
            raise ValueError("invalid mask")
        used[key] = q
        if sum(walk(*child(r,s,q,v),d-1) for v in (True,False))!=n:
            raise ValueError("inconsistent partition")
        return n
    w,b = caps[-1],caps[-2]
    mass = walk((3,1),(w-b,b),h-1)
    if mass+b*(b+1)//2!=w*(w+1)//2 or mass+w+1<=1<<(h-1):
        raise ValueError("wrong boundary")
    if not trim and len(used)!=len(plan):
        raise ValueError("unused decisions")
    rows = [[r,s,d,q] for (r,s,d),q in used.items()]
    raw = json.dumps(rows,separators=(',',':')).encode()
    return raw,dict(depth=h,width=w,previous=b,negative_mass=mass,decisions=len(rows),
                    terminals=terminals,states=walk.cache_info().currsize,
                    sha256=hashlib.sha256(raw).hexdigest())


def check(h,path):
    with gzip.open(path,'rt') as f:
        rows = json.load(f)
    plan = {}
    for r,s,d,q in rows:
        if any(type(x) is not int for x in [*r,*s,d,*q]):
            raise ValueError("not integer")
        key = tuple(r),tuple(s),d
        if key in plan:
            raise ValueError("duplicate key")
        plan[key] = tuple(q)
    return replay(h,plan)[1]


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("depth",type=int,choices=[31,32,33,34,35])
    parser.add_argument("path",type=Path)
    parser.add_argument("--generate",action="store_true")
    args = parser.parse_args()
    if args.generate:
        data,summary = replay(args.depth,generate(args.depth),trim=True)
        args.path.write_bytes(gzip.compress(data,compresslevel=5,mtime=0))
    print(json.dumps(check(args.depth,args.path),indent=2))
