"""Post-review interprocedural check of local ket assertions on aliased registers."""
import ast
import json
from pathlib import Path
import re
import numpy as np
from phase15.contracts import vector
from phase15.extract import need
from phase16.timeline import comments


class Execution:
    """Straight-line receiver calls, scalar conditionals and a shared circuit object."""
    def __init__(self,src,cls):
        self.methods={f.name:f for f in cls.body if isinstance(f,ast.FunctionDef)}
        self.notes=comments(src)
        self.records=[]
        self.remaining=256

    def expr(self,e,env):
        if isinstance(e,ast.Name):
            return env[e.id]
        if isinstance(e,ast.Constant):
            return e.value
        if isinstance(e,ast.Compare):
            need(len(e.ops)==1 and isinstance(e.ops[0],ast.Eq))
            return self.expr(e.left,env)==self.expr(e.comparators[0],env)
        need(isinstance(e,ast.Call) and not e.keywords)
        args=[self.expr(a,env) for a in e.args]
        if ast.unparse(e.func)=='QuantumCircuit':
            n,m=args
            need(1<=n<=8 and n==m)
            return dict(n=n,origin=e.lineno,gates=[])
        need(isinstance(e.func,ast.Attribute))
        obj=self.expr(e.func.value,env)
        op=e.func.attr
        if obj is self:
            return self.invoke(op,args)
        need(len(args)=={'x':1,'z':1,'h':1,'cx':2}[op] and len(set(args))==len(args)
             and all(0<=q<obj['n'] for q in args))
        obj['gates'].append([op,args,None,e.lineno])
        return None

    def invoke(self,name,args):
        func=self.methods[name]
        env=dict(zip([a.arg for a in func.args.args],[self,*args],strict=True))
        def block(stmts):
            for s in stmts:
                self.remaining-=1
                need(self.remaining>=0)
                if isinstance(s,ast.If):
                    returned=block(s.body if self.expr(s.test,env) else s.orelse)
                    if returned is not None:
                        return returned
                    continue
                if isinstance(s,ast.Return):
                    return self.expr(s.value,env)
                if isinstance(s,ast.Assign):
                    target,=s.targets
                    env[target.id]=self.expr(s.value,env)
                elif isinstance(s,ast.Expr):
                    self.expr(s.value,env)
                else:
                    need(isinstance(s,ast.Pass))
                match=re.search(r'\|([01+-])>',self.notes.get(s.lineno,''))
                if match:
                    objects=[x for x in env.values() if isinstance(x,dict) and 'gates' in x]
                    obj,=objects
                    site=None if isinstance(s,ast.Pass) else self.expr(s.value.args[0],env)
                    self.records.append(dict(line=s.lineno,method=name,site=site,
                        target=match[1],origin=obj['origin'],n=obj['n'],gates=list(obj['gates'])))
            return None
        return block(func.body)


def analyze(src,entry,choices,pass_site):
    cls,=[x for x in ast.parse(src).body if isinstance(x,ast.ClassDef)]
    results=[]
    for choice in choices:
        exe=Execution(src,cls)
        # Truncate the driver just before the external measurement call.
        method=exe.methods[entry]
        full=method.body
        method.body=full[:next(i for i,s in enumerate(full)
            if isinstance(s,ast.Assign) and isinstance(s.value,ast.Call) and
            ast.unparse(s.value.func)=='self.measure')]
        try:
            exe.invoke(entry,[choice])
        finally:
            method.body=full
        record,=exe.records
        need(record['target']==choice)
        q=record['site'] if record['site'] is not None else pass_site
        v=vector(record)
        a=v.reshape(-1,2,1<<q).transpose(1,0,2).reshape(2,-1)
        rho=a@a.conj().T
        ket=np.array({'0':[1,0],'1':[0,1],'+':[1,1],'-':[1,-1]}[choice])
        fidelity=np.vdot(ket,rho@ket).real/np.vdot(ket,ket)
        results.append(dict(**record,wire=q,purity=round(float(np.trace(rho@rho).real),12),
                            fidelity=round(float(fidelity),12)))
    return results


def run():
    data=json.loads(Path(__file__).with_name('eligible.json').read_text())
    row,=[r for r in data if r['id']=='G29']
    src=row['source']
    form='        if state == '
    altered=src.replace(form,'        circuit.cx(0, 1)\n        circuit.h(0)\n'+form,1)
    results={}
    for name,text,target in [('original',src,.5),('local_only',altered,1.)]:
        records=analyze(text,'run_data_exchange','01+-',0)
        need(all(r['purity']==r['fidelity']==target for r in records))
        results[name]=records
    return results


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
