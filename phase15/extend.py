"""Secondary study. Recover explicit fragments and search low-weight measurements."""
import ast
from copy import deepcopy
import itertools
import json
from pathlib import Path
import sys
import numpy as np
from phase15.extract import Trace, traces, value, need, UNSUPPORTED
from phase15.probe import analyze, evolve, distribution


class Indices(ast.NodeTransformer):
    def __init__(self,env):
        self.env=env

    def visit_Subscript(self,node):
        seq=value(node.value,self.env)
        need(type(seq)==tuple)
        return ast.copy_location(ast.Constant(seq[value(node.slice,self.env)]),node)


class Registers(Trace):
    def __init__(self,functions):
        super().__init__(functions)
        self.registers={}

    def block(self,body,env):
        for s in body:
            if self.end:
                return
            if isinstance(s,ast.If):
                self.budget-=1
                t=s.test
                need(self.budget>=0 and isinstance(t,ast.Compare) and len(t.ops)==1)
                a,b=value(t.left,env),value(t.comparators[0],env)
                check={ast.Lt:a<b,ast.LtE:a<=b,ast.Eq:a==b,ast.NotEq:a!=b,
                       ast.Gt:a>b,ast.GtE:a>=b}[type(t.ops[0])]
                self.block(s.body if check else s.orelse,env)
                continue
            if isinstance(s,ast.Assign) and isinstance(s.value,ast.Call):
                call=s.value
                name=ast.unparse(call.func).split('.')[-1]
                target,=s.targets
                need(isinstance(target,ast.Name))
                if name in ('QuantumRegister','ClassicalRegister'):
                    need(not self.receiver and 1<=len(call.args)<=2)
                    size=value(call.args[0],env)
                    need(type(size)==int and 0<size<=8)
                    self.registers[target.id]=(name,size)
                    continue
                if name=='QuantumCircuit':
                    call=deepcopy(call)
                    call.func=ast.Name('QuantumCircuit',ast.Load())
                    if call.args and ast.unparse(call.args[0]) in self.registers:
                        n=c=0
                        for ident in call.args:
                            key=ast.unparse(ident)
                            kind,size=self.registers[key]
                            need(key not in env)
                            if kind=='ClassicalRegister':
                                need(c==0)
                                env[key]=tuple(range(size))
                                c=size
                            else:
                                env[key]=tuple(range(n,n+size))
                                n+=size
                        call.args=[ast.Constant(n),ast.Constant(c)] if c else [ast.Constant(n)]
                    s=ast.copy_location(ast.Assign([target],call),s)
            if isinstance(s,ast.Expr) and isinstance(s.value,ast.Call) and self.receiver:
                call=Indices(env).visit(deepcopy(s.value))
                if isinstance(call.func,ast.Attribute):
                    if call.func.attr=='compose':
                        need(len(call.keywords)==1 and call.keywords[0].arg=='inplace'
                             and ast.unparse(call.keywords[0].value)=='True')
                        call.keywords=[]
                        call.func.attr='append'
                        obj=call.args[0]
                        if isinstance(obj,ast.Call) and isinstance(obj.func,ast.Attribute) and obj.func.attr=='decompose':
                            need(not obj.args and not obj.keywords)
                            call.args[0]=obj.func.value
                    if call.func.attr in ('cx','cz','cp','swap','ccx','cswap'):
                        for i,arg in enumerate(call.args):
                            if isinstance(arg,ast.Name) and arg.id in self.registers:
                                item,=env[arg.id]
                                call.args[i]=ast.Constant(item)
                    if call.func.attr=='cswap':
                        need(ast.unparse(call.func.value)==self.receiver and not call.keywords)
                        control,left,right=call.args
                        need(len({value(x,env) for x in call.args})==3)
                        for op,args in [('cx',[right,left]),('ccx',[control,left,right]),('cx',[right,left])]:
                            piece=deepcopy(call)
                            piece.func.attr=op
                            piece.args=args
                            self.call(piece,env)
                        continue
                s=ast.copy_location(ast.Expr(call),s)
            super().block([s],env)


