"""Partial semantics for local histogram arithmetic on curated Python ASTs.

No import, eval, attribute reflection or upstream dispatch. This is a
research recognizer for reviewed excerpts, not a hostile-input sandbox.
Unsupported control flow aborts the trace. Function argument bindings are
hypotheses and do not establish end-to-end equivalence.
"""
import ast
import math
import operator
import re
from phase10.functional import WIDTH, TOTAL

WIDTHS = WIDTH | {"n_bits", "nbits", "size", "num_qubit", "n_wires", "num_wires"}
TOTALS = TOTAL | {"num_measurements", "num_trials", "n_samples", "total_counts"}
OPS = {ast.Add:operator.add, ast.Sub:operator.sub, ast.Mult:operator.mul,
       ast.Div:operator.truediv, ast.FloorDiv:operator.floordiv, ast.Mod:operator.mod,
       ast.BitAnd:operator.and_, ast.BitXor:operator.xor, ast.BitOr:operator.or_}
CMP = {ast.Eq:operator.eq, ast.NotEq:operator.ne, ast.Lt:operator.lt,
       ast.Gt:operator.gt, ast.LtE:operator.le, ast.GtE:operator.ge,
       ast.In:lambda a,b:a in b, ast.NotIn:lambda a,b:a not in b}
ERRORS = (ValueError,TypeError,KeyError,IndexError,ArithmeticError,RecursionError,AttributeError)


def check(ok):
    if not ok:
        raise ValueError("outside supported fragment")


class Vector(tuple):
    """Flat numeric vectors for the explicit array constructor only."""


def binary(op,a,b):
    if type(a)==type(b)==list and isinstance(op,ast.Add):
        check(len(a)+len(b)<=2048)
        return a+b
    if isinstance(a,Vector) or isinstance(b,Vector):
        if isinstance(a,Vector) and isinstance(b,Vector):
            return Vector(binary(op,i,j) for i,j in zip(a,b,strict=True))
        if isinstance(a,Vector):
            return Vector(binary(op,i,b) for i in a)
        return Vector(binary(op,a,i) for i in b)
    if isinstance(a,str) or isinstance(b,str):
        if isinstance(op,ast.Add):
            check(type(a)==type(b)==str and len(a)+len(b)<=256)
            return a+b
        s,k=(a,b) if isinstance(a,str) else (b,a)
        check(isinstance(op,ast.Mult) and type(k)==int and 0<=k<=256 and len(s)*k<=256)
        return s*k
    if isinstance(a,set) and isinstance(b,set):
        check(isinstance(op,(ast.BitOr,ast.BitAnd)))
        return OPS[type(op)](a,b)
    check(all(type(x) in (float,int,bool) and abs(x)<=1e12 for x in (a,b)))
    if isinstance(op,ast.Pow):
        check(-2<=b<=12)
        return a**b
    if isinstance(op,(ast.LShift,ast.RShift)):
        check(0<=b<=20)
        return a<<b if isinstance(op,ast.LShift) else a>>b
    return OPS[type(op)](a,b)


def bind(t,value,env):
    if isinstance(t,ast.Name):
        env[t.id]=value
    elif isinstance(t,(ast.Tuple,ast.List)):
        for k,v in zip(t.elts,value,strict=True):
            bind(k,v,env)
    else:
        raise ValueError("side effect")


def arguments(fn):
    return [a.arg for a in (*fn.args.posonlyargs,*fn.args.args,*fn.args.kwonlyargs)]


def maps(fn):
    """Infer potential dictionary parameters from use, annotation or spelling."""
    seen=set()
    for e in ast.walk(fn):
        if isinstance(e,ast.Attribute) and e.attr in {"items","keys","values","get"} and isinstance(e.value,ast.Name):
            seen.add(e.value.id)
        if isinstance(e,ast.arg) and e.annotation and re.search("dict|mapping|counter",ast.unparse(e.annotation),re.I):
            seen.add(e.arg)
    return [k for k in arguments(fn) if k.lower() not in WIDTHS|TOTALS and
            (k in seen or re.search("counts|hist|probs|probabilities|distribution|freqs",k,re.I))]


