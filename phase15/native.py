"""Rebuild extracted traces in Qiskit. No imports from the discovery system."""
import json
from pathlib import Path
import math
import numpy as np
from qiskit import QuantumCircuit
from qiskit.circuit.library import QFTGate
from qiskit.quantum_info import Statevector

RUN = Path(__file__).resolve().parents[1]/'runs/20261228-phase-xv'


def law(trace, gates):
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
    return Statevector.from_instruction(circuit).probabilities(trace['read'])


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


def replay(path):
    counts=dict(files=0,experiments=0,occurrences=0,interventions=0,alternatives=0)
    for row in json.loads(path.read_text()):
        counts['files']+=int(bool(row['experiments']))
        for experiment in row['experiments']:
            trace=experiment['trace']
            check_word_law(law(trace,trace['gates']),experiment['law'])
            counts['experiments']+=1
            for alt in experiment['alternatives']:
                conflict,=[x for x in row['conflicts'] if x['line']==alt['line']]
                gates=[[conflict['comment'],q,None,i] if i==alt['line'] and name in ('cp','cz','cx')
                        else [name,q,t,i] for name,q,t,i in trace['gates']]
                check_word_law(law(trace,gates),alt['law'])
                counts['alternatives']+=1
            for probe in experiment['probes']:
                test_response(trace,probe['index'],probe['source'])
                counts['occurrences']+=1
                if 'intervention' in probe:
                    e=probe['intervention']
                    test_response(trace,probe['index'],e['result'],e['before'],e['after'])
                    counts['interventions']+=1
    return counts


if __name__=='__main__':
    print(json.dumps({name:replay(RUN/f'{name}.json') for name in ('dev','predictions')},indent=2))
