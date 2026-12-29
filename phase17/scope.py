"""Static bounded ideal-circuit interpreter. Candidate Python is never executed."""
import ast
from copy import deepcopy
from dataclasses import dataclass, field
import re
import numpy as np
from phase15.extract import need, value, ARITY, ANGLE, UNSUPPORTED
from phase15.contracts import SIZE, claims
from phase15.probe import evolve


def vector(x):
    return x if isinstance(x, tuple) else (x,)


@dataclass
class Register:
    n: int
    classical: int
    origin: int
    gates: list = field(default_factory=list)
    mapping: dict = field(default_factory=dict)
    calls: list = field(default_factory=list)
    measurement: int = 0

    def apply(self, op, args, line, stack):
        need(len(self.gates) < 128)
        self.calls.append([line, list(stack)])
        if op == 'barrier':
            return
        if op == 'measure_all':
            need(not args and not self.mapping)
            args = [tuple(range(self.n)), tuple(range(self.classical, self.classical+self.n))]
            self.classical += self.n
            op = 'measure'
        if op == 'measure':
            q, c = map(vector, args)
            need(len(q) == len(c) and self.classical <= 16)
            for i, j in zip(q, c):
                need(i in range(self.n) and j in range(self.classical))
                need(i not in self.mapping.values() and j not in self.mapping)
                self.mapping[j] = i
            self.measurement = self.measurement or line
            return
        need(not self.mapping)
        op = {'cnot':'cx','i':'id'}.get(op, op)
        t = args.pop(0) if op in ANGLE else None
        need(ARITY[op] == len(args))
        wires = list(map(vector, args))
        width = max(map(len, wires))
        need(all(len(w) in (1, width) for w in wires))
        for j in range(width):
            sites = [w[j % len(w)] for w in wires]
            need(len(set(sites)) == len(sites) and all(type(i)==int and i in range(self.n) for i in sites))
            self.gates.append([op, sites, t, line])


class Interpreter:
    def __init__(self, tree):
        self.functions = {f.name:f for f in tree.body if isinstance(f,ast.FunctionDef)}
        self.registers = []
        self.remaining = 800

    def expr(self, node, env, stack):
        if isinstance(node, ast.Subscript):
            seq = self.expr(node.value, env, stack)
            need(isinstance(seq, tuple))
            return seq[value(node.slice,env)]
        if not isinstance(node,ast.Call):
            return value(node, env)
        name = ast.unparse(node.func)
        if name in ('range','list','tuple','reversed'):
            return value(node, env)
        args = [self.expr(a,env,stack) for a in node.args]
        if name.split('.')[-1]=='QuantumCircuit':
            need(len(args) in (1,2) and all(type(i)==int and 0<=i<=16 for i in args))
            need(2<=args[0]<=8 and all(k.arg=='name' for k in node.keywords))
            reg = Register(args[0],args[1] if len(args)==2 else 0,node.lineno)
            self.registers.append(reg)
            return reg
        if name in self.functions:
            fn = self.functions[name]
            need(len(stack)<6 and not fn.decorator_list)
            sig = fn.args
            need(not (sig.kwonlyargs or sig.vararg or sig.kwarg or sig.posonlyargs))
            keys = [x.arg for x in sig.args]
            need(len(args)<=len(keys))
            local = dict(zip(keys,args))
            for kw in node.keywords:
                need(kw.arg in keys and kw.arg not in local)
                local[kw.arg] = self.expr(kw.value,env,stack)
            for k,default in zip(keys[len(keys)-len(sig.defaults):],sig.defaults):
                if k not in local:
                    local[k] = value(default,{})
            need(len(local)==len(keys))
            return self.block(fn.body,local,stack+(name,))[1]
        need(isinstance(node.func,ast.Attribute) and not node.keywords)
        reg = self.expr(node.func.value,env,stack)
        need(isinstance(reg,Register))
        if node.func.attr == 'reverse_bits':
            need(not args and not reg.mapping)
            reg = deepcopy(reg)
            for g in reg.gates:
                g[1] = [reg.n-1-i for i in g[1]]
            self.registers.append(reg)
            return reg
        reg.apply(node.func.attr,args,node.lineno,stack)

    def block(self, body, env, stack):
        for s in body:
            self.remaining -= 1
            need(self.remaining>0)
            if isinstance(s,(ast.FunctionDef,ast.Import,ast.ImportFrom,ast.Pass)):
                continue
            if isinstance(s,ast.For):
                need(isinstance(s.target,ast.Name) and not s.orelse)
                seq = value(s.iter,env)
                need(isinstance(seq,tuple))
                for i in seq:
                    env[s.target.id] = i
                    returned, result = self.block(s.body,env,stack)
                    if returned:
                        return True,result
            elif isinstance(s,ast.If) and ast.unparse(s.test)=="__name__ == '__main__'":
                self.block(s.body,env,stack)
            elif isinstance(s,ast.Assign):
                key, = s.targets
                need(isinstance(key,ast.Name))
                env[key.id] = self.expr(s.value,env,stack)
            elif isinstance(s,ast.Return):
                return True,self.expr(s.value,env,stack) if s.value else None
            elif isinstance(s,ast.Expr):
                self.expr(s.value,env,stack)
            else:
                raise ValueError
        return False,None


