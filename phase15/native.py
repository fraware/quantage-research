"""Rebuild extracted traces in Qiskit. No imports from the discovery system."""
import json
from pathlib import Path
import math
import numpy as np
from qiskit import QuantumCircuit
from qiskit.circuit.library import QFTGate
from qiskit.quantum_info import Statevector

RUN = Path(__file__).resolve().parents[1]/'runs/20261228-phase-xv'


def state(trace, gates):
    circuit=QuantumCircuit(trace['n'])
    for name,q,t,_ in gates:
        if name in ('iqft','qft'):
            gate=QFTGate(len(q))
            circuit.append(gate.inverse() if name=='iqft' else gate,q)
        else:
            name={'u1':'p','cu1':'cp'}.get(name,name)
            if name not in 'id x y z h s t sdg tdg swap cx cz ccx p cp rx ry rz rzz'.split():
                raise ValueError(name)
            getattr(circuit,name)(*([t] if t is not None else []),*q)
    return Statevector.from_instruction(circuit)


def law(trace,gates):
    return state(trace,gates).probabilities(trace['read'])


def check_word_law(p,record):
    width=round(math.log2(len(p)))
    ref=[record.get(format(i,f'0{width}b'),0) for i in range(len(p))]
    np.testing.assert_allclose(p,ref,rtol=0,atol=2e-10)


def test_response(trace,index,record,before=(),after=()):
    def at(t):
        gates=list(trace['gates'])
        name,q,_,line=gates[index]
        gates[index]=[name,q,t,line]
        return law(trace,[*before,*gates,*after])
    w=int(record['word'],2)
    a=record['angle']
    hi,lo=at(a),at(a+math.pi)
    # Pair orthogonal quadratures at an independent offset.
    offset=.371
    p,q,r,s=[at(offset+j*math.pi/2) for j in range(4)]
    amplitude=np.hypot(p-r,q-s)
    np.testing.assert_allclose([max(amplitude),hi[w]-lo[w],(hi[w]+lo[w])/2],
                               [record['swing'],record['swing'],record['center']],rtol=0,atol=2e-10)
    np.testing.assert_allclose(p+r,q+s,rtol=0,atol=2e-10)


def check_support(trace,index,reported):
    from itertools import combinations, product
    from qiskit.quantum_info import Pauli
    if trace['n']>6:
        if reported!='outside search':
            raise AssertionError('unsupported width')
        return
    gates=list(trace['gates'])
    name,q,_,line=gates[index]

    def at(t):
        gates[index]=[name,q,t,line]
        return state(trace,gates)

    # Invariant for all observables iff the density matrix is constant.
    grid=[at(.198+j*np.pi/2) for j in range(4)]
    if reported is None:
        for v in grid[1:]:
            np.testing.assert_allclose(abs(grid[0].inner(v)),1,rtol=0,atol=2e-10)
        return
    size=len(reported['wires'])
    def pauli(wires,word):
        letters=['I']*trace['n']
        for w,op in zip(wires,word,strict=True):
            letters[w]=op.upper()
        return Pauli(''.join(reversed(letters)))
    for k in range(1,size):
        for wires in combinations(range(trace['n']),k):
            for word in product('XYZ',repeat=k):
                obs=pauli(wires,word)
                vals=[v.expectation_value(obs).real for v in grid]
                if max(vals)-min(vals)>1.1e-8:
                    raise AssertionError('smaller support')
    obs=pauli(reported['wires'],reported['pauli'])
    def score(theta):
        return at(theta).expectation_value(obs).real
    theta=reported['angle']
    np.testing.assert_allclose(score(theta)-score(theta+np.pi),reported['swing'],rtol=0,atol=2e-10)


def check_modes(trace,record):
    indices=record['indices']
    m=len(indices)
    grid=[]
    for offset in .711+2*np.pi*np.arange(4*m+3)/(4*m+3):
        gates=[[name,q,t+offset if j in indices else t,line]
               for j,(name,q,t,line) in enumerate(trace['gates'])]
        grid.append(law(trace,gates))
    amplitudes=abs(np.fft.rfft(grid,axis=0)/len(grid)).max(axis=1)
    np.testing.assert_allclose(amplitudes[1:m+1],record['peak_per_mode'],rtol=0,atol=2e-10)
    np.testing.assert_allclose(amplitudes[m+1:],0,rtol=0,atol=2e-10)