class Trace:
    def __init__(self):
        self.fuel=16000
        self.values={}

    def tick(self):
        self.fuel-=1
        check(self.fuel>=0)

    def expr(self,e,env):
        self.tick()
        def get(node):
            return self.expr(node,env)
        if isinstance(e,ast.Name):
            return env[e.id]
        if isinstance(e,ast.Constant):
            x=e.value
            check(x is None or (type(x)==str and len(x)<=256) or
                  (type(x) in (int,float,bool) and abs(x)<=1e12))
            return x
        if isinstance(e,(ast.Tuple,ast.List,ast.Set)):
            return {ast.Tuple:tuple,ast.List:list,ast.Set:set}[type(e)](map(get,e.elts))
        if isinstance(e,ast.Dict):
            return {get(k):get(v) for k,v in zip(e.keys,e.values)}
        if isinstance(e,ast.Subscript):
            return get(e.value)[get(e.slice)]
        if isinstance(e,ast.Slice):
            return slice(*(get(x) if x else None for x in (e.lower,e.upper,e.step)))
        if isinstance(e,ast.BinOp):
            return binary(e.op,get(e.left),get(e.right))
        if isinstance(e,ast.UnaryOp):
            return {ast.USub:operator.neg,ast.Not:operator.not_,ast.UAdd:operator.pos}[type(e.op)](get(e.operand))
        if isinstance(e,ast.Compare) and len(e.ops)==1:
            return CMP[type(e.ops[0])](get(e.left),get(e.comparators[0]))
        if isinstance(e,ast.IfExp):
            return get(e.body if get(e.test) else e.orelse)
        if isinstance(e,ast.BoolOp):
            for v in e.values:
                x=get(v)
                if bool(x)==isinstance(e.op,ast.Or):
                    break
            return x
        if isinstance(e,(ast.GeneratorExp,ast.ListComp,ast.DictComp)):
            g,=e.generators
            check(not g.is_async)
            result=[] if not isinstance(e,ast.DictComp) else {}
            for v in get(g.iter):
                self.tick()
                local=env.copy()
                bind(g.target,v,local)
                if all(self.expr(cond,local) for cond in g.ifs):
                    if isinstance(result,dict):
                        result[self.expr(e.key,local)]=self.expr(e.value,local)
                    else:
                        result.append(self.expr(e.elt,local))
            return result
        if isinstance(e,ast.Call) and not e.keywords:
            args=[get(x) for x in e.args]
            f=ast.unparse(e.func)
            if f in ("math.sqrt","np.sqrt","numpy.sqrt","sqrt") and len(args)==1:
                if isinstance(args[0],Vector):
                    return Vector(map(math.sqrt,args[0]))
                return math.sqrt(args[0])
            if f in ("np.array","numpy.array","np.asarray") and len(args)==1:
                check(isinstance(args[0],list) and all(type(x) in (float,int) for x in args[0]))
                return Vector(args[0])
            if f in ("sum","np.sum","numpy.sum") and len(args)==1:
                return sum(args[0])
            if f=="range" and all(type(t)==int and abs(t)<=256 for t in args):
                return range(*args)
            if f in {"int","float","len","abs","min","max","round","list","set","bin","str"}:
                return {"int":int,"float":float,"len":len,"abs":abs,"min":min,"max":max,
                        "round":round,"list":list,"set":set,"bin":bin,"str":str}[f](*args)
            if isinstance(e.func,ast.Attribute):
                obj=get(e.func.value)
                method=e.func.attr
                if isinstance(obj,dict):
                    return {"items":dict.items,"get":dict.get,"keys":dict.keys,"values":dict.values}[method](obj,*args)
                if isinstance(obj,str):
                    if method=="replace":
                        check(len(args)==2 and args[1]=="")
                        return obj.replace(*args)
                    return {"count":str.count,"strip":str.strip}[method](obj,*args)
                if type(obj)==int and method=="bit_count" and not args:
                    return obj.bit_count()
        raise ValueError("unrecognized expression")

    def block(self,body,env):
        for s in body:
            self.tick()
            if isinstance(s,ast.Expr) and isinstance(s.value,ast.Constant):
                continue
            if isinstance(s,ast.Return):
                value=self.expr(s.value,env)
                self.values[s.lineno,"return"]=value
                return True
            if isinstance(s,ast.If):
                if self.block(s.body if self.expr(s.test,env) else s.orelse,env):
                    return True
            elif isinstance(s,ast.For) and not s.orelse:
                for v in self.expr(s.iter,env):
                    self.tick()
                    bind(s.target,v,env)
                    if self.block(s.body,env):
                        return True
            elif isinstance(s,(ast.Assign,ast.AnnAssign,ast.AugAssign)):
                t,=s.targets if isinstance(s,ast.Assign) else [s.target]
                x=self.expr(s.value,env)
                if isinstance(s,ast.AugAssign):
                    x=binary(s.op,self.expr(t,env),x)
                bind(t,x,env)
                if isinstance(t,ast.Name):
                    self.values[s.lineno,t.id]=x
            else:
                raise ValueError("unsupported statement")
        return False

    def trace(self,fn,inputs,n,shots):
        env={k:n for k in arguments(fn) if k.lower() in WIDTHS}
        env.update({k:shots for k in arguments(fn) if k.lower() in TOTALS})
        env.update(inputs)
        try:
            self.block(fn.body,env)
        except ERRORS:
            pass
        for (line,key),value in list(self.values.items()):
            if key=="return" and type(value) in (tuple,dict):
                for i,item in (enumerate(value) if type(value)==tuple else value.items()):
                    self.values[line,f"return[{i!r}]"]=item
        return {key:float(v) for key,v in self.values.items()
                if type(v) in (int,float) and abs(v)<=1e10}
