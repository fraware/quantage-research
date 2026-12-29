"""Reassemble the source-only review. Do not treat raw agreement as adjudication."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import random

from core.qualify import inputs


def read_labels(name):
    result = json.loads(Path('xix',f'labels{name}.json').read_text())
    if set(result) != {f'{i:02d}' for i in range(59)}:
        raise ValueError('incomplete reader')
    for label, reason in result.values():
        if label not in ('pass','fail','none','unclear') or not reason:
            raise ValueError('invalid label or missing evidence')
    return result


def compare():
    rows = list(inputs())
    random.Random(1919).shuffle(rows)
    a, b = map(read_labels,'AB')
    baseline = json.loads(Path('core/qualify.json').read_text())['results']
    if len(rows)!=59 or set(baseline)!={r['id'] for r in rows}:
        raise ValueError('source set changed')
    counts, matches, results = Counter(), Counter(), {}
    for i, row in enumerate(rows):
        key = f'{i:02d}'
        left, right = a[key][0], b[key][0]
        decision = baseline[row['id']][0]
        counts[left+'/'+right] += 1
        if left == right:
            matches[left+'/'+decision] += 1
        results[key] = dict(case=row['id'],sha256=hashlib.sha256(row['source'].encode()).hexdigest(),
                            a=left,b=right,decision=decision)
    return dict(agreement=sum(r['a']==r['b'] for r in results.values()),
                labels=counts,coincidence=matches,records=results)


if __name__ == '__main__':
    print(json.dumps(compare(),indent=2))
