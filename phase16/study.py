"""Secondary study. Preserve original questions and add local postconditions."""
import ast
import json
from pathlib import Path
import re
import sys
import tokenize
from phase15.extract import UNSUPPORTED
from phase16.timeline import comments
from phase16.discover import scan,evaluate,repair


def count_questions(src):
    """Emit a conditional impossibility witness for count-to-state claims."""
    for fn in ast.walk(ast.parse(src)):
        if not isinstance(fn,ast.FunctionDef):
            continue
        description=fn.name+' '+(ast.get_docstring(fn) or '')
        params=[a.arg for a in fn.args.args if a.arg not in ('self','cls')]
        if not re.search(r'state[ _-]?vector|wave[ _-]?function',description,re.I):
            continue
        if not any(re.search('counts|histogram',p,re.I) for p in params):
            continue
        yield dict(line=fn.lineno,method=fn.name,parameters=params,
                   assumption='arbitrary pure inputs, only Z outcomes supplied',
                   states=['(|0> + |1>)/sqrt(2)','(|0> - |1>)/sqrt(2)'],
                   common_law={'0':0.5,'1':0.5},x_expectations=[1,-1],
                   verdict='review input domain',repair=None)


def checkpoints(tr,src):
    """Link one gate-layer question to a nearby explicit entanglement phrase."""
    notes=comments(src)
    for begin,end,left,right in tr['groups']:
        gates=tr['gates'][left:right]
        if not any(g[0] in ('cx','cz','ccx','cp') for g in gates):
            continue
        near=[(j,label) for j,label in notes.items() if begin-4<=j<=end and
              re.search(r'\bentangl(?:ing|ed|ement|e|es)\b',label,re.I) and
              not re.search(r'\b(?:no|not|disentangle|without|undo|remove)\b',label,re.I)]
        if not near:
            continue
        line,text=near[-1]
        yield dict(kind='entangled',line=line,text=text,anchor=begin,end=end,
                   count=right,inline=False,interpretation='nonproduct at layer exit')


def proposed(row):
    result=scan(row)
    src=row['source']
    try:
        result['count_questions']=list(count_questions(src))
        for c in result['circuits']:
            tr=c['trace']
            c['layers']=[]
            for spec in checkpoints(tr,src):
                state=evaluate(tr,spec)
                claim=dict(spec=spec,result=state)
                if state['decision']=='conflict':
                    claim['repair']=repair(src,tr,spec)
                c['layers'].append(claim)
    except (SyntaxError,tokenize.TokenError,*UNSUPPORTED) as exc:
        result['abstention']=type(exc).__name__
    return result


if __name__=='__main__':
    print(json.dumps([proposed(row) for row in json.loads(Path(sys.argv[1]).read_text())],indent=2))
