"""Conservative offline adapter for literal predicted output laws.

The packet contains only pre-transition source and contemporaneous material.
No adjudication label or reference analyzer is consumed here.
"""
import json
from hashlib import sha256
from pathlib import Path
import re
import sys
from phase15.custody import unique, fields
from phase17.scope import scan

# Literal predictions in original source comments, under an ideal executed path.
PATTERN = re.compile(r'^\s*#\s*(?:expected|ideal)\s+(?:outcomes|counts|measurements)\s*:\s*'
                     r'([01]{2,8})\s*(?:and|,)\s*([01]{2,8})\s*,?\s*(?:each\s*)?'
                     r'(?:50%|with probability 1/2)(?: each)?\.?\s*$',re.I)


def decide(raw):
    result = dict(packet=sha256(raw).hexdigest(),decision='abstain',patch=None)
    packet = json.loads(raw.decode('utf8'),object_pairs_hook=unique)
    fields(packet,'source context domain environment')
    if not all(type(v)==str and v.strip() for v in packet.values()):
        raise ValueError('incomplete contemporaneous packet')
    source = packet['source']
    report = scan(dict(id='packet',source=source))
    lines = source.splitlines()
    matches = [(j,m) for j,line in enumerate(lines,1) if (m:=PATTERN.fullmatch(line))]
    if len(matches)!=1 or len(report['paths'])!=1:
        return result
    line,match = matches[0]
    row, = report['paths']
    a,b = match.groups()
    if (row['scope']!='module' or row['bindings'] or row['stop']!='end' or
        row['classical']!=row['n'] or a==b or len(a)!=len(b) or len(a)!=row['n'] or
        not row['origin']<line<row['stage'] or any(g[0] not in ('x','cx','h','swap','z','cz')
                                                    for g in row['gates'])):
        return result
    predicted = {a:0.5,b:0.5}
    # Agreement on one readout never certifies other dependent assertions.
    for word in sorted(set(predicted)|set(row['law'])):
        actual = row['law'].get(word,0.)
        target = predicted.get(word,0.)
        if abs(actual-target)>1e-6:
            result.update(decision='contradiction',quote=lines[line-1],line=line,
                          domain='single ideal zero-initialized module path, Z measurement',
                          preparation=row['gates'],readout=row['mapping'],stage=row['stage'],
                          predicted=predicted,implemented=row['law'],witness=word)
            break
    return result


if __name__=='__main__':
    print(json.dumps(decide(Path(sys.argv[1]).read_bytes()),sort_keys=True,indent=2))
