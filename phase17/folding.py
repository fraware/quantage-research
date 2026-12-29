"""Exploratory analysis of global noise folding in a free unitary generator."""
import ast
import json
from pathlib import Path
import re
import sys
from phase15.extract import need, value, UNSUPPORTED


class Word:
    """Track action exponent and total unoptimized copies separately."""
    def __init__(self, exponent=1, length=1):
        need(abs(exponent)<=length<=10000)
        self.e,self.length = exponent,length


def expression(node,env):
    if isinstance(node,ast.Name):
        return env[node.id]
    if not isinstance(node,ast.Call):
        return value(node,env)
    if ast.unparse(node.func).split('.')[-1]=='transpile':
        return expression(node.args[0],env)
    if ast.unparse(node.func).split('.')[-1]=='QuantumCircuit':
        return Word(0,0)
    need(isinstance(node.func,ast.Attribute))
    base = expression(node.func.value,env)
    need(isinstance(base,Word))
    op = node.func.attr
    if op in ('copy','inverse'):
        return Word(-base.e if op=='inverse' else base.e,base.length)
    if op=='repeat':
        times = value(node.args[0],env)
        return Word(base.e*times,base.length*times)
    if op=='barrier':
        return None
    need(op=='compose' and len(node.args)==1)
    right = expression(node.args[0],env)
    need(isinstance(right,Word))
    out = Word(base.e+right.e,base.length+right.length)
    for k in node.keywords:
        need(k.arg in ('inplace','front') and isinstance(k.value,ast.Constant))
        if k.arg=='inplace' and k.value.value:
            base.e,base.length = out.e,out.length
            return None
    return out


def block(body,env,budget):
    for stmt in body:
        budget[0]-=1
        need(budget[0]>=0)
        if isinstance(stmt,ast.Assign):
            name, = stmt.targets
            need(isinstance(name,ast.Name))
            env[name.id] = expression(stmt.value,env)
        elif isinstance(stmt,ast.Expr):
            expression(stmt.value,env)
        elif isinstance(stmt,ast.Return):
            return expression(stmt.value,env)
        elif isinstance(stmt,ast.For):
            need(not stmt.orelse and isinstance(stmt.target,ast.Name))
            sequence = value(stmt.iter,env)
            need(isinstance(sequence,tuple))
            for i in sequence:
                env[stmt.target.id] = i
                result = block(stmt.body,env,budget)
                if result is not None:
                    return result
        else:
            raise ValueError


def inspect_function(fn):
    args = [a.arg for a in fn.args.args]
    q, = [a for a in args if re.fullmatch('q?c|q?circ(?:uit)?|base_circuit|original_circuit',a,re.I)]
    k, = [a for a in args if re.search('scale|factor|fold|repeat|stretch|^k$|^n$|level',a,re.I)]
    out = []
    for factor in (1,3,5,7):
        result = block(fn.body,{q:Word(),k:factor},[500])
        need(isinstance(result,Word))
        out.append([factor,result.e,result.length])
    return q,k,out


def scan(row):
    src = row['source']
    report = dict(id=row['id'],hypotheses=[])
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return dict(report,error='syntax')
    for f in ast.walk(tree):
        if not isinstance(f,ast.FunctionDef):
            continue
        if not re.search('fold|scale_noise|amplify|stretch',f.name,re.I):
            continue
        item = dict(line=f.lineno,method=f.name)
        report['hypotheses'].append(item)
        try:
            q,k,obs = inspect_function(f)
            item.update(observed=obs, action_failure=any(e!=1 for _,e,_ in obs),
                        scale_failure=any(n!=l for n,_,l in obs))
            if not (item['action_failure'] or item['scale_failure']):
                continue
            # This counterexample only concerns arbitrary unitary inputs.
            fail = next(((a,e) for a,e,_ in obs if e!=1),None)
            if fail:
                a,e = fail
                item['witness'] = dict(scale=a,exponent=e,gate='Ry',angle='pi/10007',
                                      initial='0',measurement='Z',alternative='X')
            lines = src.splitlines(True)
            start = f.body[0].lineno
            indent = ' '*f.body[0].col_offset
            need(start>f.lineno and not f.decorator_list)
            body = [f'if type({k}) is not int or {k} < 1 or {k} % 2 == 0:',
                    "    raise ValueError('expected positive odd global scale')",
                    f'result = {q}.copy()', f'for _ in range(({k}-1)//2):',
                    f'    result = result.compose({q}.inverse()).compose({q})',
                    'return result']
            replacement = ''.join(indent+s+'\n' for s in body)
            patched = ''.join(lines[:start-1]+[replacement]+lines[f.end_lineno:])
            ast.parse(patched)
            trial = ast.parse('def model('+q+','+k+'):\n'+''.join('    '+s+'\n' for s in body[2:])).body[0]
            check = inspect_function(trial)[2]
            need(all(e==1 and n==l for n,e,l in check))
            item.update(edit=dict(first=start,last=f.end_lineno,replacement=replacement),after=check)
        except UNSUPPORTED:
            item['abstention']='unsupported path'
    return report


if __name__=='__main__':
    print(json.dumps([scan(r) for r in json.loads(Path(sys.argv[1]).read_text())],indent=2))
