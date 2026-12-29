"""Exploratory extraction of ideal preparation claims. Inputs are never executed."""
import ast
import itertools
import json
from pathlib import Path
import re
import sys
import numpy as np
from phase15.extend import Registers,fragments
from phase15.extract import traces,value,UNSUPPORTED,need
from phase15.probe import evolve,probabilities

CONSTRUCT={'QuantumCircuit','QuantumRegister','ClassicalRegister'}
SIZE={'n','num','num_qubits','n_qubits','numqubits','nqubits','qubits','size','nq','number_of_qubits'}


def claims(source):
    for line,text in enumerate(source.splitlines(),1):
        # A comment, docstring, label or identifier is a candidate for review.
        normalized=text.lower().replace('⟩','>').replace('−','-').replace('⟨','<')
        ket=re.search(r'\|([01]{1,8})\s*>\s*([+-])\s*([ij]?)\s*\|([01]{1,8})\s*>',normalized)
        if ket and len(ket[1])==len(ket[4]) and ket[1]!=ket[4]:
            yield dict(line=line,kind='ket',words=[ket[1],ket[4]],phase=ket[2]+ket[3])
        for kind,pattern in [('ghz',r'(?<![a-z])ghz(?![a-z])'),('bell',r'(?<![a-z])bell(?![a-z])'),
                             ('entangled',r'entangl(?:ed|ement|e)(?![a-z])'),
                             ('product',r'separable|product state'),('superposition',r'superposition')]:
            if re.search(pattern,normalized):
                yield dict(line=line,kind=kind)


def contexts(tree):
    yield 'module',tree.body,{}
    for f in ast.walk(tree):
        if not isinstance(f,ast.FunctionDef):
            continue
        spec=f.args
        if spec.posonlyargs or spec.vararg or spec.kwarg or spec.kwonlyargs:
            continue
        env={}
        for arg,node in zip(spec.args,[None]*(len(spec.args)-len(spec.defaults))+spec.defaults,strict=True):
            try:
                if node is None:
                    raise ValueError
                env[arg.arg]=value(node,{})
            except UNSUPPORTED:
                if arg.arg.lower() in SIZE:
                    env[arg.arg]=3
        yield f.name,f.body,env


def segments(src):
    tree=ast.parse(src)
    functions={s.name:s for s in tree.body if isinstance(s,ast.FunctionDef)}
    for scope,body,params in contexts(tree):
        for i,s in enumerate(body):
            if not (isinstance(s,ast.Assign) and isinstance(s.value,ast.Call)
                    and ast.unparse(s.value.func).split('.')[-1]=='QuantumCircuit'):
                continue
            try:
                target,=s.targets
                need(isinstance(target,ast.Name))
                name=target.id
                env=params.copy()
                registers=[]
                for prev in body[:i]:
                    if isinstance(prev,ast.Assign) and len(prev.targets)==1 and isinstance(prev.targets[0],ast.Name):
                        key=prev.targets[0].id
                        if isinstance(prev.value,ast.Call) and ast.unparse(prev.value.func).split('.')[-1] in CONSTRUCT-{'QuantumCircuit'}:
                            registers.append(prev)
                        try:
                            env[key]=value(prev.value,env)
                        except UNSUPPORTED:
                            env.pop(key,None)
                runner=Registers(functions)
                runner.block(registers+[s],env)
                end=s.lineno
                for stmt in body[i+1:]:
                    call=getattr(stmt,'value',None)
                    if isinstance(call,ast.Call):
                        fn=ast.unparse(call.func)
                        if fn in {name+'.measure',name+'.measure_all',name+'.draw',name+'.save_statevector',
                                  'print','transpile','display','plot_histogram'}:
                            break
                    if isinstance(stmt,ast.Return):
                        break
                    if isinstance(stmt,(ast.Import,ast.ImportFrom)):
                        continue
                    if isinstance(stmt,ast.Expr) and isinstance(call,ast.Call) and isinstance(call.func,ast.Attribute):
                        if ast.unparse(call.func.value)!=name and name not in {ast.unparse(v) for v in call.args}:
                            break
                    runner.block([stmt],env)
                    end=stmt.end_lineno
                    if runner.read:
                        break
                need(runner.gates and len(runner.gates)<=128)
                yield dict(scope=scope,args=params,start=s.lineno,end=end,n=runner.n,
                           gates=runner.gates,read=list(range(runner.n)),conditional=True)
            except UNSUPPORTED:
                continue


