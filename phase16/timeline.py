"""Recover bounded, ideal, straight-line prefixes with explicit checkpoints."""
import ast
import io
import math
import re
import tokenize
from copy import deepcopy

from phase15.contracts import contexts
from phase15.extend import Registers
from phase15.extract import UNSUPPORTED, value, need


class Circuit(Registers):
    def call(self,call,env):
        if isinstance(call.func,ast.Attribute) and ast.unparse(call.func.value)==self.receiver:
            op=call.func.attr
            if op in ('cnot','i','phase','cphase'):
                call.func.attr={'cnot':'cx','i':'id','phase':'p','cphase':'cp'}[op]
            if op=='cry':
                need(not call.keywords)
                t,c,q=[value(x,env) for x in call.args]
                need(0<=c<self.n and 0<=q<self.n and c!=q)
                for gate,sites,angle in [('ry',[q],t/2),('cx',[c,q],None),
                                         ('ry',[q],-t/2),('cx',[c,q],None)]:
                    self.gates.append([gate,sites,angle,call.lineno])
                return
        super().call(call,env)


def expressions(node,env):
    """Fold supported numeric subexpressions, avoiding evaluation of external code."""
    class Fold(ast.NodeTransformer):
        def visit_Call(self,call):
            self.generic_visit(call)
            name=ast.unparse(call.func)
            if isinstance(call.func,ast.Attribute) and call.func.attr=='lower' and not call.args and not call.keywords:
                try:
                    v=value(call.func.value,env)
                    if isinstance(v,str):
                        return ast.copy_location(ast.Constant(v.lower()),call)
                except UNSUPPORTED:
                    pass
            funcs={'sqrt':math.sqrt,'acos':math.acos,'arccos':math.acos,
                   'asin':math.asin,'arcsin':math.asin}
            if name.split('.')[-1] in funcs and not call.keywords and len(call.args)==1:
                try:
                    return ast.copy_location(ast.Constant(funcs[name.split('.')[-1]](
                        value(call.args[0],env))),call)
                except UNSUPPORTED:
                    pass
            return call

        def visit_BinOp(self,b):
            self.generic_visit(b)
            if isinstance(b.op,ast.Mod):
                try:
                    a,c=value(b.left,env),value(b.right,env)
                    need(type(a)==type(c)==int)
                    return ast.copy_location(ast.Constant(a%c),b)
                except UNSUPPORTED:
                    pass
            return b
    return Fold().visit(deepcopy(node))


def comments(src):
    lines={}
    for token in tokenize.generate_tokens(io.StringIO(src).readline):
        if token.type==tokenize.COMMENT:
            lines[token.start[0]]=token.string[1:].strip()
    for node in ast.walk(ast.parse(src)):
        if isinstance(node,ast.Expr) and isinstance(node.value,ast.Constant) and type(node.value.value)==str:
            for i,line in enumerate(node.value.value.splitlines(),node.lineno):
                lines.setdefault(i,line.strip())
    return lines


def setup(body,idx,params):
    env=params.copy()
    regs=[]
    for s in body[:idx]:
        if not (isinstance(s,ast.Assign) and len(s.targets)==1 and isinstance(s.targets[0],ast.Name)):
            continue
        key=s.targets[0].id
        if isinstance(s.value,ast.Call) and ast.unparse(s.value.func).split('.')[-1] in (
                'QuantumRegister','ClassicalRegister'):
            regs.append(s)
        try:
            env[key]=value(expressions(s.value,env),env)
        except UNSUPPORTED:
            env.pop(key,None)
    return env,regs


