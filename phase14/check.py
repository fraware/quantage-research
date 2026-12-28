"""Cross-check frozen development predictions and post-seal controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import random

import numpy as np

from phase12.verify import density
from phase14.discover import scan
from phase14.law import law

ROOT = Path(__file__).resolve().parents[1]


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def compare_dense():
    rng = random.Random(1414)
    for n in range(1, 5):
        for trial in range(40):
            gates, rates = [], []
            for _ in range(10):
                name = rng.choice(['h','x','id','z'] + (['cx','cz','swap'] if n > 1 else []))
                gates.append((name, *rng.sample(range(n), 2 if name in ('cx','cz','swap') else 1)))
                rates.append(F(rng.choice([0,0,1,2,7,8]), 8))
            wires = rng.sample(range(n), 1 + trial % n)
            actual = law(n, gates, rates, dict(enumerate(wires)))
            expected = dict.fromkeys(actual, 0j)
            for i, p in enumerate(np.diag(density(n, gates, rates))):
                label = ''.join(format(i, f'0{n}b')[-1-j] for j in reversed(wires))
                expected[label] += p
            require(max(abs(actual[w]-expected[w]) for w in actual) < 2e-12, (n,trial))
    return 160


def run():
    data = json.loads((ROOT/'phase13/examples.json').read_text())
    sensor, fit = data[2], data[7]
    aer = json.loads((ROOT/'runs/20261227-phase-xiii/reconstruction.json').read_text())['A03']
    pairs = scan(sensor)['pairs']
    seen = set()
    for entry in pairs:
        x = int('PSI' in entry['enum'])
        z = int('MINUS' in entry['enum'])
        d = F(1, 2**entry['time_in_log2'])
        seen.add((x,z,d))
        ref, = [v for v in aer if (v['x'],v['z'],v['decay']) == (x,z,d)]
        require(entry['theory'] == (-1)**x*d, 'prediction')
        require(entry['mean'] == (-1)**x*((1+3*d)/4)**(1+x+z), 'gate count')
        require(abs(ref['aer']-entry['mean']) < 1e-12, 'Aer replay')
    require(len(seen) == len(pairs) == 12 and sum(bool(v['difference']) for v in pairs)==8, 'coverage')
    fix = """a = 1 - 0.75 * (1 - self._decay)
        b = a if self.bell_state in (BellState.PSI_PLUS, BellState.PSI_MINUS) else 1
        c = a if self.bell_state in (BellState.PHI_MINUS, BellState.PSI_MINUS) else 1
        return sign * a * b * c"""
    repaired = sensor['source'].replace('return sign * self._decay', fix)
    after = scan(dict(sensor,source=repaired))['pairs']
    require(len(after)==12 and all(v['difference']==0 for v in after), 'repair')
    require([v['mean'] for v in after]==[v['mean'] for v in pairs], 'measurement changed')
    altered = repaired.replace('bitstring[-2]', 'bitstring[-1]')
    bad = scan(dict(sensor,source=altered))['pairs']
    require(len(bad)==12 and sum(bool(v['difference']) for v in bad)==10, 'duplicated readout')
    sweeps = scan(fit)['sweeps']
    require([(r['series'],r['fits']) for r in sweeps]==[('z_A',[91]),('z_B',[92,93])], 'fits')
    require(all(r['trace']['law']=={'0':F(1,2),'1':F(1,2)} and r['point_mean']==0 for r in sweeps), 'marginal')
    variant = fit['source'].replace('qc.id(0)', 'qc.rx(t, 0)')
    require(not scan(dict(fit,source=variant))['sweeps'], 'active variable')
    for gate, count in [('cx(0,1)',1),('h(0)',0)]:
        src = f'qc.p(theta,0)\nqc.{gate}\nqc.measure_all()'
        require(len(scan(dict(id='local',source=src))['questions'])==count, 'phase suffix')
    return dict(dense=compare_dense(), aer=len(seen), discrepancies=8,
                after_formula_repair=0, after_duplicating_bit=10, fit_edges=3)


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
