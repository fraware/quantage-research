"""Conditional vacuum discrimination from published simultaneous SPAM summaries.

All decision calculations use rational arithmetic. No QPU, random shots or
simulation of archived samples. See ROBUST.md for assumptions and units.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
import json
from math import ceil, factorial, prod
from pathlib import Path

# Geller and Sun, arXiv:2001.09980, Table VII. Each tuple contains the
# reported zero probabilities for intended zero and one in thousandths.
# Sites Q14 through Q7. Columns in the publication are transposed here.
ROWS = (
    ((998,97),(940,130),(988,54),(999,61),(970,60),(987,80),(692,329),(997,131)),
    ((989,110),(923,128),(990,49),(946,127),(997,53),(982,87),(736,297),(996,153)),
    ((997,100),(938,144),(989,52),(999,61),(977,59),(986,81),(695,329),(997,130)),
    ((994,103),(939,138),(989,51),(999,62),(977,58),(986,79),(697,328),(997,135)),
    ((994,104),(939,136),(990,52),(975,91),(987,56),(985,84),(717,304),(997,113)),
)
RESIDUALS = (67, 81, 69, 68, 56)  # Table III, maximum entrywise errors
N = 8
ZERO = (0,)*N
WORDS = tuple(product((0, 1), repeat=N))
TAIL = F(14,1000)
P0, Q0 = F(532689,10**6), F(841588,10**6)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def bounds(word):
    """Enclose the historical empirical all-zero cell by five product boxes."""
    require(word in WORDS, 'invalid word')
    low, high = F(0), F(1)
    for row, residual in zip(ROWS, RESIDUALS, strict=True):
        radius = F(residual+1, 1000)
        cells = [site[bit] for site, bit in zip(row, word, strict=True)]
        low = max(low, F(prod(x-1 for x in cells),1000**N)-radius)
        high = min(high, F(prod(x+1 for x in cells),1000**N)+radius)
    require(low <= high, 'inconsistent reported summaries')
    return low, high


def rotation_bound(upper):
    """Exact minimax value over pre-readout wire permutation mixtures."""
    singletons = [upper[w] for w in WORDS if sum(w)==1]
    require(len(singletons)==N, 'incomplete envelope')
    floor = sum(singletons)/N
    rotated = max(sum(upper[w[k:]+w[:k]] for k in range(N))/N for w in WORDS[1:])
    require(rotated == floor, 'cyclic averaging does not attain singleton bound')
    return rotated


def layout_bound(upper):
    """Enumerate the geometry group and best assignment of historical channels."""
    # phase12.continuous.POINTS in units of 5 micrometres.
    sites = ((1,0),(2,0),(2,1),(2,2),(1,2),(0,2),(0,1),(1,1))
    dist = [[(x-u)**2+(y-v)**2 for u,v in sites] for x,y in sites]
    pairs = list(combinations(range(N),2))
    group = [g for g in permutations(range(N))
             if all(dist[i][j]==dist[g[i]][g[j]] for i,j in pairs)]
    require(len(group)==2, 'unexpected symmetry')
    orbits = sorted({tuple(sorted({g[i] for g in group})) for i in range(N)})
    singles = [upper[tuple(int(i==j) for j in range(N))] for i in range(N)]
    # All site assignments reduce to choosing two fixed sites and a matching
    # of the other six channels. Deduplicate before scoring.
    patterns = {tuple(sorted(tuple(sorted(a[i] for i in orbit)) for orbit in orbits))
                for a in permutations(range(N))}
    score, best = min((max(sum(singles[i] for i in block)/len(block)
                           for block in pattern), pattern) for pattern in patterns)
    require(len(patterns)==420, 'unexpected assignment count')
    reflection = list(range(N))
    for block in best:
        if len(block)==2:
            i,j = block
            reflection[i],reflection[j] = j,i
    worst = max((upper[w]+upper[tuple(w[i] for i in reflection)])/2 for w in WORDS[1:])
    require(worst==score, 'geometry bound')
    return dict(group=group, orbits=orbits, assignments=len(patterns),
                best_channel_orbits=best, false_upper=score)


def design(vacuum, leakage, *, calibration_prep, epoch_drift, science_prep,
           reference_prep, pair_drift, routing):
    """One science shot followed by a reference. All error inputs are bounds."""
    params = (calibration_prep, epoch_drift, science_prep, reference_prep,
              pair_drift, routing)
    require(all(type(x) is F and 0 <= x <= 1 for x in params), 'use rational bounds')
    require(0 <= vacuum[0] <= vacuum[1] <= 1 and 0 <= leakage <= 1, 'bad responses')
    r = TAIL + calibration_prep + epoch_drift
    a = max(F(0), vacuum[0]-r)
    b = min(F(1), leakage+r)
    p = min(F(1), P0+science_prep)
    q = max(F(0), Q0-science_prep)
    d = reference_prep + pair_drift
    report = dict(c_min=a, false_max=b, null_mass_max=p, alternative_mass_min=q)
    if a < b or q <= p:
        return dict(report, status='abstain', reason='ordering')
    null = (1-p)*b + p*d + routing
    alternative = (q-p)*a - p*d - routing
    gap = alternative-null
    report.update(null_upper=null, alternative_lower=alternative, gap=gap)
    if gap <= 0:
        return dict(report, status='abstain', reason='overlap')
    pairs = ceil(2*F(322,100)*(1+p*p)/(gap*gap))
    return dict(report, status='conditional plan', pairs=pairs, shots=2*pairs,
                threshold=(null+alternative)/2)


def decide(plan, science, reference):
    """Use a fixed completed paired run. Scores are binary vacuum indicators."""
    if plan['status'] != 'conditional plan':
        return 'abstain'
    n = plan['pairs']
    require(len(science)==len(reference)==n, 'incomplete or optional stopping')
    require(all(type(x) is int and x in (0,1) for row in (science,reference)
                for x in row), 'nonbinary shot')
    score = F(sum(science), n)-F(plan['null_mass_max'])*F(sum(reference), n)
    return 'reject null' if score >= F(plan['threshold']) else 'retain null'


def check_risks():
    """Lower Taylor sums for exp certify the two one-sided risk budgets."""
    for exponent, target in [(2*32000*TAIL**2, 51200), (F(322,100), 25)]:
        require(sum(exponent**i/factorial(i) for i in range(32)) > target,
                'inadequate concentration margin')


def run():
    check_risks()
    bridge = Path(__file__).resolve().parents[1]/'phase16'/'bridge.json'
    nominal = json.loads(bridge.read_text())['rows'][0]
    require(F(nominal['P']) <= P0 < Q0 <= F(nominal['Q']), 'unexpected bridge')
    cells = {w: bounds(w) for w in WORDS}
    upper = {w: interval[1] for w, interval in cells.items()}
    leak = {'identity': max(upper[w] for w in WORDS[1:]),
            'random_cyclic': rotation_bound(upper)}
    layout = layout_bound(upper)
    leak['layout_reflection'] = layout['false_upper']
    cases = []
    for label, inputs in [('ideal_transfer', (0,0,0,0,0,0)),
                          ('stress', (5,10,5,5,5,2)),
                          ('large_drift', (5,50,5,5,20,2)),
                          ('imprecise_routing', (5,10,5,5,5,50))]:
        for method, leakage in leak.items():
            cal, epoch, sci, ref, drift, route = [F(x,1000) for x in inputs]
            params = dict(calibration_prep=cal, epoch_drift=epoch, science_prep=sci,
                          reference_prep=ref, pair_drift=drift,
                          routing=route if method!='identity' else F(0))
            plan = design(cells[ZERO], leakage, **params)
            cases.append(dict(scenario=label, method=method, assumptions=params, plan=plan))
    sample = cases[4]['plan']
    require(sample['status']=='conditional plan', 'lost stress margin')
    n = sample['pairs']
    require(decide(sample,[1]*n,[1]*n)=='reject null', 'high fixture')
    require(decide(sample,[0]*n,[1]*n)=='retain null', 'low fixture')
    require(decide(cases[-2]['plan'],[],[])=='abstain', 'unsafe routing')
    return dict(source='Geller & Sun 2020, C8, Tables III and VII',
                scope='conditional transfer only, no science observations',
                empirical_vacuum=cells[ZERO], empirical_false_upper=leak,
                tail_radius=TAIL, layout=layout, cases=cases)


if __name__ == '__main__':
    print(json.dumps(run(), default=str, indent=2))
