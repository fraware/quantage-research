"""Static Clifford preparation audit on bounded Qiskit functions.

A successful parse assumes standard gates on zero-initialized registers
and the indicated example parameter bindings. No execution of source.
Binary Pauli supports are enough for vanishing tests and error flips.
"""
import ast
from itertools import product
import json
from pathlib import Path
import sys
from phase11.interpreter import Trace, WIDTHS, ERRORS, arguments, check


class Circuit(Trace):
    def __init__(self,n):
        super().__init__()
        self.n=n
        self.register=None
        self.gates=[]
        self.measured=False

    def trace_block(self,body,env):
        for s in body:
            self.tick()
            if isinstance(s,(ast.Import,ast.ImportFrom,ast.Pass)):
                continue
            if isinstance(s,ast.For) and not s.orelse and isinstance(s.target,ast.Name):
                for i in self.expr(s.iter,env):
                    env[s.target.id]=i
                    check(not self.trace_block(s.body,env))
            elif isinstance(s,ast.If):
                if self.trace_block(s.body if self.expr(s.test,env) else s.orelse,env):
                    return True
            elif isinstance(s,ast.Assign) and len(s.targets)==1 and isinstance(s.targets[0],ast.Name):
                key=s.targets[0].id
                check(key!=self.register)
                if isinstance(s.value,ast.Call) and ast.unparse(s.value.func).split(".")[-1]=="QuantumCircuit":
                    check(self.register is None and 1<=len(s.value.args)<=2)
                    check(self.expr(s.value.args[0],env)==self.n)
                    self.register=key
                else:
                    env[key]=self.expr(s.value,env)
            elif isinstance(s,ast.Return):
                check(isinstance(s.value,ast.Name) and self.register==s.value.id)
                return True
            elif isinstance(s,ast.Expr) and isinstance(s.value,ast.Constant):
                continue
            elif isinstance(s,ast.Expr) and isinstance(s.value,ast.Call):
                e=s.value
                check(isinstance(e.func,ast.Attribute) and ast.unparse(e.func.value)==self.register)
                g=e.func.attr
                if g=="barrier":
                    continue
                if g in ("measure","measure_all"):
                    self.measured=True
                    continue
                check(not self.measured and not e.keywords)
                args=[self.expr(a,env) for a in e.args]
                if g in ("h","x","y","z","s","sdg","id"):
                    v,=args
                    rows=[(i,) for i in (v if isinstance(v,(list,tuple,range)) else [v])]
                else:
                    check(g in ("cx","cnot","cz","swap") and len(args)==2)
                    rows=[tuple(args)]
                for row in rows:
                    check(all(type(i)==int and 0<=i<self.n for i in row) and len(set(row))==len(row))
                    self.gates.append((g,*row))
                    check(len(self.gates)<=128)
            else:
                raise ValueError("unsupported operation")
        return False


def backward(gate,x,z):
    g,i,*rest=gate
    a=1<<i
    b=1<<rest[0] if rest else 0
    if g=="h":
        if bool(x&a)!=bool(z&a):
            x^=a
            z^=a
    elif g in ("s","sdg") and x&a:
        z^=a
    elif g in ("cx","cnot"):
        if x&a:
            x^=b
        if z&b:
            z^=a
    elif g=="cz":
        if x&a:
            z^=b
        if x&b:
            z^=a
    elif g=="swap":
        if bool(x&a)!=bool(x&b):
            x^=a|b
        if bool(z&a)!=bool(z&b):
            z^=a|b
    return x,z


def visible(gates,x,z):
    """Absolute moment and locations where an inserted Z error reverses it."""
    flips=[]
    for j in reversed(range(len(gates))):
        if x:
            flips.append([j,(x&-x).bit_length()-1])
        x,z=backward(gates[j],x,z)
    return x==0,flips


def audit(n,gates):
    check(2<=n<=9 and gates)
    nonzero=[z for z in range(1,1<<n) if visible(gates,0,z)[0]]
    pure=[]
    witness=None
    for i in range(n):
        a=1<<i
        if any(visible(gates,x,z)[0] for x,z in [(a,0),(0,a),(a,a)]):
            pure.append(i)
    # Search by increasing support for a non-Z stabilizer. Insert the
    # phase flip immediately before computational readout.
    for weight in range(1,n+1):
        for x,z in product(range(1,1<<n),range(1<<n)):
            if (x|z).bit_count()!=weight:
                continue
            ok,_=visible(gates,x,z)
            if ok:
                witness=dict(x=x,z=z,flip=(x&-x).bit_length()-1,weight=weight)
                break
        if witness:
            break
    return dict(nonzero_Z=nonzero,pure_sites=pure,product_state=len(pure)==n,
                uniform_under_pauli_noise=not nonzero,phase_probe=witness)


def diagnose(c):
    n=c["n"]
    cases=[]
    for fn in ast.walk(ast.parse(c["source"])):
        if not isinstance(fn,ast.FunctionDef) or not 2<=n<=9:
            continue
        env={k:n for k in arguments(fn) if k.lower() in WIDTHS|{"numbits","length","width"}}
        flags=[k for k in arguments(fn) if k.lower() in ("entangle","measure","entangled","with_measurements")]
        for values in product([True,False],repeat=len(flags)):
            binding={**env,**dict(zip(flags,values))}
            trace=Circuit(n)
            try:
                check(trace.trace_block(fn.body,binding.copy()))
                result=audit(n,trace.gates)
            except ERRORS:
                continue
            cases.append(dict(function=fn.name,bindings=binding,gates=trace.gates,
                              measurement_present=trace.measured,**result))
    return dict(id=c["id"],cases=cases)


if __name__=="__main__":
    print(json.dumps([diagnose(c) for c in json.loads(Path(sys.argv[1]).read_text())],indent=2))
