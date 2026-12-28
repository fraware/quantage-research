"""Independent Qiskit replay. Read only trace data, never import cohort software."""
import json
from pathlib import Path
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, partial_trace, Pauli
from phase15.native import state,check_word_law

BASE=Path(__file__).parent
RUN=BASE.parent/'runs/20261228-phase-xvi'


def close(a,b):
    np.testing.assert_allclose(a,b,rtol=0,atol=2e-10)


def verify(tr,spec,record):
    n=tr['n']
    v=state(tr,tr['gates'][:spec['count']])
    check_word_law(v.probabilities(),record['law'])
    for i,p in enumerate(record['purities']):
        other=[q for q in range(n) if q!=i]
        close(partial_trace(v,other).purity() if other else v.purity(),p)
    if 'fidelity' in record:
        target=np.zeros(1<<n,complex)
        if spec['kind']=='w':
            target[[1<<k for k in range(n)]]=1
        else:
            i,j=[int(s,2) for s in spec['words']]
            target[i]=1
            target[j]={'+':1,'-':-1,'+i':1j,'-i':-1j,'+j':1j,'-j':-1j}[spec['phase']]
        close(abs(np.vdot(target,v.data))**2/np.vdot(target,target),record['fidelity'])


def cohort(name,filename):
    selected={r['id'] for r in json.loads((BASE/filename).read_text())}
    counts=dict(assertions=0,repaired=0)
    for row in json.loads((RUN/name).read_text()):
        if row['id'] not in selected:
            continue
        for c in row['circuits']:
            for a in c['assertions']+c.get('layers',[]):
                verify(c['trace'],a['spec'],a['result'])
                counts['assertions']+=1
                if a.get('repair'):
                    r=a['repair']
                    verify(r['trace'],r['checkpoint'],r['result'])
                    counts['repaired']+=1
    return counts


def h05(n,variant):
    c=QuantumCircuit(n)
    c.h(range(n))
    if variant=='sealed':
        c.h(1)
    for i in range(n-1):
        if variant=='all':
            c.cz(i,i+1)
        else:
            c.cx(i,i+1)
        c.h(i+1)
    v=Statevector.from_instruction(c)
    reference=np.zeros(1<<n)
    if variant=='original':
        reference[:2]=1/np.sqrt(2)
    elif variant=='sealed':
        reference[:4]=[.5,.5,.5,-.5]
    else:
        reference[0]=reference[-1]=1/np.sqrt(2)
    close(v.data,reference)
    observable=Pauli('I'*(n-2)+'XZ')
    close(v.expectation_value(observable),int(variant=='sealed'))
    if variant=='all':
        close(v.expectation_value(Pauli('X'*n)),1)
    return 1


def h06(n):
    c=QuantumCircuit(n)
    c.h(range(n))
    v=Statevector.from_instruction(c)
    z=v.probabilities()
    p=z[0]+z[-1]
    x=v.expectation_value(Pauli('X'*n)).real
    close((p+abs(x))/2,.5+2**(-n))
    close(abs(v.data[0]+v.data[-1])**2/2,2**(1-n))


if __name__=='__main__':
    total=sum(h05(n,k) for k in ['original','sealed','all'] for n in range(2,13))
    for n in range(2,13):
        h06(n)
    print(json.dumps(dict(G=cohort('predictions.json','eligible.json'),
                          H=cohort('h.json','h_eligible.json'),H05=total,H06=11),indent=2))
