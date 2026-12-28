"""Reconstruct retained ideal operations with Qiskit. No external code imports."""
import json
from pathlib import Path
import numpy as np
from phase15.native import state
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator, Statevector

BASE = Path(__file__).parent
RUN = BASE.parent/'runs/20261228-phase-xvii'


def verify(row):
    ket = state(row,row['gates'])
    actual = np.zeros(2**row['classical'])
    for x,p in enumerate(ket.probabilities()):
        y = sum(((x>>q)&1)<<c for c,q in row['mapping'])
        actual[y] += p
    expected = np.zeros_like(actual)
    for word,p in row['law'].items():
        expected[int(word,2)] = p
    np.testing.assert_allclose(actual,expected,rtol=0,atol=2e-10)
    for test in row['tests']:
        if test['kind']=='bell':
            s = np.linalg.svd(ket.data.reshape(2,2),compute_uv=False)
            score = 2*np.prod(s)
        else:
            target = np.zeros_like(ket.data)
            if test['kind']=='ghz':
                target[0]=target[-1]=1
            else:
                i,j = [int(x,2) for x in test['words']]
                target[i]=1
                target[j]={'+':1,'-':-1,'+i':1j,'-i':-1j,'+j':1j,'-j':-1j}[test['phase']]
            score = abs(ket.inner(Statevector(target/np.sqrt(2))))**2
        np.testing.assert_allclose(score,test['score'],rtol=0,atol=2e-10)


def run():
    data = json.loads((RUN/'predictions.json').read_text())
    rows = [r for s in json.loads((BASE/'eligible.json').read_text())
            for r in data[int(s['id'][1:])-1]['current']['paths']]
    for row in rows:
        verify(row)
    q = QuantumCircuit(2)
    q.cx(0,1)
    three = Operator(q.repeat(3))
    four = Operator(q.repeat(4))
    if three.equiv(four):
        raise ValueError('lost operator discrepancy')
    for word in ('00','01'):
        v = Statevector.from_label(word)
        if v.evolve(three).equiv(v.evolve(four)) != (word=='00'):
            raise ValueError('incorrect operational witness')
    return dict(records=len(rows),scores=sum(len(r['tests']) for r in rows),fold_input=['00','01'])


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
