"""Finite-menu Bayesian design, including a coherence control with identical Z law."""
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
import json
from core.states import states, norm


def table(v, axes):
    gates = [('h',[i],None,0) for i,a in enumerate(axes) if a=='X']
    out = v
    for _,(i,),_,_ in gates:
        bit = 1<<i
        out = [(-x if j&bit else x)+out[j^bit] for j,x in enumerate(out)]
    total = norm(out)
    return [F(x*x,total) for x in out]


def candidates(row,edited,position):
    """Add one H on the first target and a Z-dephased copy of the proposed state."""
    n = row['n']
    gates = row['gates']
    j = next(i for i,g in enumerate(gates) if g[3]==position and g[0]=='cx')
    partial = gates[:j]+[['h',[gates[j][1][1]],None,0]]+gates[j:]
    return [list(states(n,g))[-1] for g in (gates,partial,edited['gates'])]


def menu(row,edited,position):
    """Quotient settings by their complete likelihood-vector multisets."""
    n = row['n']
    vectors = candidates(row,edited,position)
    diagonal = table(vectors[-1],'Z'*n)
    settings = {}
    for axes in product('ZX',repeat=n):
        distributions = [table(v,axes) for v in vectors]
        # Replace computational coherences by zero, then rotate independently.
        mask = sum(1<<j for j,a in enumerate(axes) if a=='X')
        groups = Counter()
        for i,mass in enumerate(diagonal):
            groups[i&~mask]+=mass
        dephased = [groups[i&~mask]/(1<<mask.bit_count()) for i in range(1<<n)]
        rows = Counter(t for t in zip(*distributions,dephased,strict=True) if any(t))
        if any(sum(k[i]*mult for k,mult in rows.items())!=1 for i in range(4)):
            raise ValueError('incomplete distribution')
        settings.setdefault(tuple(sorted(rows.items())),''.join(axes))
    return {name:t for t,name in settings.items()}


def optimize(settings,n,horizon):
    """Exact MAP error, fresh preparations, no uncertainty outside the four hypotheses."""
    start = (F(1,4),)*4
    def expectation(prior,name,continuation):
        score = 0
        for obs,count in settings[name]:
            post = tuple(a*b for a,b in zip(obs,prior,strict=True))
            if any(post):
                score+=count*continuation(post)
        return score

    @lru_cache(None)
    def adaptive(prior,depth):
        if not depth:
            return max(prior),''
        return max((expectation(prior,k,lambda p:adaptive(p,depth-1)[0]),k)
                   for k in settings)

    @lru_cache(None)
    def fixed(prior,sequence):
        if not sequence:
            return max(prior)
        return expectation(prior,sequence[0],lambda p:fixed(p,sequence[1:]))

    rows = []
    for h in range(1,horizon+1):
        a,b = adaptive(start,h)
        c,d = max((fixed(start,s),s) for s in combinations_with_replacement(settings,h))
        z = fixed(start,('Z'*n,)*h)
        if not 1>=a>=c>=z:
            raise ArithmeticError('menu inclusion')
        rows.append(dict(shots=h,z_error=1-z,fixed_error=1-c,fixed=d,adaptive_error=1-a,first=b))
    return dict(width=n,settings=len(settings),results=rows)


def run():
    from core.qualify import inputs
    from core.investigate import investigate
    from core.infer import trajectories
    src = next(r['source'] for r in inputs() if r['id']=='H05')
    report = investigate(src)
    edit = report['edit']
    lines = src.splitlines(True)
    lines[edit['line']-1] = edit['after']
    new = trajectories(''.join(lines))
    return [optimize(menu(a,b,edit['line']),a['n'],4)
            for a,b in zip(report['paths'],new,strict=True)]


if __name__=='__main__':
    print(json.dumps(run(),default=str,indent=2))