def vector(tr):
    v=np.zeros(1<<tr['n'],complex)
    v[0]=1
    for g in tr['gates']:
        v=evolve(v,g)
    return v


def purity(v,site):
    a=v.reshape(-1,2,1<<site).transpose(1,0,2).reshape(2,-1)
    return float(np.sum(abs(a@a.conj().T)**2))


def pauli(v,ops):
    w=v
    for i,op in ops:
        w=evolve(w,(op,[i],None,0))
    return float(np.vdot(v,w).real)


def witness(v,target,n):
    for k in range(1,n+1):
        for sites in itertools.combinations(range(n),k):
            for word in itertools.product('zxy',repeat=k):
                ops=list(zip(sites,word))
                actual,ideal=pauli(v,ops),pauli(target,ops)
                if abs(actual-ideal)>1e-8:
                    return dict(ops=ops,actual=round(actual,11),ideal=round(ideal,11))
    return None


def inspect(tr,labels):
    n=tr['n']
    v=vector(tr)
    pure=[purity(v,i) for i in range(n)]
    product=all(x>1-1e-9 for x in pure)
    law=probabilities(abs(v)**2)
    result=[]
    for info in labels:
        kind=info['kind']
        outcome=dict(info,verdict='review')
        if kind=='ket':
            if len(info['words'][0])!=n:
                continue
            target=np.zeros_like(v)
            i,j=[int(s,2) for s in info['words']]
            target[i]=1
            target[j]=(-1 if info['phase'][0]=='-' else 1)*(1j if len(info['phase'])>1 else 1)
            target/=np.sqrt(2)
            fidelity=abs(np.vdot(v,target))**2
            outcome.update(fidelity=round(float(fidelity),11))
            if fidelity<1-1e-8 and n<=6:
                outcome.update(verdict='conflict',witness=witness(v,target,n))
            elif fidelity>1-1e-10:
                outcome.update(verdict='compatible')
        elif kind in ('bell','ghz','entangled'):
            if n>1 and product:
                outcome.update(verdict='conflict')
            elif kind=='bell' and n==2 and max(pure)<.5+1e-9:
                outcome.update(verdict='compatible')
            elif kind=='ghz' and n>=2 and law=={'0'*n:.5,'1'*n:.5}:
                outcome.update(verdict='compatible')
            elif kind=='entangled' and min(pure)<1-1e-8:
                outcome.update(verdict='compatible')
        elif kind=='product':
            outcome.update(verdict='compatible' if product else 'conflict')
        elif kind=='superposition':
            outcome.update(verdict='compatible' if len(law)>1 else 'conflict')
        result.append(outcome)
    return dict(trace=tr,law=law,purities=[round(x,11) for x in pure],claims=result)


def scan(row):
    src=row['source']
    out=dict(id=row['id'],experiments=[])
    try:
        labels=list(claims(src))
        seen=set()
        for tr in itertools.chain(traces(src),fragments(src),segments(src)):
            key=json.dumps([tr['start'],tr['gates'],tr['n']])
            if key in seen:
                continue
            seen.add(key)
            out['experiments'].append(inspect(tr,labels))
    except SyntaxError:
        out['abstention']='syntax'
    return out


if __name__=='__main__':
    print(json.dumps([scan(r) for r in json.loads(Path(sys.argv[1]).read_text())],indent=2))
