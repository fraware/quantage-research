"""Exploratory static questions, following review of A02 and A08.

No interpreter, no imports from candidate code, no defect verdicts.
A registration is a local syntactic claim under standard Aer semantics.
"""
import ast
import json
from pathlib import Path
import sys

ONE = set("id h x y z s sdg t tdg rx ry rz p sx u u1 u2 u3".split())
TWO = set("cx cy cz swap iswap ecr rxx rzz ryy cp crz".split())


def name(call):
    return ast.unparse(call.func).split(".")[-1]


def resolve(expr, bindings):
    return bindings.get(expr.id,expr) if isinstance(expr,ast.Name) else expr


def error_size(expr,bindings):
    obj = resolve(expr,bindings)
    if not isinstance(obj,ast.Call):
        return None
    if name(obj)=="depolarizing_error" and len(obj.args)==2:
        n = resolve(obj.args[1],bindings)
        if isinstance(n,ast.Constant) and type(n.value)==int and n.value>0:
            return n.value
    if name(obj) in {"amplitude_damping_error","phase_damping_error","thermal_relaxation_error"}:
        return 1
    return None


def inspect(case):
    try:
        tree = ast.parse(case["source"])
    except (SyntaxError, RecursionError):
        return dict(id=case["id"],questions=[],checks=[],parse=False)
    checks, questions = [], []
    for scope in ast.walk(tree):
        body = getattr(scope,"body",None)
        if not isinstance(body,list):
            continue
        bindings = {}
        for stmt in body:
            if isinstance(stmt,ast.Assign) and len(stmt.targets)==1 and isinstance(stmt.targets[0],ast.Name):
                bindings[stmt.targets[0].id] = resolve(stmt.value,bindings)
            if isinstance(stmt,ast.Expr) and isinstance(stmt.value,ast.Call):
                c = stmt.value
                if name(c) not in {"add_quantum_error","add_all_qubit_quantum_error"} or len(c.args)<2:
                    continue
                size = error_size(c.args[0],bindings)
                if size is None:
                    continue
                gate = resolve(c.args[1],bindings)
                for op in gate.elts if isinstance(gate,(ast.List,ast.Tuple)) else [gate]:
                    if not isinstance(op,ast.Constant) or type(op.value)!=str:
                        continue
                    arity = 1 if op.value in ONE else 2 if op.value in TWO else None
                    if arity is None:
                        continue
                    info = dict(kind="registration",line=c.lineno,gate=op.value,
                                channel=size,arity=arity)
                    checks.append(info)
                    if arity!=size:
                        questions.append(info)
            if not isinstance(stmt,ast.For) or not isinstance(stmt.target,ast.Name):
                continue
            calls = [e for s in stmt.body for e in ast.walk(s) if isinstance(e,ast.Call)]
            if not any(name(c) in {"run","execute","simulate"} for c in calls):
                continue
            axis = stmt.target.id
            used = any(isinstance(e,ast.Name) and isinstance(e.ctx,ast.Load) and e.id==axis
                       for s in stmt.body for e in ast.walk(s))
            fit = [c.lineno for c in ast.walk(scope) if isinstance(c,ast.Call)
                   and c.lineno>stmt.end_lineno and name(c) in {"curve_fit","polyfit","linregress"}
                   and any(ast.unparse(a)==ast.unparse(stmt.iter) for a in c.args)]
            info = dict(kind="sweep",line=stmt.lineno,axis=axis,read=used,fits=fit)
            checks.append(info)
            if not used and fit:
                questions.append(info)
    return dict(id=case["id"],parse=True,checks=checks,questions=questions)


if __name__=="__main__":
    print(json.dumps([inspect(x) for x in json.loads(Path(sys.argv[1]).read_text())],indent=2))
