"""Retrospective check of ket comments immediately preceding gates in a callee."""
import ast
import json
import numpy as np
from phase15.contracts import claims
from phase15.probe import evolve
from phase17.audit import retained


def checkpoints(source, path):
    functions = [f for f in ast.walk(ast.parse(source)) if isinstance(f,ast.FunctionDef)]
    for label in claims(source):
        if label['kind']!='ket' or len(label['words'][0])!=path['n']:
            continue
        pos = label['line']
        if not source.splitlines()[pos-1].lstrip().startswith('#'):
            continue
        owners = [f for f in functions if f.lineno<pos<=f.end_lineno]
        if len(owners)!=1:
            continue
        fn, = owners
        following = next((s for s in fn.body if s.lineno>pos),None)
        if not isinstance(following,ast.Expr) or not isinstance(following.value,ast.Call):
            continue
        line = following.lineno
        stacks = [names for number,names in path['calls'] if number==line and names[-1]==fn.name]
        if len(stacks)!=1:
            continue
        indices = [i for i,g in enumerate(path['gates']) if g[3]==line]
        if len(indices)!=1:
            continue
        stop = indices[0]+1
        v = np.zeros(2**path['n'],complex)
        v[0] = 1
        a,b = [int(w,2) for w in label['words']]
        sign = complex(label['phase'].replace('i','j')+'1') if len(label['phase'])==1 else complex(label['phase'].replace('i','j'))
        scores = []
        for i,g in enumerate(path['gates'],1):
            v = evolve(v,g)
            if i in (stop,len(path['gates'])):
                scores.append(round(float(abs(v[a]+sign.conjugate()*v[b])**2/2),10))
        yield dict(line=pos,call=stacks[0],gate=line,prefix=stop,
                   fidelity=scores[0],at_measurement=scores[-1])


def run():
    output = []
    for row,record in retained():
        for path in record['current'].get('paths',[]):
            for point in checkpoints(row['source'],path):
                output.append(dict(source=row['id'],**point))
    return output


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