def detailed(src):
    tree=ast.parse(src)
    if len(src)>20000:
        return
    funcs={f.name:f for f in tree.body if isinstance(f,ast.FunctionDef)}
    scopes=list(contexts(tree))
    for node in ast.walk(tree):
        if isinstance(node,ast.If) and '__name__' in ast.unparse(node.test):
            scopes.append(('main-block',node.body,{}))
    for scope,body,params in scopes:
        for i,s in enumerate(body):
            if not (isinstance(s,ast.Assign) and isinstance(s.value,ast.Call)
                    and ast.unparse(s.value.func).split('.')[-1]=='QuantumCircuit'):
                continue
            try:
                env,regs=setup(body,i,params)
                sim=Circuit(funcs)
                sim.block(regs+[s],env)
                recv=sim.receiver
                need(recv is not None)
                groups=[]
                boundary='end'
                for step in body[i+1:]:
                    call=getattr(step,'value',None)
                    if isinstance(call,ast.Call):
                        name=ast.unparse(call.func)
                        if name in (recv+'.measure',recv+'.measure_all',recv+'.draw',recv+'.save_statevector',
                                    'print','display','transpile','execute','Statevector.from_instruction'):
                            boundary=name
                            break
                    if isinstance(step,(ast.Return,ast.FunctionDef,ast.ClassDef,ast.Import,ast.ImportFrom)):
                        boundary=type(step).__name__
                        break
                    old=len(sim.gates)
                    try:
                        sim.block([expressions(step,env)],env)
                        need(not sim.read and len(sim.gates)<=128)
                    except UNSUPPORTED:
                        del sim.gates[old:]
                        boundary='unresolved'
                        break
                    if old<len(sim.gates):
                        groups.append([step.lineno,step.end_lineno,old,len(sim.gates)])
                if not groups:
                    continue
                names={k:list(range(sim.n)) if k not in env else list(env[k]) for k,(kind,_) in sim.registers.items()
                       if kind=='QuantumRegister' and k in env}
                yield dict(scope=scope,bindings=params,receiver=recv,start=s.lineno,
                           first=body[0].lineno,groups=groups,gates=sim.gates,n=sim.n,
                           registers=names or {recv:list(range(sim.n))},boundary=boundary)
            except UNSUPPORTED:
                continue


PREDICATES={'w':r'\bw[ -]?state\b','ghz':r'\bghz\b','bell':r'\bbell\b',
            'entangled':r'\bentangl(?:ing|ed|ement|e|es)\b',
            'superposition':r'\bsuperposition\b'}


def targets(src,tr):
    """Bind forward preparation comments to a block or inline postcondition."""
    notes=comments(src)
    lines=src.splitlines()
    groups=tr['groups']
    start=tr['start']
    for pos,label in sorted(notes.items()):
        if not max(1,start-6,tr['first']-4)<=pos<=groups[-1][1]:
            continue
        if pos<start and any('QuantumCircuit(' in x or '.measure' in x for x in lines[pos:start-1]):
            continue
        text=label.lower()
        if re.search(r'\b(not|no|without|unentangled|avoid|destroy|undo|reverse)\b',text):
            continue
        kinds=[kind for kind,pattern in PREDICATES.items() if re.search(pattern,text)]
        ket=re.search(r'\|([01]+)\s*[>⟩]\s*([+-])\s*([ij]?)\s*\|([01]+)\s*[>⟩]',text)
        if ket and len(ket[1])==len(ket[4])==tr['n'] and ket[1]!=ket[4]:
            kinds=['ket']
        if not kinds:
            continue
        idx=next((k for k,g in enumerate(groups) if pos<=g[1]),None)
        if idx is None:
            continue
        # Skip text from unselected branches of a compound statement.
        lo,hi,left,right=groups[idx]
        active=[g[-1] for g in tr['gates'][left:right]]
        if lo<=pos<=hi:
            if not any(j>=pos for j in active):
                continue
            if any(re.match(r'\s*(else:|elif )',line) for line in lines[pos:min(j for j in active if j>=pos)-1]):
                continue
        inline=groups[idx][0]<=pos and bool(lines[pos-1].split('#')[0].strip())
        last=idx
        if not inline:
            for k in range(idx+1,len(groups)):
                intervening=[notes[j].lower() for j in range(groups[k-1][1]+1,groups[k][0]) if j in notes]
                if any(re.search(r'\b(encod\w*|decod\w*|oracle|teleport\w*|measur\w*|noise|barrier|verification|detect\w*|readout|send\w*)\b',x)
                       for x in intervening):
                    break
                if pos>=start and intervening and not any(w in kinds for w in ('ghz','bell','ket','w')):
                    break
                if any('.barrier(' in x for x in lines[groups[k-1][1]:groups[k][0]-1]):
                    break
                last=k
        for kind in kinds:
            if kind=='bell' and tr['n']!=2:
                continue
            if tr['n']<2 and kind in ('ghz','w','entangled'):
                continue
            spec=dict(line=pos,text=label,kind=kind,end=groups[last][1],count=groups[last][3],
                      anchor=groups[idx][0],inline=inline)
            if kind=='ket':
                spec.update(words=[ket[1],ket[4]],phase=ket[2]+ket[3])
            pair=re.search(r'qubits?\s*(\d+)\s*(?:and|,|&)\s*(\d+)',text)
            if pair and kind in ('entangled','bell'):
                wires=list(map(int,pair.groups()))
                if len(set(wires))==2 and max(wires)<tr['n']:
                    spec['pair']=wires
            yield spec
