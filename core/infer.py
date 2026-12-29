"""Generate bounded mathematical questions and bind each to an execution prefix."""
import ast
import re
from phase15.contracts import claims
from phase15.extract import UNSUPPORTED
from phase16.timeline import comments
from phase17.scope import analyze
from core.states import states, law, kind, product_probe, overlap, norm


def label(text):
    """Names alone, questions, negations and capability statements never bind."""
    if re.search(r'\b(?:not|never|avoid|without|might|could|can|may|possibly|undo|remove|no|if|unless)\b|\?', text,re.I):
        return None
    if re.search(r'\bGHZ\b',text,re.I):
        return 'GHZ candidate'
    if re.search(r'\bBell[ -](?:state|pair|circuit)\b',text,re.I):
        return 'Bell candidate'
    if re.search(r'\b(?:generat\w*|produc\w*|creat\w*|prepar\w*|return\w*)\b.{0,55}\b(?:entangled|entanglement)\b',text,re.I):
        return 'nonproduct'
    return None


def ket_check(spec,v):
    if 1<<len(spec['words'][0])!=len(v) or spec['phase'] not in ('+','-'):
        return None
    a,b = [int(x,2) for x in spec['words']]
    target = [0]*len(v)
    target[a],target[b] = 1,1 if spec['phase']=='+' else -1
    return str(overlap(v,target))


def stage_questions(src,tree,path,history):
    """Only attach a comment to the next unique direct gate in the same function."""
    functions = [f for f in tree.body if isinstance(f,ast.FunctionDef)]
    for spec in claims(src):
        pos = spec['line']
        if spec['kind']!='ket' or not src.splitlines()[pos-1].lstrip().startswith('#'):
            continue
        owners = [f for f in functions if f.lineno<pos<=f.end_lineno]
        if len(owners)!=1:
            continue
        fn, = owners
        stmt = next((s for s in fn.body if s.lineno>pos),None)
        if not isinstance(stmt,ast.Expr) or not isinstance(stmt.value,ast.Call):
            continue
        indices = [i+1 for i,g in enumerate(path['gates']) if g[3]==stmt.lineno]
        frames = [s for j,s in path['calls'] if j==stmt.lineno and s[-1]==fn.name]
        if len(indices)!=1 or len(frames)!=1:
            continue
        stop, = indices
        fidelity = ket_check(spec,history[stop])
        if fidelity is not None:
            yield dict(line=pos, gate=stmt.lineno, stack=frames[0], prefix=stop,
                       fidelity=fidelity, final=ket_check(spec,history[-1]),words=spec['words'],phase=spec['phase'])


def binding(src,tree,p,context):
    """Attach documentation to its own unique constructor, never to a sibling."""
    origin = p['origin']
    owner = next((f for f in tree.body if isinstance(f,ast.FunctionDef)
                  and f.lineno<=origin<=f.end_lineno),None)
    node = owner or tree
    calls = [c for c in ast.walk(node) if isinstance(c,ast.Call)
             and ast.unparse(c.func).split('.')[-1]=='QuantumCircuit']
    if len(calls)!=1 or owner and owner.name!=p['scope']:
        return []
    evidence = []
    doc = ast.get_docstring(node,clean=False)
    if doc:
        evidence.append(('docstring',node.body[0].lineno,doc))
    for j,t in comments(src).items():
        if origin-2<=j<origin and src.splitlines()[j-1].lstrip().startswith('#'):
            evidence.append(('preceding comment',j,t))
    if owner and sum(isinstance(c,ast.Call) and ast.unparse(c.func).split('.')[-1]=='QuantumCircuit'
                     for c in ast.walk(tree))==1:
        # A document-wide family is a hypothesis only if one constructor exists.
        module_doc = ast.get_docstring(tree,clean=False)
        if module_doc:
            for i,line in enumerate(module_doc.splitlines(),tree.body[0].lineno):
                if re.search(r'builds? (?:a |an )?(GHZ|Bell)',line,re.I):
                    evidence.append(('module summary',i,line))
        for kw in ast.walk(tree):
            if (isinstance(kw,ast.keyword) and kw.arg=='description'
                and isinstance(kw.value,ast.Constant) and isinstance(kw.value.value,str)):
                evidence.append(('description',kw.lineno,kw.value.value))
    if owner:
        for i,line in enumerate(context.splitlines(),1):
            if re.match(r'^\s*'+re.escape(owner.name)+r'\s*[:(]',line):
                evidence.append(('context',i,line))
    return [dict(source=s,line=i,text=t.strip(),predicate=label(t))
            for s,i,t in evidence if label(t) and
            (label(t)!='nonproduct' or s in ('docstring','context'))]


def assess(p,src,tree,context):
    history = list(states(p['n'],p['gates']))
    v = history[-1]
    result = {k:p[k] for k in ('scope','origin','stage','bindings','n','stop','mapping','classical','gates')}
    result.update(state=kind(v),readout=law(v,p['mapping'],p['classical']),
                  stages=list(stage_questions(src,tree,p,history)),tests=[])
    if p['stop'] not in ('return','end'):
        result['limit'] = 'unresolved suffix'
    for ref in binding(src,tree,p,context):
        pred = ref['predicate']
        if pred=='nonproduct':
            status = 'contradiction' if result['state']=='product' else 'compatible'
        elif pred=='GHZ candidate':
            exact = v[0]==v[-1] and 2*v[0]**2==norm(v)
            status = 'compatible' if exact else 'review convention'
        else:
            exact = len(v)==4 and 2*abs(v[0]*v[3]-v[1]*v[2])==norm(v)
            status = 'compatible' if exact else 'review convention'
        result['tests'].append(dict(**ref,status=status))
        if status=='contradiction':
            result['probe'] = product_probe(v)
    return result


def trajectories(src,context=''):
    tree = ast.parse(src)
    rows = []
    for path in analyze(src):
        try:
            rows.append(assess(path,src,tree,context))
        except UNSUPPORTED as exc:
            rows.append(dict(scope=path['scope'],origin=path['origin'],n=path['n'],
                             unsupported=type(exc).__name__))
    return rows


def phase_question(p):
    """Construct two ideal states fitting a common binary endpoint distribution."""
    if 'unsupported' in p:
        return None
    bits = ['0']*p['classical']
    for c,q in p['mapping']:
        bits[-1-c]='1'
    if p['readout']!={'0'*len(bits):'1/2',''.join(bits):'1/2'}:
        return None
    return dict(observed='endpoint populations only',alternatives=['GHZ+','GHZ-'],
                distinguish='X on every site, take product',expected=[1,-1],
                limitation='separates these two hypotheses only')
