"""Small static circuit extractor. Only literal pure expressions and explicit calls."""
import ast
import math
import operator

BINARY = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
          ast.Div: operator.truediv, ast.FloorDiv: operator.floordiv}
ARITY = dict(h=1,x=1,y=1,z=1,s=1,sdg=1,t=1,tdg=1,id=1,p=1,u1=1,rz=1,
             rx=1,ry=1,cx=2,cz=2,swap=2,cp=2,cu1=2,rzz=2,ccx=3)
ANGLE = {'p','u1','cp','cu1','rz','rzz','rx','ry'}
UNSUPPORTED = (ValueError,TypeError,KeyError,IndexError,ArithmeticError,RecursionError)


def need(test):
    if not test:
        raise ValueError('unsupported')


def value(node, env):
    if isinstance(node,ast.Name):
        return env[node.id] if node.id in env else {'pi':math.pi}[node.id]
    if isinstance(node,ast.Constant) and type(node.value) in (int,float,str):
        result=node.value
    elif isinstance(node,ast.Attribute) and ast.unparse(node) in ('np.pi','math.pi','numpy.pi'):
        return math.pi
    elif isinstance(node,(ast.List,ast.Tuple)):
        need(len(node.elts)<=128)
        return tuple(value(x,env) for x in node.elts)
    elif isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub):
        result=-value(node.operand,env)
    elif isinstance(node,ast.BinOp):
        a,b=value(node.left,env),value(node.right,env)
        need(type(a) in (int,float) and type(b) in (int,float))
        if isinstance(node.op,ast.Pow):
            need(type(b)==int and abs(b)<=12)
            result=a**b
        else:
            result=BINARY[type(node.op)](a,b)
    elif isinstance(node,ast.Call) and not node.keywords:
        f=ast.unparse(node.func)
        args=[value(v,env) for v in node.args]
        if f=='range':
            r=range(*args)
            need(len(r)<=128)
            return tuple(r)
        if f=='reversed':
            seq,=args
            need(isinstance(seq,tuple))
            return seq[::-1]
        if f in ('list','tuple'):
            seq,=args
            need(isinstance(seq,tuple))
            return seq
        raise ValueError
    else:
        raise ValueError
    need(type(result)==str or (type(result) in (float,int) and abs(result)<=100000))
    return result


def vector(x):
    return x if type(x)==tuple else (x,)


