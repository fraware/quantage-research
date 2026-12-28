"""Conditional source-level predictions. No evaluation of third-party programs."""
import json
from pathlib import Path
import re
import sys
from phase14.post import conflicts,support
from phase15.extract import traces,UNSUPPORTED
from phase15.probe import analyze,distribution,probabilities


def baseline(row):
    try:
        word=support(row['source'])
    except UNSUPPORTED:
        word=None
    return dict(id=row['id'],word=word,conflicts=list(conflicts(row['source'])))


def scan(row):
    src=row['source']
    result=baseline(row)
    result['experiments']=[]
    for trace in traces(src):
        run=analyze(trace)
        run['claims']=[]
        for i,line in enumerate(src.splitlines(),1):
            # Candidate attribution, never counted until independent scope review.
            pattern=r"\b(?:expect(?:ed)?|always|deterministic(?:ally)?|must (?:get|measure)|should (?:be|get|measure))\s*(?:result|outcome|output|state)?\s*[:=]?\s*['\"|]?([01]+)\b"
            for word in re.findall(pattern,line,re.I):
                if len(word)==len(trace['read']):
                    run['claims'].append(dict(line=i,word=word,probability=run['law'].get(word,0)))
        run['alternatives']=[]
        for conflict in result['conflicts']:
            changed=[]
            for op,sites,t,line in trace['gates']:
                if line==conflict['line'] and op in ('cp','cx','cz') and conflict['comment'] in ('cx','cz'):
                    op,t=conflict['comment'],None
                changed.append([op,sites,t,line])
            if changed!=trace['gates']:
                run['alternatives'].append(dict(line=conflict['line'],law=probabilities(distribution(trace,changed))))
        result['experiments'].append(run)
    return result


if __name__=='__main__':
    method=baseline if sys.argv[2:]==['--baseline'] else scan
    print(json.dumps([method(r) for r in json.loads(Path(sys.argv[1]).read_text())],indent=2))
