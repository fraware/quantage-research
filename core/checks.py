"""Development checks, including negative controls and changed call sites."""
from fractions import Fraction as F
import json
from pathlib import Path
from core.qualify import inputs, evaluate, packet
from core.investigate import investigate
from core.states import states, kind, event
from core.decision import replay
from core.cost import run as costs


def check(ok,reason):
    if not ok:
        raise AssertionError(reason)


def run():
    data = evaluate()
    sources = {r['id']:r['source'] for r in inputs()}
    record = data['H05']
    check(record['decision']=='contradiction' and record['edit'],'lost H05')
    for n,p in enumerate(record['paths'],2):
        check(p['n']==n and p['state']=='product','product')
        check(event(list(states(n,p['gates']))[-1],p['probe'])==1,'product event')
        check(p['probe']==[['X',1]]+[['Z',1]]*(n-1),'unexpected probe')
    check([x['width'] for x in record['edit']['comparisons']]==list(range(2,9)),'widths')
    for r in record['edit']['comparisons']:
        check(r['probe_probability_after']=='1/4','wrong post-repair discriminator')
    check(data['H04']['decision']=='abstain','truncation')
    check(data['G07']['decision']=='abstain','domain ambiguity')
    check(data['G27']['ambiguity'][0]['normalization']['squared_norm']=='1/2','norm')
    check([x['score'] for x in data['H06']['witnesses']]==[.625,.5625,.5312],'threshold')
    check(data['H16']['decision']=='ambiguous','phase ambiguity')
    local = data['G29']['local'][0]['records']
    check(len(local)==4 and all(x['fidelity']==x['purity']==.5 for x in local),'aliases')
    check(data['I02']['repetitions'][0]['first_mismatch']==[3,4],'copy count')
    for key in ('I04','I13','I10','J02','J03','J07'):
        check(data[key]['decision']=='compatible' and data[key]['edit'] is None,key)
    for row in data['I10']['paths']:
        check([(s['fidelity'],s['final']) for s in row['stages']]==[('1','1/4'),('1','1')],'timing')
    src = sources['H05']
    good = src.replace('qc.cx(i, i + 1)','qc.cz(i, i + 1)')
    check(investigate(good)['decision']=='compatible','repair regression')
    renamed = src.replace('create_entangled_state_circuit','device_output').replace('qc','register')
    check(investigate(renamed)['edit'] is not None,'identifier dependence')
    bad = src.replace('qc.cx(i, i + 1)','unmodeled(qc)')
    check(investigate(bad)['decision']=='abstain','unresolved helper')
    partial = src.replace('    # Create entanglement','    qc.h(1)\n    # Create entanglement')
    local_only = investigate(partial)
    check(local_only['decision']=='compatible' and local_only['paths'][-1]['state']=='biseparable',
          'weak and strong predicates confused')
    def send(text,context='development',environment='ideal'):
        return packet(json.dumps(dict(source=text,context=context,domain='ideal',environment=environment)).encode())
    check(send(src,'Expected outcomes are fixed')['edit'] is None,'unverified dependency')
    check(send(src,environment='noisy')['decision']=='abstain','domain mismatch')
    blank = '''def make():
    c = QuantumCircuit(2)
    c.h(0)
    c.measure_all()
    return c
'''
    check(send(blank,'other: produces entangled states')['decision']=='abstain','wrong receiver')
    check(send(blank,'make: produces entangled states')['decision']=='contradiction','missing external claim')
    for text in ['May create entangled states','Does not create entangled states','Create entangled states?']:
        check(send(blank,'make: '+text)['decision']=='abstain','misleading statement')
    ghz = blank.replace('    c.measure_all()','    c.cx(0,1)\n    c.measure_all()')
    check(send(ghz,'Recover coherence from Z counts')['decision']=='ambiguous','underdetermined law')
    check(send(ghz)['decision']=='abstain','absent assertion')
    literal = 'q = QuantumCircuit(2,2)\n# Expected counts: 00 and 11, each 50%\nq.h(0)\nq.measure([0,1],[0,1])\n'
    check(send(literal)['decision']=='contradiction','lost literal detection')
    altered = sources['J07'].replace('folded.compose(circuit.inverse(), inplace=True)',
                                     'folded.compose(circuit, inplace=True)')
    check(investigate(altered)['decision']=='conditional conflict','lost inverse')
    tests = replay()['horizons']
    direct = json.loads(Path(__file__).with_name('experiment.json').read_text())
    for width in direct[1:]:
        for calc,row in zip(tests,width['results'],strict=True):
            for key in ('fixed','adaptive'):
                check(F(calc[key],calc['denominator'])==F(row[key+'_error']),'Bayes risk mismatch')
    for trial in costs():
        check(all(sum(r['shots'])==trial['budget'] for r in trial['results'].values()),'budget')
    return dict(qualification='development only',widths=7,known_inputs=len(data),
                reduced_and_direct_agree=True,hardware=False,external_cases=0)


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
