"""Static free-unitary action for a guarded, single-circuit folding routine.

The word retains orientation, so raw exposure and ideal action are separate.
Only the unitary, ordinary register, layout-absent branch is in scope.
"""
import ast
import operator
from dataclasses import dataclass
from phase15.extract import need, UNSUPPORTED


@dataclass
class Circuit:
    word: tuple

    def append(self,other):
        need(isinstance(other,Circuit) and len(self.word)+len(other.word)<=256)
        self.word += other.word


def scalar(node,env):
    if isinstance(node,ast.Name):
        return env[node.id]
    if isinstance(node,ast.Constant) and type(node.value)==int:
        return node.value
    if isinstance(node,ast.BinOp):
        a,b = scalar(node.left,env),scalar(node.right,env)
        return {ast.FloorDiv:operator.floordiv,ast.Sub:operator.sub,ast.Mod:operator.mod}[type(node.op)](a,b)
    if isinstance(node,ast.Compare):
        op, = node.ops
        b, = node.comparators
        return {ast.Lt:operator.lt,ast.NotEq:operator.ne,ast.Eq:operator.eq}[type(op)](
            scalar(node.left,env),scalar(b,env))
    if isinstance(node,ast.BoolOp) and isinstance(node.op,ast.Or):
        return any(scalar(v,env) for v in node.values)
    if isinstance(node,ast.Call) and ast.unparse(node.func)=='int' and not node.keywords:
        x, = node.args
        return int(scalar(x,env))
    raise ValueError('unsupported value')


def expression(node,env):
    if isinstance(node,ast.JoinedStr):
        # Metadata only. Reject calls or embedded operations.
        need(not any(isinstance(x,ast.Call) for x in ast.walk(node)))
        return None
    if not isinstance(node,ast.Call) or ast.unparse(node.func)=='int':
        return scalar(node,env)
    if ast.unparse(node.func)=='QuantumCircuit':
        need(all(isinstance(x,ast.Starred) and isinstance(x.value,ast.Attribute)
                 and x.value.attr in ('qregs','cregs') and isinstance(x.value.value,ast.Name)
                 and isinstance(env[x.value.value.id],Circuit) for x in node.args))
        need(all(k.arg=='name' and isinstance(k.value,ast.Name) for k in node.keywords))
        return Circuit(())
    need(isinstance(node.func,ast.Attribute))
    parent = expression(node.func.value,env)
    need(isinstance(parent,Circuit))
    op = node.func.attr
    if op in ('copy','inverse','decompose'):
        need(not node.args and not node.keywords)
        return Circuit(tuple(-g for g in reversed(parent.word)) if op=='inverse' else parent.word)
    if op=='append':
        arg,q = node.args
        need(not node.keywords and isinstance(q,ast.Attribute) and q.attr=='qubits'
             and ast.unparse(q.value)==ast.unparse(node.func.value))
        parent.append(expression(arg,env))
        return None
    if op=='compose':
        arg, = node.args
        if not node.keywords:
            result = Circuit(parent.word)
            result.append(expression(arg,env))
            return result
        flag, = node.keywords
        need(flag.arg=='inplace' and isinstance(flag.value,ast.Constant) and flag.value.value is True)
        parent.append(expression(arg,env))
        return None
    if op=='barrier' and not node.args and not node.keywords:
        return None
    raise ValueError('unsupported operation')


def block(body,env,limit):
    for s in body:
        limit[0]-=1
        need(limit[0]>=0)
        if isinstance(s,ast.If):
            cond = ast.unparse(s.test)
            if cond.startswith('hasattr(') and cond.endswith('.layout is not None'):
                # The protocol excludes transpiled layouts. Only skip metadata assignment.
                need(len(s.body)==1 and isinstance(s.body[0],ast.Assign) and not s.orelse
                     and ast.unparse(s.body[0]).split(' = ')[0].endswith('._layout'))
                continue
            out = block(s.body if scalar(s.test,env) else s.orelse,env,limit)
            if out is not None:
                return out
        elif isinstance(s,ast.For):
            need(not s.orelse and isinstance(s.iter,ast.Call) and ast.unparse(s.iter.func)=='range'
                 and not s.iter.keywords and isinstance(s.target,ast.Name))
            args = [scalar(x,env) for x in s.iter.args]
            seq = range(*args)
            need(len(seq)<=32)
            for i in seq:
                env[s.target.id] = i
                out = block(s.body,env,limit)
                if out is not None:
                    return out
        elif isinstance(s,ast.Expr):
            if isinstance(s.value,ast.Constant):
                continue
            expression(s.value,env)
        elif isinstance(s,ast.Assign):
            name, = s.targets
            need(isinstance(name,ast.Name))
            env[name.id] = expression(s.value,env)
        elif isinstance(s,ast.Return):
            result = expression(s.value,env)
            need(isinstance(result,Circuit))
            return result
        else:
            raise ValueError('unsupported statement')


def questions(tree):
    for fn in tree.body:
        if not isinstance(fn,ast.FunctionDef) or 'fold' not in fn.name.lower() or fn.decorator_list:
            continue
        if len(fn.args.args)!=2 or fn.args.kwonlyargs or fn.args.vararg or fn.args.kwarg:
            continue
        q,k = [x.arg for x in fn.args.args]
        if 'factor' not in k or not any(isinstance(x,ast.Attribute) and x.attr in ('inverse','compose','append')
                                       for x in ast.walk(fn)):
            continue
        try:
            records = []
            for value in (1,3,5,7):
                result = block(fn.body,{q:Circuit((1,)),k:value},[256])
                need(isinstance(result,Circuit))
                records.append([value,sum(result.word),len(result.word)])
            yield dict(function=fn.name,line=fn.lineno,records=records,
                       agrees=all(e==1 and k==n for k,e,n in records))
        except (AttributeError,*UNSUPPORTED):
            yield dict(function=fn.name,line=fn.lineno,unsupported=True)