def paths(tree):
    yield 'module',tree.body,{}
    for f in tree.body:
        if not isinstance(f,ast.FunctionDef) or f.decorator_list:
            continue
        keys = [a.arg for a in f.args.args]
        if f.args.kwonlyargs or f.args.posonlyargs or f.args.vararg or f.args.kwarg:
            continue
        try:
            defaults = {k:value(d,{}) for k,d in zip(keys[len(keys)-len(f.args.defaults):],f.args.defaults)}
        except UNSUPPORTED:
            continue
        holes = [k for k in keys if k.lower() in SIZE]
        if len(holes)==1 and set(keys)<=set(holes)|defaults.keys():
            for n in range(2,9):
                yield f.name,f.body,{**defaults,holes[0]:n}
        elif len(keys)==len(defaults):
            yield f.name,f.body,defaults


def observation(reg, labels):
    state = np.zeros(2**reg.n,complex)
    state[0] = 1
    for gate in reg.gates:
        state = evolve(state,gate)
    law = {}
    for word,p in enumerate(abs(state)**2):
        if p>1e-12:
            key = ''.join(str((word>>reg.mapping[j])&1) if j in reg.mapping else '0'
                          for j in reversed(range(reg.classical)))
            law[key] = law.get(key,0.)+float(p)
    law = {k:round(p,10) for k,p in law.items()}
    fid = abs(state[0]+state[-1])**2/2
    # Bell means maximal two-site entanglement unless an explicit ket is present.
    tests = []
    for label in labels:
        kind = label['kind']
        if kind=='ghz':
            score = fid
        elif kind=='bell' and reg.n==2:
            score = 2*abs(state[0]*state[3]-state[1]*state[2])
        elif kind=='ket' and len(label['words'][0])==reg.n:
            a,b = [int(x,2) for x in label['words']]
            phase = {'+':1,'-':-1,'+i':1j,'-i':-1j,'+j':1j,'-j':-1j}[label['phase']]
            score = abs(state[a]+phase.conjugate()*state[b])**2/2
        else:
            continue
        tests.append(dict(**label,score=round(float(score),10)))
    return dict(n=reg.n, origin=reg.origin, gates=reg.gates, calls=reg.calls,
                classical=reg.classical, mapping=sorted(reg.mapping.items()), stage=reg.measurement,
                law=law, tests=tests, conflict=any(t['score']<1-1e-8 for t in tests))


def analyze(src):
    tree = ast.parse(src)
    labels = [x for x in claims(src) if x['kind'] in ('ket','ghz','bell')]
    output = []
    for scope, body, params in paths(tree):
        engine = Interpreter(tree)
        stop = 'end'
        env = dict(params)
        for stmt in body:
            try:
                if engine.block([stmt],env,(scope,))[0]:
                    stop = 'return'
                    break
            except UNSUPPORTED:
                stop = stmt.lineno
                break
        for reg in engine.registers:
            if len(reg.mapping)!=reg.n:
                continue
            start = max([r.origin for r in engine.registers if r.origin<reg.origin] or [0])
            linked = [x for x in labels if start<x['line']<=reg.measurement and
                      (scope=='module' or x['line']>=body[0].lineno-4)]
            output.append(dict(scope=scope, bindings=params, stop=stop, **observation(reg,linked)))
    return output


def repair(src, rows):
    """Search one-line edits, rerunning every recovered path with identical register map."""
    if not any(r['conflict'] for r in rows):
        return None
    lines = src.splitlines(True)
    edits = {'h':['x','id'], 'x':['h','id'], 'z':['id'], 'cx':['cz','swap'], 'cz':['cx']}
    for i in sorted({g[3] for r in rows if r['conflict'] for g in r['gates']} | {r['origin'] for r in rows if r['conflict']}):
        line = lines[i-1]
        match = re.match(r'^(\s*)(\w+)\.(\w+)\(([^()]*)\)\s*(?:#.*)?$',line)
        setup = re.match(r'^(\s*)(\w+)\s*=\s*(?:qiskit\.)?QuantumCircuit\(',line)
        if not match and not setup:
            continue
        indent,name,op,terms = match.groups() if match else (*setup.groups(),'init','')
        candidates = [line.replace('.'+op+'(','.'+alt+'(',1) for alt in edits.get(op,[])]
        if op in ('cx','cz') and terms.count(',')==1:
            a,b = terms.split(',')
            candidates += [line.replace(terms,b.strip()+', '+a.strip()),indent+name+'.h('+a+')\n'+line]
        if setup:
            candidates += [line+indent+name+'.h(0)\n']
        for new in candidates:
            try:
                after = analyze(''.join(lines[:i-1]+[new]+lines[i:]))
            except (SyntaxError,*UNSUPPORTED):
                continue
            keys = ('scope','bindings','n','classical','mapping')
            if len(after)==len(rows) and all(all(a[k]==b[k] for k in keys) and
                    [x['kind'] for x in a['tests']]==[x['kind'] for x in b['tests']]
                    and not b['conflict'] and (a['conflict'] or a['law']==b['law'])
                    for a,b in zip(rows,after)):
                return dict(line=i,replacement=new,after=after)


def scan(row):
    try:
        rows = analyze(row['source'])
        return dict(id=row['id'],paths=rows,repair=repair(row['source'],rows))
    except (SyntaxError,*UNSUPPORTED) as exc:
        return dict(id=row['id'],paths=[],error=type(exc).__name__)