def fragments(src):
    tree=ast.parse(src)
    funcs={s.name:s for s in tree.body if isinstance(s,ast.FunctionDef)}
    constants={}
    calls={}
    for s in tree.body:
        if isinstance(s,ast.Assign) and len(s.targets)==1 and isinstance(s.targets[0],ast.Name):
            if isinstance(s.value,ast.Call) and ast.unparse(s.value.func) in funcs and not s.value.keywords:
                calls.setdefault(ast.unparse(s.value.func),[]).append((s.value.args,constants.copy()))
            try:
                constants[s.targets[0].id]=value(s.value,constants)
            except UNSUPPORTED:
                constants.pop(s.targets[0].id,None)
    for name,body in [('module',tree.body)]+[(k,v.body) for k,v in funcs.items()]:
        if name=='module':
            settings=[{}]
        else:
            spec=funcs[name].args
            settings=[]
            if spec.posonlyargs or spec.kwonlyargs or spec.vararg or spec.kwarg:
                continue
            for args,scope in (calls.get(name) or [([], {})])[:8]:
                try:
                    missing=len(spec.args)-len(args)
                    need(0<=missing<=len(spec.defaults))
                    values=[value(x,scope) for x in args]
                    for node in spec.defaults[len(spec.defaults)-missing:]:
                        values.append(node.value if isinstance(node,ast.Constant) and
                                      type(node.value)==bool else value(node,{}))
                    settings.append(dict(zip([x.arg for x in spec.args],values)))
                except UNSUPPORTED:
                    continue
        for args in settings:
            # A fragment starts with a constructor. Prefix control is a separate premise.
            for i,s in enumerate(body):
                if not (isinstance(s,ast.Assign) and isinstance(s.value,ast.Call) and
                        ast.unparse(s.value.func).split('.')[-1] in ('QuantumRegister','ClassicalRegister','QuantumCircuit')):
                    continue
                try:
                    env=args.copy()
                    for pre in body[:i]:
                        if isinstance(pre,ast.Assign) and len(pre.targets)==1 and isinstance(pre.targets[0],ast.Name):
                            key=pre.targets[0].id
                            try:
                                env[key]=value(pre.value,env)
                            except UNSUPPORTED:
                                env.pop(key,None)
                    yield Registers(funcs).build(name,body[i:],env)
                except UNSUPPORTED:
                    pass
                break


def states(trace,j):
    output=[]
    for angle in [0,np.pi/2,np.pi]:
        v=np.zeros(1<<trace['n'],complex)
        v[0]=1
        for k,(op,q,t,line) in enumerate(trace['gates']):
            v=evolve(v,(op,q,angle if k==j else t,line))
        output.append(v)
    return np.array(output)


def smallest(trace,j):
    """Minimum support of a changing reduced state, numerically screened."""
    n=trace['n']
    if n>6:
        return 'outside search'
    v=states(trace,j)
    for size in range(1,n+1):
        for support in itertools.combinations(range(n),size):
            for word in itertools.product('xyz',repeat=size):
                w=np.array([v0.copy() for v0 in v])
                for op,i in zip(word,support):
                    w=np.array([evolve(row,(op,[i],None,0)) for row in w])
                a,b,c=np.einsum('ij,ij->i',v.conj(),w).real
                u,r=(a-c)/2,b-(a+c)/2
                swing=2*np.hypot(u,r)
                if swing>1e-8:
                    return dict(wires=list(support),pauli=''.join(word),swing=round(float(swing),11),
                                angle=round(float(np.arctan2(r,u)),11))
    return None


def shared(trace,indices):
    """Shift all selected occurrences by a common offset. Recover all Fourier modes."""
    m=len(indices)
    samples=[]
    for theta in 2*np.pi*np.arange(2*m+1)/(2*m+1):
        gates=[(op,q,t+theta if k in indices else t,line)
               for k,(op,q,t,line) in enumerate(trace['gates'])]
        samples.append(distribution(trace,gates))
    coeff=np.fft.rfft(samples,axis=0)/(2*m+1)
    return dict(indices=indices,peak_per_mode=[round(float(max(abs(c))),11) for c in coeff[1:]])


def scan(row):
    seen=set()
    out=[]
    src=row['source']
    for tr in itertools.chain(traces(src),fragments(src)):
        key=json.dumps([tr['start'],tr['gates'],tr['read']])
        if key in seen:
            continue
        seen.add(key)
        result=analyze(tr)
        groups={}
        for p in result['probes']:
            j=p['index']
            if p['source']['swing']<=1e-9:
                p['minimum_support']=smallest(tr,j)
            groups.setdefault(tr['gates'][j][-1],[]).append(j)
        result['shared']=[shared(tr,x) for x in groups.values() if len(x)>1]
        out.append(result)
    return dict(id=row['id'],experiments=out)


if __name__=='__main__':
    print(json.dumps([scan(r) for r in json.loads(Path(sys.argv[1]).read_text())],indent=2))
