"""Post-review guard. Retain the original evidence and defer incomplete traces."""
import json
import re
from phase16.check import BASE
from phase16.study import proposed


def associate(row):
    """Emit traceable hypotheses. No inference about unobserved call sites."""
    for circuit in proposed(row)['circuits']:
        tr = circuit['trace']
        gates = tr['gates']
        for claim in circuit['assertions'] + circuit.get('layers', []):
            spec = claim['spec']
            result = claim['result']
            prefix = gates[:spec['count']]
            names = set(re.findall(r'\b(?:cx|cz|ccx|cp|ry|rz|rx)\b', spec['text'].lower()))
            missing = names.difference(g[0] for g in prefix)
            reason = None
            if tr['boundary'] == 'unresolved':
                reason = 'incomplete trace'
            elif missing:
                reason = 'named operations absent from prefix'
            elif not prefix or len(prefix) != spec['count'] or prefix[-1][3] > spec['end']:
                reason = 'unbound stage'
            yield dict(source=row['id'], line=spec['line'], scope=tr['scope'],
                       receiver=tr['receiver'], registers=tr['registers'],
                       bindings=tr['bindings'], stage=spec['end'], gates=len(prefix),
                       boundary=tr['boundary'], predicate=spec['kind'],
                       purities=result['purities'], reason=reason,
                       decision='defer' if reason else result['decision'])


if __name__ == '__main__':
    rows = json.loads((BASE/'h_eligible.json').read_text())
    output = [record for row in rows for record in associate(row)]
    if {r['source'] for r in output if r['decision']=='conflict'} != {'H05'}:
        raise ValueError('conflict regression')
    if not any(r['source']=='H04' and r['decision']=='defer' for r in output):
        raise ValueError('missing incomplete trace')
    print(json.dumps(output, indent=2))
