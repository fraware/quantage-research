"""Exploratory follow-up after the seal. Never execute third-party source."""
import ast
import io
import json
from pathlib import Path
import re
import tokenize


def conflicts(src):
    """Match literal controlled Pauli comments on direct calls under Qiskit semantics."""
    comments = {t.start[0]:t.string for t in tokenize.generate_tokens(io.StringIO(src).readline)
                if t.type == tokenize.COMMENT}
    for node in ast.walk(ast.parse(src)):
        if not isinstance(node, ast.Expr) or not isinstance(node.value, ast.Call):
            continue
        call = node.value
        if not isinstance(call.func, ast.Attribute) or call.keywords:
            continue
        claim = re.fullmatch(r'#\s*controlled[- ](?:pauli[- ])?([xyz])(?: gate)?\s*',
                             comments.get(node.end_lineno,''),re.I)
        if not claim:
            continue
        op = call.func.attr
        if op=='cp' and len(call.args)==3 and ast.unparse(call.args[0]) in ('np.pi','math.pi'):
            op='cz'
        elif op not in ('cx','cy','cz') or len(call.args)!=2:
            continue
        expected = 'c'+claim.group(1).lower()
        if op!=expected:
            yield dict(line=node.lineno, applied=op, comment=expected)


def require(ok):
    if not ok:
        raise ValueError('outside static fragment')


def support(src):
    """Propagate an overapproximation of per-site basis support in a flat circuit."""
    env, q, output = {}, [], {}
    circuit = None
    budget = 8192
    def integer(v):
        if isinstance(v,ast.Constant) and type(v.value)==int:
            return v.value
        if isinstance(v,ast.Name):
            return env[v.id]
        require(isinstance(v,ast.BinOp) and isinstance(v.op,(ast.Add,ast.Sub)))
        return integer(v.left)+(1 if isinstance(v.op,ast.Add) else -1)*integer(v.right)
    def visit(stmts):
        nonlocal circuit, budget, bits
        for s in stmts:
            budget -= 1
            require(budget>=0)
            if isinstance(s,(ast.Import,ast.ImportFrom)):
                require(circuit is None)
                continue
            if isinstance(s,ast.For):
                require(circuit and not s.orelse and isinstance(s.target,ast.Name)
                        and s.target.id!=circuit and isinstance(s.iter,ast.Call)
                        and ast.unparse(s.iter.func)=='range' and not s.iter.keywords)
                for k in range(*map(integer,s.iter.args)):
                    env[s.target.id]=k
                    visit(s.body)
                continue
            require(isinstance(s,(ast.Expr,ast.Assign)) and isinstance(s.value,ast.Call))
            call=s.value
            if isinstance(s,ast.Assign):
                require(circuit is None and ast.unparse(call.func)=='QuantumCircuit'
                        and not call.keywords and len(s.targets)==1 and isinstance(s.targets[0],ast.Name))
                n,bits=map(integer,call.args)
                require(0<bits<=n<=256)
                circuit=s.targets[0].id
                q.extend([0]*n)
                continue
            require(circuit and isinstance(call.func,ast.Attribute)
                    and ast.unparse(call.func.value)==circuit and not call.keywords)
            op=call.func.attr
            if op=='draw':
                require(len(output)==bits)
                continue
            args=call.args
            if op in ('rz','p'):
                require(len(args)==2)
                args=args[1:]
            if op=='measure':
                i,j=map(integer,args)
                require(0<=i<len(q) and 0<=j<bits and j not in output)
                output[j]=q[i]
                continue
            sites=list(map(integer,args))
            require(len(sites)==len(set(sites)) and all(0<=i<len(q) for i in sites))
            require(len(sites)=={'rz':1,'p':1,'x':1,'h':1,'cx':2,'ccx':3}[op])
            i=sites[-1]
            if op=='h':
                q[i]=None
            elif op in ('x','cx','ccx'):
                ctrl=[q[j] for j in sites[:-1]]
                if 0 not in ctrl:
                    q[i]=None if None in ctrl or q[i] is None else 1-q[i]
    bits=0
    visit(ast.parse(src).body)
    require(bits and len(output)==bits)
    return ''.join('?' if output[i] is None else str(output[i]) for i in reversed(range(bits)))


def run():
    data=json.loads(Path(__file__).with_name('examples.json').read_text())
    rows=[]
    for r in data:
        try:
            word=support(r['source'])
        except (ValueError,TypeError,KeyError,RecursionError):
            word=None
        rows.append(dict(id=r['id'],word=word,conflicts=list(conflicts(r['source']))))
    require(rows[2]['word']=='1'*10 and len(rows[7]['conflicts'])==1)
    require(not list(conflicts(data[7]['source'].replace('Pauli-X','Pauli-Z'))))
    require(support(data[2]['source'].replace('qc.x(i)','qc.h(i)'))=='?'*10)
    return rows


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
