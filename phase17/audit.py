"""Reproduce the retained cohort by immutable position and count scoped records."""
import json
from pathlib import Path
from phase17.seal import replay

BASE = Path(__file__).parent
RUN = BASE.parent/'runs/20261228-phase-xvii'


def read(path):
    return json.loads(path.read_text())


def retained():
    sealed = read(RUN/'predictions.json')
    for row in read(BASE/'eligible.json'):
        key = row['id']
        record = sealed[int(key[1:])-1]
        if json.loads(json.dumps(replay(row)))!=record:
            raise ValueError(f'changed prediction at {key}')
        yield row,record


def tally():
    results = {}
    for row,record in retained():
        paths = record['current'].get('paths',[])
        previous = record['previous'].get('circuits',[])
        tests = [t for c in previous for t in c['assertions']+c.get('layers',[])]
        results[row['id']] = dict(paths=len(paths),tested=sum(bool(p['tests']) for p in paths),
            assertions=sum(len(p['tests']) for p in paths), stopped=sum(type(p['stop'])==int for p in paths),
            conflicts=sum(p['conflict'] for p in paths), edits=int(bool(record['current'].get('repair'))),
            previous_assertions=len(tests),previous_conflicts=sum(t['result']['decision']=='conflict' for t in tests))
    return dict(records=results, totals={k:sum(r[k] for r in results.values()) for k in next(iter(results.values()))})


if __name__=='__main__':
    print(json.dumps(tally(),indent=2))
