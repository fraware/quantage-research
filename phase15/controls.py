"""Metamorphic controls after both freezes. No transfer credit."""
import json
from phase15.extend import scan
from phase15.physical import require


def control(n,ops):
    src=f'q=QuantumCircuit({n})\n'+ops+'\nq.measure_all()'
    return scan(dict(id='test',source=src))['experiments'][0]


def run():
    cases=[]
    for n in range(1,7):
        ghz='q.h(0)\n'+''.join(f'q.cx(0,{i})\n' for i in range(1,n))+'q.rz(0.2,0)'
        a=control(n,ghz)
        p=a['probes'][0]
        require(p['source']['swing']==0 and len(p['minimum_support']['wires'])==n,'cat coherence')
        cases.append(a)
    for n in (1,2,3):
        phase='q.h(0)\nfor i in range(2):\n    q.p(0.4,0)\n    q.x(0)\nq.h(0)'
        e=control(n,phase)
        require(e['shared'][0]['peak_per_mode']==[0,0] and
                all(x['source']['swing']==1 for x in e['probes']),'echo cancellation')
        cases.append(e)
    a=control(1,'q.rz(0.1,0)\nq.h(0)')
    require(a['probes'][0]['minimum_support'] is None,'global phase')
    cases.append(a)
    return [dict(id='after-seal-controls',experiments=cases)]


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
