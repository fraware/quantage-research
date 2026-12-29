"""Post-review guard. Localize preparation comments to the next gate block."""
import json
from pathlib import Path
from phase15.contracts import inspect,scan
from phase15.physical import require


def guard(row):
    lines=row['source'].splitlines()
    observations=[]
    for e in scan(row)['experiments']:
        t=e['trace']
        for c in e['claims']:
            if c['verdict']!='conflict':
                continue
            line=c['line']
            if not lines[line-1].lstrip().startswith('#'):
                continue
            stop=next((k for k in range(line+1,t['end']+1)
                       if lines[k-1].lstrip().startswith('#')),t['end']+1)
            prefix=[g for g in t['gates'] if g[-1]<stop]
            if not prefix or not any(g[-1]>line for g in prefix):
                continue
            local=inspect(dict(t,gates=prefix),[{k:v for k,v in c.items() if k in
                          ('kind','words','line','phase')}])
            observations.append(dict(id=row['id'],line=line,kind=c['kind'],last_gate=prefix[-1][-1],
                                     stage=local['claims'][0]['verdict'],final=c['verdict']))
    return observations


if __name__=='__main__':
    base=Path(__file__).parent
    records=[x for f in ('second','third') for r in json.loads((base/(f+'.json')).read_text())
             for x in guard(r)]
    require(sum(r['stage']=='compatible' and r['id']=='F01' for r in records)==2,'scope regression')
    require(any(r['stage']=='conflict' and r['id']=='E09' for r in records),'lost contradiction')
    print(json.dumps(records,indent=2))
