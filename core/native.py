"""Numerical cross-check of extracted gates with Qiskit in the separate CI job."""
from collections import Counter
from fractions import Fraction
import json
import numpy as np
from qiskit.quantum_info import partial_trace
from phase15.native import state
from core.qualify import evaluate, inputs
from core.infer import trajectories
from core.states import states, norm


def verify(p):
    vec = state(p,p['gates'])
    actual = list(states(p['n'],p['gates']))[-1]
    np.testing.assert_allclose(vec.data,np.array(actual,dtype=float)/float(norm(actual))**0.5,
                               atol=2e-10,rtol=0)
    return vec


def replay():
    totals = Counter()
    sources = {r['id']:r['source'] for r in inputs()}
    for key,report in evaluate().items():
        for p in report['paths']:
            if 'unsupported' in p:
                continue
            v = verify(p)
            totals['paths'] += 1
            if key=='H05':
                np.testing.assert_allclose(v.data[:2],[2**-.5]*2,atol=2e-10,rtol=0)
                np.testing.assert_allclose(v.data[2:],0,atol=2e-10,rtol=0)
            for spec in p['stages']:
                index = [int(x,2) for x in spec['words']]
                psi = state(p,p['gates'][:spec['prefix']])
                a,b = psi.data[index]
                score = abs(a+(1 if spec['phase']=='+' else -1)*b)**2/2
                np.testing.assert_allclose(score,float(Fraction(spec['fidelity'])),atol=2e-10,rtol=0)
                totals['stage_tests'] += 1
        for item in report.get('local',[]):
            for r in item['records']:
                v = state(r,r['gates'])
                rho = partial_trace(v,[i for i in range(r['n']) if i!=r['wire']])
                np.testing.assert_allclose(rho.data,np.eye(2)/2,atol=2e-10,rtol=0)
                totals['local_kets'] += 1
        if key=='H05':
            edit = report['edit']
            lines = sources[key].splitlines(True)
            lines[edit['line']-1] = edit['after']
            for row in trajectories(''.join(lines)):
                v = verify(row)
                target = np.zeros(2**row['n'])
                target[0]=target[-1]=2**-.5
                np.testing.assert_allclose(v.data,target,atol=2e-10,rtol=0)
                totals['repair_widths'] += 1
    if totals['repair_widths']!=7 or totals['local_kets']!=4 or totals['stage_tests']<4:
        raise ArithmeticError('lost test coverage')
    return totals


if __name__=='__main__':
    print(json.dumps(replay(),indent=2))
