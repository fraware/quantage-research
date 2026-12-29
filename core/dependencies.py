"""Recognize two structural obligations missed by terminal-state inspection."""
import ast
from phase15.extract import UNSUPPORTED
from phase16.flow import analyze as local_kets


def aliases(src,tree):
    """Infer a finite selector from equality branches, then replay the receiver."""
    classes = [x for x in tree.body if isinstance(x,ast.ClassDef)]
    if len(classes)!=1:
        return
    cls, = classes
    methods = [f for f in cls.body if isinstance(f,ast.FunctionDef)]
    for fn in methods:
        if len(fn.args.args)!=2 or not any(isinstance(c,ast.Call) and
                ast.unparse(c.func)=='self.measure' for c in ast.walk(fn)):
            continue
        for helper in methods:
            if not any(isinstance(c,ast.Call) and ast.unparse(c.func)=='self.'+helper.name
                       for c in ast.walk(fn)):
                continue
            choices = {c.comparators[0].value for c in ast.walk(helper) if isinstance(c,ast.Compare)
                       and len(c.ops)==1 and isinstance(c.ops[0],ast.Eq)
                       and isinstance(c.comparators[0],ast.Constant)}
            if len(choices)<2 or not choices<=set('01+-'):
                continue
            sites = {c.args[0].value for c in ast.walk(helper) if isinstance(c,ast.Call)
                     and isinstance(c.func,ast.Attribute) and c.func.attr in ('h','x','z')
                     and len(c.args)==1 and isinstance(c.args[0],ast.Constant)}
            if len(sites)!=1:
                continue
            try:
                records = local_kets(src,fn.name,sorted(choices),next(iter(sites)))
            except (StopIteration,AttributeError,*UNSUPPORTED):
                continue
            if records and all(x['method']==helper.name for x in records):
                yield dict(entry=fn.name,callee=helper.name,records=records,
                           assumption='local pure ket at annotated instruction, including identity branch')


def repetitions(tree):
    """Recognize the exact doubling recurrence on a fixed transpiled circuit."""
    for fn in tree.body:
        if not isinstance(fn,ast.FunctionDef) or not ast.get_docstring(fn):
            continue
        statements = fn.body[1:]
        if len(statements)!=3:
            continue
        init,loop,ret = statements
        if not (isinstance(init,ast.Assign) and len(init.targets)==1 and isinstance(init.targets[0],ast.Name)
                and isinstance(init.value,ast.Call) and ast.unparse(init.value.func)=='transpile'
                and isinstance(loop,ast.For) and not loop.orelse and len(loop.body)==1
                and isinstance(loop.target,ast.Name) and isinstance(ret,ast.Return)):
            continue
        name = init.targets[0].id
        if ast.unparse(ret.value)!=name or loop.target.id==name:
            continue
        for arg in fn.args.args:
            k = arg.arg
            if (k not in ast.get_docstring(fn) or ast.unparse(loop.iter)!=f'range({k} - 1)'
                or ast.unparse(loop.body[0])!=f'{name} = {name}.compose({name})'):
                continue
            yield dict(method=fn.name,line=loop.body[0].lineno,parameter=k,quote=ast.get_docstring(fn),
                       copies='2**(k-1) for positive integer k',first_mismatch=[3,4],
                       assumption='literal k copies of one fixed base unitary',
                       witness='CX(0,1), input 01 in high-to-low order, output 11 vs 01',
                       limitation='input reachability and intended noise scale need review')
