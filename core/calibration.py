"""Fixed-design vacuum calibration with physically randomized readout orbits.

Only use for a preselected plan. The historical table sets design targets.
Passing the targets needs fresh data. See CALIBRATION.md for assumptions.
"""
from fractions import Fraction as F
from math import ceil, factorial
import json

from phase17.robust import WORDS, ZERO, bounds, require, run as historical


def quotient(method, reflection):
    """Partition detector labels under an actual, uniformly sampled group."""
    require(method in ('identity', 'random_cyclic', 'layout_reflection'), 'unknown routing')
    groups = set()
    for word in WORDS:
        if method == 'identity':
            orbit = {word}
        elif method == 'random_cyclic':
            orbit = {word[i:]+word[:i] for i in range(len(word))}
        else:
            orbit = {word, tuple(word[i] for i in reflection)}
        groups.add(tuple(sorted(orbit)))
    require(sum(map(len,groups)) == len(WORDS) and (ZERO,) in groups, 'bad partition')
    return sorted(groups)


def targets(upper, groups):
    """Group keys are minimum eight-bit words. Rates in thousandths."""
    return {''.join(map(str,g[0])): ceil(1000*sum(upper[w] for w in g)/len(g))
            for g in groups if g[0] != ZERO}


def ceildiv(a, b):
    return (a+b-1)//b


def trials(k, radius):
    return ceildiv(k*2000000, radius**2)


def solve(case, floor, caps):
    """Exact minimization on a 0.001 grid for this prespecified certificate."""
    params = case['assumptions']
    e,h,s,r,d,t = [int(params[k]*1000) for k in (
        'calibration_prep','epoch_drift','science_prep','reference_prep','pair_drift','routing')]
    require(all((v*1000).denominator==1 for v in params.values()), 'grid')
    p,q = 532689+1000*s, 841588-1000*s
    require(0 < p < q < 10**6, 'unseparated hypotheses')
    k = {35:10,143:11,255:12}[len(caps)]
    # g is the gap in billionths of one. Use the same score as Phase XVII.
    def gap(a,b):
        return (q-p)*a - (10**6-p)*b - 2*p*(r+d) - 2*t*10**6
    best = equal = None
    top = max(caps.values())
    for ceiling in range(top+1, 1001-e-h):
        b = ceiling+e+h
        if gap(floor-e-h-1,b)<=0:
            break
        total = sum(trials(k,ceiling-c) for c in caps.values())
        common = len(caps)*trials(k,ceiling-top)
        for radius in range(1, floor-e-h-b+1):
            a = floor-radius-e-h
            g = gap(a,b)
            if g <= 0:
                break
            shots = total+trials(7,radius)
            pairs = ceildiv(644*(10**12+p*p)*10**6,100*g*g)
            proposal = (shots+2*pairs,shots,pairs,radius,ceiling,g)
            flat = common+trials(7,radius)+2*pairs
            equal = flat if equal is None else min(flat,equal)
            if best is None or proposal<best:
                best = proposal
    if best is None:
        return {'status':'abstain'}
    cost,cal,pairs,radius,ceiling,g = best
    a,b = floor-radius-e-h,ceiling+e+h
    require(a>=b and g>0,"invalid bounds")
    null = F((10**6-p)*b+p*(r+d)+t*10**6,10**9)
    alternative = F((q-p)*a-p*(r+d)-t*10**6,10**9)
    require(alternative-null==F(g,10**9), 'gap mismatch')
    require(ceil(2*F(322,100)*(1+F(p,10**6)**2)/(alternative-null)**2)==pairs, 'pairs')
    schedule = {'00000000': (trials(7,radius), 2*floor-radius)}
    schedule.update({name:(trials(k,ceiling-c),ceiling+c) for name,c in caps.items()})
    require(sum(n for n,c in schedule.values())==cal,'calibration count')
    return dict(status='conditional',flat_nonvacuum_total=equal,calibration=cal,pairs=pairs,total=cost,
                vacuum_radius=radius,nonvacuum_ceiling=ceiling,gap=F(g,10**9),
                threshold=(alternative+null)/2,coefficient=F(p,10**6),schedule=schedule)


def decide(plan, counts, science, reference):
    """Values are (reported vacuum count, trials). Reject incomplete records."""
    if plan['status']!='conditional':
        return 'abstain'
    def checked(record,n):
        x,m = record
        require(type(x) is int and type(m) is int and m==n and 0<=x<=n,'bad counts')
        return x
    require(set(counts)==set(plan['schedule']),'missing or extra orbits')
    for key,(n,c) in plan['schedule'].items():
        x = checked(counts[key],n)
        if (2000*x<c*n if key=='00000000' else 2000*x>c*n):
            return 'abstain'
    n = plan['pairs']
    score = checked(science,n)-F(plan['coefficient'])*checked(reference,n)
    return 'reject null' if score>=n*F(plan['threshold']) else 'retain null'


def replay():
    for k,target in ((7,1000),(10,20000),(11,50000),(12,100000)):
        require(sum(F(k**i,factorial(i)) for i in range(32))>target,'calibration budget')
    for n,target in [(35,20000),(143,50000),(255,100000)]:
        require(F(2,1000)+F(2*n,target)<F(1,100),'union budget')
    raw = historical()
    upper = {w:bounds(w)[1] for w in WORDS}
    layout = raw['layout']
    reflection = list(range(8))
    for block in layout['best_channel_orbits']:
        if len(block)==2:
            i,j = block
            reflection[i],reflection[j] = j,i
    floor = int(1000*bounds(ZERO)[0])
    caps = {}
    for method,old in raw['empirical_false_upper'].items():
        groups = quotient(method,reflection)
        caps[method] = targets(upper,groups)
        require(ceil(1000*old)==max(caps[method].values()),'historical mismatch')
    rows = []
    for case in raw['cases']:
        method = case['method']
        result = solve(case,floor,caps[method])
        legacy = case['plan'].get('shots')
        if result['status']=='conditional':
            gate = result.pop('schedule')
            require(legacy is not None, 'inconsistent baseline')
            test = dict(result,schedule=gate)
            require(result['total']<=result['flat_nonvacuum_total'],'dominated allocation')
            for key,(n,c) in gate.items():
                target = floor if key=='00000000' else caps[method][key]
                radius = F(abs(2*target-c),2000)
                required = 7 if key=='00000000' else {36:10,144:11,256:12}[len(gate)]
                require(2*n*radius**2>=required>2*(n-1)*radius**2,'wrong radius')
            counts = {word:(n if word=='00000000' else 0,n) for word,(n,c) in gate.items()}
            n = result['pairs']
            require(decide(test,counts,(n,n),(n,n))=='reject null','upper fixture')
            require(decide(test,counts,(0,n),(n,n))=='retain null','lower fixture')
            key = next(x for x in gate if x!='00000000')
            counts[key] = (gate[key][0],gate[key][0])
            require(decide(test,counts,None,None)=='abstain','rejected gate')
        rows.append(dict(scenario=case['scenario'],method=method,strata=len(caps[method])+1,
                         legacy_total=8192000+legacy if legacy else None,plan=result))
    return dict(scope='hypothetical design only',reflection=reflection,
                floor=floor,targets=caps,cases=rows)


if __name__=='__main__':
    print(json.dumps(replay(),default=str,indent=2))