class Trace:
    def __init__(self, functions):
        self.functions=functions
        self.receiver=None
        self.gates=[]
        self.read={}
        self.budget=2048
        self.end=None

    def call(self,call,env):
        name=ast.unparse(call.func)
        args=call.args
        if name in self.functions:
            fn=self.functions[name]
            need(not call.keywords and len(fn.args.args)==len(args) and args
                 and ast.unparse(args[0])==self.receiver)
            params=[v.arg for v in fn.args.args]
            local=dict(zip(params[1:],(value(x,env) for x in args[1:])))
            old=self.receiver
            self.receiver=params[0]
            self.block(fn.body,local)
            self.receiver=old
            return
        need(isinstance(call.func,ast.Attribute) and
             ast.unparse(call.func.value)==self.receiver and not call.keywords)
        op=call.func.attr
        if op=='barrier':
            return
        if op=='append':
            need(not self.read and len(args)==2)
            gate=args[0]
            rev=isinstance(gate,ast.Call) and isinstance(gate.func,ast.Attribute) and gate.func.attr=='inverse'
            if rev:
                need(not gate.args and not gate.keywords)
                gate=gate.func.value
            need(isinstance(gate,ast.Call) and ast.unparse(gate.func) in ('QFT','QFTGate')
                 and len(gate.args)==1 and len(gate.keywords)<=1)
            for k in gate.keywords:
                need(k.arg=='inverse' and isinstance(k.value,ast.Constant) and type(k.value.value)==bool)
                rev ^= k.value.value
            sites=value(args[1],env)
            need(sites==tuple(range(value(gate.args[0],env))) and 0<len(sites)<=self.n)
            self.gates.append(['iqft' if rev else 'qft',list(sites),None,call.lineno])
            return
        vals=[value(v,env) for v in args]
        if op in ('measure','measure_all'):
            if op=='measure_all':
                need(not vals and not self.bits)
                self.bits=self.n
                vals=[tuple(range(self.n))]*2
            q,c=map(vector,vals)
            for i,j in zip(q,c,strict=True):
                need(type(i)==type(j)==int and 0<=i<self.n and 0<=j<self.bits
                     and j not in self.read and i not in self.read.values())
                self.read[j]=i
            if len(self.read)==self.bits:
                self.end=call.lineno
            return
        need(not self.read)
        angle=vals.pop(0) if op in ANGLE else None
        need(len(vals)==ARITY[op] and (angle is None or type(angle) in (int,float)))
        if len(vals)>1:
            need(all(type(v)==int for v in vals))
        for sites in zip(*map(vector,vals),strict=True):
            need(len(set(sites))==len(sites) and all(type(i)==int and 0<=i<self.n for i in sites))
            self.gates.append([op,list(sites),angle,call.lineno])

    def block(self,body,env):
        for s in body:
            if self.end:
                return
            self.budget-=1
            need(self.budget>=0 and len(self.gates)<=128)
            if isinstance(s,(ast.Import,ast.ImportFrom,ast.FunctionDef)):
                need(not self.receiver)
                continue
            if isinstance(s,ast.For):
                need(not s.orelse and isinstance(s.target,ast.Name) and s.target.id!=self.receiver)
                seq=value(s.iter,env)
                need(type(seq)==tuple)
                for k in seq:
                    env[s.target.id]=k
                    self.block(s.body,env)
                continue
            if isinstance(s,(ast.Assign,ast.AugAssign)):
                if isinstance(s,ast.Assign):
                    target,=s.targets
                else:
                    target=s.target
                need(isinstance(target,ast.Name) and target.id!=self.receiver)
                v=s.value
                if isinstance(v,ast.Call) and ast.unparse(v.func)=='QuantumCircuit':
                    need(not self.receiver and len(v.args) in (1,2) and all(k.arg=='name' for k in v.keywords))
                    self.receiver=target.id
                    self.n=value(v.args[0],env)
                    self.bits=value(v.args[1],env) if len(v.args)>1 else 0
                    need(type(self.n)==type(self.bits)==int and 0<=self.bits<=self.n<=8 and self.n)
                    self.start=s.lineno
                else:
                    try:
                        item=value(v,env)
                        if isinstance(s,ast.AugAssign):
                            need(type(item) in (int,float) and type(env[target.id]) in (int,float))
                            item=BINARY[type(s.op)](env[target.id],item)
                            need(abs(item)<=100000)
                        env[target.id]=item
                    except UNSUPPORTED:
                        if self.receiver:
                            raise
                        env.pop(target.id,None)
                continue
            if isinstance(s,ast.Expr) and isinstance(s.value,ast.Constant):
                continue
            if not self.receiver and isinstance(s,ast.Expr):
                continue
            need(isinstance(s,ast.Expr) and isinstance(s.value,ast.Call))
            self.call(s.value,env)

    def build(self,scope,body,env):
        self.block(body,dict(env))
        need(self.end and len(self.gates)<=128)
        return dict(scope=scope,args=env,start=self.start,end=self.end,n=self.n,
                    gates=self.gates,read=[self.read[j] for j in range(self.bits)])


def traces(source):
    tree=ast.parse(source)
    funcs={s.name:s for s in tree.body if isinstance(s,ast.FunctionDef)}
    try:
        yield Trace(funcs).build('module',tree.body,{})
    except UNSUPPORTED:
        pass
    for name,fn in funcs.items():
        spec=fn.args
        if fn.decorator_list or spec.kwonlyargs or spec.vararg or spec.kwarg or spec.posonlyargs:
            continue
        names=[a.arg for a in spec.args]
        calls=[s.value.args for s in tree.body if isinstance(s,ast.Expr) and
               isinstance(s.value,ast.Call) and ast.unparse(s.value.func)==name and not s.value.keywords]
        for args in (calls or [[]])[:8]:
            try:
                need(len(names)-len(spec.defaults)<=len(args)<=len(names))
                rest=len(names)-len(args)
                vals=list(args)+(spec.defaults[-rest:] if rest else [])
                yield Trace(funcs).build(name,fn.body,dict(zip(names,[value(x,{}) for x in vals])))
            except UNSUPPORTED:
                continue
