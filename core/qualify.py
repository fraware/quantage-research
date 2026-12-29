"""Development comparison on every retained position. No external scores."""
from collections import Counter
import json
from pathlib import Path
from core.investigate import packet
from phase17.pilot import decide

ROOT = Path(__file__).resolve().parents[1]
DATA = ['phase16/eligible','phase16/h_eligible','phase17/eligible','phase17/j_eligible']


def inputs():
    for path in DATA:
        yield from json.loads((ROOT/(path+'.json')).read_text())


def evaluate():
    records = {}
    for row in inputs():
        data = json.dumps(dict(source=row['source'],context='archived development',
                               environment='ideal',domain='diagnostic')).encode()
        record = packet(data)
        record['baseline'] = decide(data)['decision']
        if row['id'] in records:
            raise ValueError('duplicate position')
        records[row['id']] = record
    if len(records)!=59:
        raise ValueError('missing rows')
    return records


def compact(data):
    return dict(totals=dict(Counter(r['decision'] for r in data.values())),
                baseline=dict(Counter(r['baseline'] for r in data.values())),
                results={key:[r['decision'],r['reason'],len(r['paths'])] for key,r in data.items()},
                repairs={key:r['edit'] for key,r in data.items() if r['edit']})


if __name__=='__main__':
    print(json.dumps(compact(evaluate()),indent=2))
