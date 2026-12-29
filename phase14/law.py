"""Small exact real density-matrix oracle for one- and two-site gate noise."""
from fractions import Fraction as F


def law(n, gates, rates, read):
    """Return a labelled law. Each gate is followed by local replacement."""
    if type(n)!=int or not 1<=n<=4 or len(gates)>128 or not read:
        raise ValueError("width, depth or readout")
    d = 1<<n
    rho = [[F(int(i==j==0)) for j in range(d)] for i in range(d)]
    for (op,*q),p in zip(gates,rates,strict=True):
        if (len(q)!=(2 if op in ("cx","cz","swap") else 1) or
            len(q)!=len(set(q)) or any(type(i)!=int or not 0<=i<n for i in q)
            or not 0<=p<=1):
            raise ValueError("gate or rate")
        a = 1<<q[0]
        b = 1<<q[-1]
        def row(i):
            if op=="h":
                return [(i&~a,1),(i|a,-1 if i&a else 1)]
            if op=="x":
                return [(i^a,1)]
            if op=="z":
                return [(i,-1 if i&a else 1)]
            if op=="id":
                return [(i,1)]
            if op=="cx":
                return [(i^b if i&a else i,1)]
            if op=="cz":
                return [(i,-1 if i&a and i&b else 1)]
            if op=="swap":
                return [(i^a^b if bool(i&a)!=bool(i&b) else i,1)]
            raise ValueError("gate")
        u = [row(i) for i in range(d)]
        scale = 2 if op=="h" else 1
        rho = [[sum(s*t*rho[i][j] for i,s in left for j,t in right)/scale
                for right in u] for left in u]
        if p:
            mask = a|b
            offsets = [i for i in range(d) if i&~mask==0]
            def mixed(i,j):
                if (i^j)&mask:
                    return F(0)
                return sum(rho[(i&~mask)|k][(j&~mask)|k] for k in offsets)/len(offsets)
            rho = [[(1-p)*rho[i][j]+p*mixed(i,j) for j in range(d)] for i in range(d)]
    out = {}
    if set(read)!=set(range(len(read))) or len(set(read.values()))!=len(read):
        raise ValueError("incomplete or aliased register")
    for i in range(d):
        word = "".join(str((i>>read[j])&1) for j in reversed(range(len(read))))
        out[word] = out.get(word,F(0))+rho[i][i]
    if min(out.values())<0 or sum(out.values())!=1:
        raise ArithmeticError("invalid probability")
    return out
