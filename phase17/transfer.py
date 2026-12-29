"""Verify retained J predictions and reproduce the narrow post-review patch."""
import ast
from difflib import unified_diff
import json
from phase17.audit import BASE,RUN,read
from phase17.folding import scan


def patch(src):
    lines = src.splitlines(True)
    index, = [i for i,line in enumerate(lines) if line.strip()=='if s == 1:']
    end = index+2
    new = lines[:index]+['        if s == 1 or n_layers == 1:\n',
                         '            per_layer_factors = [s] * n_layers\n']+lines[end:]
    ast.parse(''.join(new))
    return ''.join(unified_diff(lines,new,'a/layerwise_zne.py','b/layerwise_zne.py'))


def run():
    data = read(RUN/'folds.json')
    keep = read(BASE/'j_eligible.json')
    for r in keep:
        if scan(r)!=data[int(r['id'][1:])-1]:
            raise ValueError(r['id'])
    example, = [r for r in keep if r['id']=='J04']
    if patch(example['source']).encode()!=(BASE/'J04-single.patch').read_bytes():
        raise ValueError('patch differs')
    return {r['id']:len(scan(r)['hypotheses']) for r in keep}


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