def replay(path):
    counts=dict(files=0,experiments=0,occurrences=0,interventions=0,alternatives=0,support=0,shared=0)
    for row in json.loads(path.read_text()):
        counts['files']+=int(bool(row['experiments']))
        for experiment in row['experiments']:
            trace=experiment['trace']
            check_word_law(law(trace,trace['gates']),experiment['law'])
            counts['experiments']+=1
            for alt in experiment.get('alternatives',[]):
                conflict,=[x for x in row['conflicts'] if x['line']==alt['line']]
                gates=[[conflict['comment'],q,None,i] if i==alt['line'] and name in ('cp','cz','cx')
                        else [name,q,t,i] for name,q,t,i in trace['gates']]
                check_word_law(law(trace,gates),alt['law'])
                counts['alternatives']+=1
            for record in experiment.get('shared',[]):
                check_modes(trace,record)
                counts['shared']+=1
            for probe in experiment['probes']:
                if 'minimum_support' in probe:
                    check_support(trace,probe['index'],probe['minimum_support'])
                    counts['support']+=1
                test_response(trace,probe['index'],probe['source'])
                counts['occurrences']+=1
                if 'intervention' in probe:
                    e=probe['intervention']
                    test_response(trace,probe['index'],e['result'],e['before'],e['after'])
                    counts['interventions']+=1
    return counts


def verify_preparations(path):
    from qiskit.quantum_info import Pauli,partial_trace
    total=0
    for row in json.loads(path.read_text()):
        for e in row['experiments']:
            tr=e['trace']
            v=state(tr,tr['gates'])
            n=tr['n']
            check_word_law(v.probabilities(),e['law'])
            for site,p in enumerate(e['purities']):
                other=[i for i in range(n) if i!=site]
                val=partial_trace(v,other).purity() if other else v.purity()
                np.testing.assert_allclose(val,p,rtol=0,atol=2e-10)
            for c in e['claims']:
                if c['kind']!='ket':
                    continue
                target=np.zeros(1<<n,complex)
                i,j=[int(s,2) for s in c['words']]
                target[i]=1
                target[j]={'+':1,'-':-1,'+i':1j,'-i':-1j,'+j':1j,'-j':-1j}[c['phase']]
                expected=Statevector(target/np.sqrt(2))
                np.testing.assert_allclose(abs(v.inner(expected))**2,c['fidelity'],rtol=0,atol=2e-10)
                if c.get('witness'):
                    w=c['witness']
                    letters=['I']*n
                    for site,op in w['ops']:
                        letters[site]=op.upper()
                    obs=Pauli(''.join(reversed(letters)))
                    np.testing.assert_allclose([v.expectation_value(obs),expected.expectation_value(obs)],
                                               [w['actual'],w['ideal']],rtol=0,atol=2e-10)
            total+=1
    return total


def repairs():
    from itertools import permutations, product
    from qiskit.quantum_info import SparsePauliOp
    record=json.loads(Path(__file__).with_name('repair.json').read_text())
    target=np.zeros(8,complex)
    target[0],target[7]=1/np.sqrt(2),1j/np.sqrt(2)
    op=SparsePauliOp.from_list([('XXY',1),('XYX',1),('YXX',1),('YYY',-1)])
    pairs=list(permutations(range(3),2))
    hits={}
    winners=[]
    for h,p,f,g in product(range(3),range(3),pairs,pairs):
        c=QuantumCircuit(3)
        c.h(h)
        c.p(np.pi/2,p)
        c.cx(*f)
        c.cx(*g)
        v=Statevector.from_instruction(c)
        sequence=[h,p,list(f),list(g)]
        edits=sum(x!=y for x,y in zip(sequence,record['original'],strict=True))
        good=abs(np.vdot(target,v.data))**2>1-1e-10
        np.testing.assert_allclose(v.expectation_value(op),4 if good else 0,atol=1e-10,rtol=0)
        if good:
            hits[str(edits)]=hits.get(str(edits),0)+1
            if edits==record['min_changed_calls']:
                winners.append(sequence)
    if winners!=record['minimizers'] or hits!=record['matched']:
        raise AssertionError('repair search')
    return hits


if __name__=='__main__':
    report={name:replay(RUN/f'{name}.json') for name in
            ('dev','predictions','refit','second','comparison','controls')}
    report['repair']=repairs()
    for name in ('preparation','third'):
        report[name]=verify_preparations(RUN/f'{name}.json')
    print(json.dumps(report,indent=2))
