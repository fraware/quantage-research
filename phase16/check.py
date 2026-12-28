"""Recompute the redistributed subset and bind the patches to their source."""
from difflib import unified_diff
import json
from pathlib import Path
from phase15.contracts import scan as baseline
from phase16.discover import scan
from phase16.study import proposed

BASE = Path(__file__).parent
RUN = BASE.parent / 'runs/20261228-phase-xvi'


def replay(name, function, filename, size):
    sources = json.loads((BASE / filename).read_text())
    sealed = json.loads((RUN / (name + '.json')).read_text())
    if len(set(r['id'] for r in sources)) != size:
        raise ValueError(filename)
    totals = dict(files=len(sources), circuits=0, assertions=0, conflicts=[])
    for row in sources:
        key = row['id']
        record = sealed[int(key[1:])-1]
        if json.loads(json.dumps(function(row))) != record:
            raise ValueError((name, key))
        circuits = record.get('circuits', record.get('experiments', []))
        totals['circuits'] += len(circuits)
        for circuit in circuits:
            for item in circuit.get('claims', []):
                totals['assertions'] += 1
                if item['verdict'] == 'conflict':
                    totals['conflicts'].append(key)
            for a in circuit.get('assertions', []) + circuit.get('layers', []):
                totals['assertions'] += 1
                if a['result']['decision'] == 'conflict':
                    totals['conflicts'].append(key)
    return totals


def patches():
    row, = [r for r in json.loads((BASE/'h_eligible.json').read_text()) if r['id']=='H05']
    original = row['source'].splitlines(True)
    edit = json.loads((RUN/'h.json').read_text())[4]['circuits'][0]['layers'][0]['repair']['edit']
    sealed = original[:edit['first']-1] + [edit['replacement']] + original[edit['last']:]
    extended = original.copy()
    extended[53] = extended[53].replace('qc.cx(', 'qc.cz(')
    path = 'example_time_dilation.py'
    for label, lines in [('sealed', sealed), ('register', extended)]:
        yield BASE/f'H05-{label}.patch', ''.join(unified_diff(original, lines, 'a/'+path, 'b/'+path)).encode()


if __name__ == '__main__':
    for patch, expected in patches():
        if patch.read_bytes() != expected:
            raise ValueError(patch)
    print(json.dumps(dict(G=replay('predictions', scan, 'eligible.json', 25),
                          XV=replay('baseline', baseline, 'eligible.json', 25),
                          H=replay('h', proposed, 'h_eligible.json', 17)), indent=2))
