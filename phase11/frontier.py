"""Re-use previously checked moves, then search the next counting boundary."""
import gzip
import json
from functools import lru_cache
from pathlib import Path
import sys
from phase5.twins import _branches, _count
from phase6.search import moves
from phase10.boundary import widths, replay, check


def extend(depth,skip=0):
    plan = {}
    if depth not in (34,35) or skip<0:
        raise ValueError("supported search depths are 34 and 35")
    for h in range(31,depth):
        base = "runs/20261225-phase-x" if h<=33 else "runs/20261225-phase-xi"
        with gzip.open(f"{base}/b{h}.gz","rt") as source:
            for r,s,d,q in json.load(source):
                plan[tuple(r),tuple(s),d] = tuple(q)
    limits = widths(depth)

    @lru_cache(None)
    def visit(r,s,d):
        n = _count(r,s)
        if not 0 < n <= 1 << d:
            return False
        if n == 1 or r == (2,1) or (r,s,d) in plan:
            return True
        if r == (1,):
            return s[0] <= limits[d]
        if r in ((3,1),(2,3)):
            a = s[r.index(3)]
            if a <= 6:
                return a < 5 or n+1 != 1 << d
        for i,q in enumerate(moves(r,s,n,1<<(d-1))):
            if d == depth-1 and i < skip:
                continue
            left,right = _branches(r,s,q)
            if visit(*left,d-1) and visit(*right,d-1):
                plan[r,s,d] = q
                return True
        return False

    if not visit((3,1),(limits[-1]-limits[-2],limits[-2]),depth-1):
        raise RuntimeError("unresolved")
    return replay(depth,plan,trim=True)[0]


if __name__ == "__main__":
    path = Path(sys.argv[1])
    depth = int(sys.argv[3])
    path.write_bytes(gzip.compress(extend(depth,int(sys.argv[2])),compresslevel=5,mtime=0))
    print(json.dumps(check(depth,path),indent=2))
