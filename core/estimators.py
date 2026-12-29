"""Look for a separable counterexample to a fidelity threshold in two-basis code.

Read a tiny AST fragment over binary shot matrices. Never import a candidate.
The interpretation uses float64 arithmetic, normalized ideal population fixtures
and Z then X input order. Report a counterexample to a population implication,
never an estimate of the actual experimental state.
"""
import ast
import operator
import re
from itertools import product
import numpy as np
from phase15.extract import UNSUPPORTED, need
from phase16.timeline import comments

OPS = {ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,
       ast.Div:operator.truediv,ast.Mod:operator.mod}


def expr(x,env):
    if isinstance(x,ast.Name):
        return env[x.id]
    if isinstance(x,ast.Constant):
        need(type(x.value) in (float,int) and abs(x.value)<10000)
        return x.value
    if isinstance(x,ast.Subscript):
        need(isinstance(x.value,ast.Attribute) and x.value.attr=='shape')
        return expr(x.value.value,env).shape[expr(x.slice,env)]
    if isinstance(x,ast.Compare):
        op, = x.ops
        ref, = x.comparators
        need(isinstance(op,ast.Eq))
        return expr(x.left,env)==expr(ref,env)
    if isinstance(x,ast.BinOp):
        return OPS[type(x.op)](expr(x.left,env),expr(x.right,env))
    if isinstance(x,ast.Call):
        need(not x.keywords)
        name = ast.unparse(x.func)
        args = [expr(a,env) for a in x.args]
        if name in ('float','abs','round','np.mean'):
            if name=='round':
                need(len(args)==2 and type(args[1])==int and 0<=args[1]<=12)
            else:
                need(len(args)==1)
            return {'float':float,'abs':abs,'round':round,'np.mean':np.mean}[name](*args)
        need(isinstance(x.func,ast.Attribute))
        arr = expr(x.func.value,env)
        need(isinstance(arr,np.ndarray))
        if x.func.attr=='sum' and args==[1]:
            return arr.sum(1)
        if x.func.attr=='mean' and not args:
            return arr.mean()
    raise ValueError('unsupported estimator expression')


def statistic(fn,z,x,symbol):
    env = dict(zip([p.arg for p in fn.args.args],(z,x),strict=True))
    for stmt in fn.body:
        if isinstance(stmt,ast.Expr) and isinstance(stmt.value,ast.Constant):
            continue
        if isinstance(stmt,ast.Assign):
            target, = stmt.targets
            if isinstance(target,ast.Tuple):
                need(isinstance(stmt.value,ast.Tuple))
                vals = [expr(v,env) for v in stmt.value.elts]
                for name,val in zip(target.elts,vals,strict=True):
                    need(isinstance(name,ast.Name))
                    env[name.id]=val
            else:
                need(isinstance(target,ast.Name))
                env[target.id]=expr(stmt.value,env)
        elif isinstance(stmt,ast.Return) and isinstance(stmt.value,ast.Dict):
            candidates = [(k.value,v) for k,v in zip(stmt.value.keys,stmt.value.values,strict=True)
                          if isinstance(k,ast.Constant) and isinstance(k.value,str)
                          and k.value.lower() in (symbol.lower(),symbol.lower()+'_est','fidelity')]
            field,node = candidates.pop()
            need(not candidates)
            value = float(expr(node,env))
            need(np.isfinite(value))
            return field,value
        else:
            raise ValueError('unsupported estimator body')
    raise ValueError('no matching output')


def fixture(word,basis):
    # Enumerate exactly uniform support, with each word once.
    axes = {'Z':{'0':[0],'1':[1]},'X':{'+':[0],'-':[1]}}
    choices = [axes[basis].get(c,[0,1]) for c in word]
    return np.array(list(product(*choices)),dtype=np.int64)


def threshold_questions(src,tree):
    for line,phrase in comments(src).items():
        match = re.search(r'\b([A-Za-z]+)\s*>\s*(0?\.\d+)\s+certifies genuine\b.*entanglement',phrase,re.I)
        if not match or re.search(r'not|false|incorrect|cannot|\?',phrase,re.I):
            continue
        threshold = float(match[2])
        for fn in tree.body:
            if not (isinstance(fn,ast.FunctionDef) and len(fn.args.args)==2 and
                    not fn.decorator_list and not fn.args.kwonlyargs):
                continue
            args = [a.arg.lower() for a in fn.args.args]
            if 'z' not in args[0] or 'x' not in args[1]:
                continue
            try:
                for n in (3,4,5):
                    for word in product('01+-',repeat=n):
                        z,x = fixture(word,'Z'),fixture(word,'X')
                        field,value = statistic(fn,z,x,match[1])
                        if value>threshold+1e-10:
                            yield dict(line=line,quote=phrase,method=fn.name,field=field,
                                       return_line=fn.end_lineno,product=''.join(word),
                                       threshold=threshold,score=value,z_words=len(z),x_words=len(x),
                                       assumption='universal population claim on ideal Z and X shot arrays')
                            break
            except (IndexError,AttributeError,*UNSUPPORTED):
                continue


def erased_phase(tree):
    for fn in tree.body:
        if not isinstance(fn,ast.FunctionDef) or len(fn.args.args)!=1:
            continue
        name = fn.args.args[0].arg
        if ('count' not in name or not re.search('state_?vector|wave_?function',fn.name,re.I)
            or not any(isinstance(c,ast.Call) and ast.unparse(c.func)==name+'.items'
                       for c in ast.walk(fn))):
            continue
        yield dict(line=fn.lineno,method=fn.name,assumption='arbitrary pure inputs, Z counts alone',
                   normalization=frequency_vector(fn,name),
                   states=['+','-'],common_law={'0':'1/2','1':'1/2'},x_expectation=[1,-1],
                   limit='a restricted ansatz or a representative ket is a different contract')


def frequency_vector(fn,name):
    """Distinguish a returned frequency vector from a normalized amplitude representative."""
    if not isinstance(fn.body[-1],ast.Return) or not isinstance(fn.body[-1].value,ast.Name):
        return None
    output = fn.body[-1].value.id
    sums = set()
    for stmt in fn.body[:-1]:
        if isinstance(stmt,ast.Expr) and isinstance(stmt.value,ast.Constant):
            continue
        if not (isinstance(stmt,ast.Assign) and len(stmt.targets)==1
                and isinstance(stmt.targets[0],ast.Name)):
            continue
        key = stmt.targets[0].id
        if ast.unparse(stmt.value)==f'sum({name}.values())':
            sums.add(key)
            continue
        comp = stmt.value
        if not isinstance(comp,ast.DictComp) or key!=output or len(comp.generators)!=1:
            continue
        gen, = comp.generators
        if (gen.ifs or gen.is_async or ast.unparse(gen.iter)!=name+'.items()' or
            not isinstance(gen.target,ast.Tuple) or len(gen.target.elts)!=2):
            continue
        i,c = map(ast.unparse,gen.target.elts)
        if ast.unparse(comp.key)==i and any(ast.unparse(comp.value)==c+' / '+s for s in sums):
            # Reject subsequent writes that might replace the returned mapping.
            if any(isinstance(x,ast.Name) and isinstance(x.ctx,ast.Store) and x.id==output
                   and x.lineno>stmt.lineno for x in ast.walk(fn)):
                continue
            return dict(line=stmt.lineno,counts={'00':1,'11':1},squared_norm='1/2',
                        assumption='returned relative frequencies unchanged, interpreted as ket amplitudes')
    return None
