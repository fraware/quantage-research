"""Bounded AST interpreter over explicit values only, never executing Python input.

Conventions: unshadowed standard names, exact decimal constants, no descriptors,
no mutable globals. Exceptions discard that candidate. This is a research model
for reviewed code fragments, not a semantics for arbitrary Python.
"""
import ast
from fractions import Fraction as F
import operator
from phase14.law import law


class LogTime:
    """Exact multiple of log(2), never substituted by an ordinary integer."""
    def __init__(self,m):
        self.m = F(m)

    def __neg__(self):
        return LogTime(-self.m)


class Object:
    def __init__(self,kind,**fields):
        self.kind = kind
        self.fields = fields


class Return(Exception):
    pass


def need(test):
    if not test:
        raise ValueError("unsupported")


def vector(x):
    return x if type(x) in (list,tuple,range) else [x]


class Machine:
    def __init__(self,functions,forced=None):
        self.functions = functions
        self.obj = Object("self")
        self.forced = forced
        self.events = []
        self.remaining = 3000

    def invoke(self,fn,args):
        need(not fn.decorator_list and not fn.args.vararg and not fn.args.kwarg)
        env = dict(zip([k.arg for k in fn.args.args],args,strict=True))
        try:
            self.block(fn.body,env)
        except Return as r:
            return r.args[0]
        return None

    def tick(self):
        self.remaining-=1
        need(self.remaining>0)

    def expr(self,e,env):
        self.tick()
        get = lambda a:self.expr(a,env)
        if isinstance(e,ast.Name):
            return env[e.id]
        if isinstance(e,ast.Attribute):
            if isinstance(e.value,ast.Name) and e.value.id not in env and e.attr.isupper():
                return ast.unparse(e)
            return get(e.value).fields[e.attr]
        if isinstance(e,ast.Constant):
            return F(str(e.value)) if type(e.value)==float else e.value
        if isinstance(e,(ast.Tuple,ast.List)):
            return [get(v) for v in e.elts]
        if isinstance(e,ast.Subscript):
            return get(e.value)[get(e.slice)]
        if isinstance(e,ast.UnaryOp) and isinstance(e.op,ast.USub):
            return -get(e.operand)
        if isinstance(e,ast.BinOp):
            x,y=get(e.left),get(e.right)
            if isinstance(x,LogTime) and isinstance(e.op,ast.Div) and type(y) in (int,F):
                return LogTime(x.m/y)
            need(all(type(v) in (F,int) and abs(v)<=10**9 for v in (x,y)))
            if isinstance(e.op,ast.Div):
                return F(x)/F(y)
            return {ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul}[type(e.op)](x,y)
        if isinstance(e,ast.Compare) and len(e.ops)==1:
            a,b=get(e.left),get(e.comparators[0])
            return {ast.Eq:operator.eq,ast.Gt:operator.gt,ast.Lt:operator.lt,
                    ast.In:lambda x,y:x in y}[type(e.ops[0])](a,b)
        if isinstance(e,ast.IfExp):
            return get(e.body if get(e.test) else e.orelse)
        need(isinstance(e,ast.Call))
        args=[get(x) for x in e.args]
        kw={x.arg:get(x.value) for x in e.keywords}
        name=ast.unparse(e.func)
        if name=="QuantumCircuit":
            need(not kw and len(args) in (1,2) and 1<=args[0]<=4)
            return Object("circuit",n=args[0],bits=args[1] if len(args)==2 else 0,gates=[],read={})
        if name=="NoiseModel" and not args and not kw:
            return Object("model",rates={})
        if name=="AerSimulator" and not args and set(kw)<={"noise_model","method","seed_simulator"}:
            return Object("backend",model=kw.get("noise_model"))
        if name=="depolarizing_error" and not kw and len(args)==2:
            return (F(args[0]),args[1])
        if name=="np.exp" and not kw and len(args)==1:
            # Inputs use T2=1 and symbolic t=m log(2), represented by m.
            need(isinstance(args[0],LogTime))
            v=args[0].m
            need(v.denominator==1 and abs(v)<=16)
            return F(2)**int(v)
        if name=="np.clip" and not kw and len(args)==3:
            return max(args[1],min(args[0],args[2]))
        if name in ("float","int","sum","abs") and not kw and len(args)==1:
            return {"float":F,"int":int,"sum":sum,"abs":abs}[name](args[0])
        if name=="range" and not kw:
            seq=range(*args)
            need(len(seq)<=128)
            return seq
        if name=="transpile" and args and args[0].kind=="circuit":
            args[0].fields["compiled"]=True
            return args[0]
        if name in self.functions and not kw:
            return self.invoke(self.functions[name],args)
        need(isinstance(e.func,ast.Attribute))
        obj=get(e.func.value)
        op=e.func.attr
        if isinstance(obj,dict) and not kw:
            return {"get":obj.get,"values":obj.values,"items":obj.items}[op](*args)
        if obj is self.obj and not kw:
            return self.invoke(self.functions[op],[obj,*args])
        f=obj.fields
        if obj.kind=="model" and op=="add_all_qubit_quantum_error" and not kw:
            noise,targets=args
            for key in vector(targets):
                need(key not in f["rates"] and key not in ("measure","reset"))
                f["rates"][key]=noise
            return None
        if obj.kind=="circuit" and not kw:
            if op=="measure_all" and not args and not f["bits"]:
                f["bits"]=f["n"]
                f["read"]=dict(enumerate(range(f["n"])))
            elif op=="measure":
                for q,c in zip(vector(args[0]),vector(args[1]),strict=True):
                    need(0<=q<f["n"] and 0<=c<f["bits"] and c not in f["read"])
                    f["read"][c]=q
            elif op!="barrier":
                need(not f["read"])
                f["gates"].extend([[op,i] for i in vector(args[0])] if len(args)==1 else [[op,*args]])
            return None
        if obj.kind=="backend" and op=="run":
            need(len(args)==1 and set(kw)<={"shots","noise_model","seed_simulator"})
            qc=args[0].fields
            need(qc["bits"]==len(qc["read"]))
            model=kw.get("noise_model",f["model"])
            rules=model.fields["rates"] if model else {}
            rates=[]
            for gate,*sites in qc["gates"]:
                p,size=rules.get(gate,(F(0),len(sites)))
                need(size==len(sites))
                rates.append(p)
            dist=law(qc["n"],qc["gates"],rates,qc["read"])
            self.events.append(dict(line=e.lineno,**qc,rates=rates,law=dist,shots=kw.get("shots")))
            return Object("job",dist=dist)
        if obj.kind=="job" and not args and not kw:
            if op=="result":
                return obj
            if op=="get_counts":
                need(self.forced in f["dist"])
                return {self.forced:1}
        raise ValueError("call")

    def block(self,body,env):
        for s in body:
            self.tick()
            get=lambda e:self.expr(e,env)
            if isinstance(s,(ast.ImportFrom,ast.Import,ast.FunctionDef,ast.ClassDef,ast.Pass)):
                continue
            if isinstance(s,ast.If):
                self.block(s.body if get(s.test) else s.orelse,env)
            elif isinstance(s,ast.For) and not s.orelse:
                for v in get(s.iter):
                    names=s.target.elts if isinstance(s.target,ast.Tuple) else [s.target]
                    for node,item in zip(names,v if isinstance(s.target,ast.Tuple) else [v],strict=True):
                        env[node.id]=item
                    self.block(s.body,env)
            elif isinstance(s,ast.Assign) and len(s.targets)==1:
                k=s.targets[0]
                v=get(s.value)
                if isinstance(k,ast.Name):
                    env[k.id]=v
                else:
                    need(isinstance(k,ast.Attribute) and get(k.value) is self.obj)
                    self.obj.fields[k.attr]=v
            elif isinstance(s,ast.AugAssign) and isinstance(s.op,ast.Add) and isinstance(s.target,ast.Name):
                env[s.target.id]+=get(s.value)
            elif isinstance(s,ast.Expr):
                get(s.value)
            elif isinstance(s,ast.Return):
                raise Return(get(s.value))
            else:
                raise ValueError("statement")
