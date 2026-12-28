"""Static hypothesis generation on small Qiskit scripts. No execution of input.

Object and function names denote standard API operations by assumption.
Only top-level straight-line paths or isolated function bodies are examined.
A trace is a candidate for review, never a proof of Python equivalence.
"""
import ast
from fractions import Fraction as F
import json
from pathlib import Path
import re
import sys
from phase12.readout import analyze

GATES = {"h","x","y","z","s","sdg","id","cx","cz","swap"}
ERRORS = (ValueError, KeyError, TypeError, IndexError, ZeroDivisionError, OverflowError)


def require(condition):
    if not condition:
        raise ValueError("outside supported fragment")


def value(node, env):
    if isinstance(node, ast.Name):
        return env[node.id]
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, (ast.List,ast.Tuple)):
        return [value(x,env) for x in node.elts]
    if isinstance(node,ast.BinOp) and isinstance(node.op,(ast.Div,ast.Mult,ast.Sub,ast.Add)):
        a,b = value(node.left,env), value(node.right,env)
        require(type(a) in (float,int) and type(b) in (float,int) and max(abs(a),abs(b))<=10**9)
        if isinstance(node.op,ast.Div):
            return a/b
        if isinstance(node.op,ast.Mult):
            return a*b
        return a+b if isinstance(node.op,ast.Add) else a-b
    if isinstance(node,ast.Call):
        name = ast.unparse(node.func).split(".")[-1]
        args = [value(a,env) for a in node.args]
        kw = {k.arg:value(k.value,env) for k in node.keywords}
        if name == "range" and not kw:
            r = range(*args)
            require(len(r)<=128)
            return list(r)
        if name == "QuantumCircuit" and not kw and len(args) in (1,2):
            require(all(type(i)==int and 2<=i<=7 for i in args))
            return dict(tag="circuit",n=args[0],bits=args[1] if len(args)==2 else 0,
                        gates=[],measure={},line=node.lineno,compiled=False)
        if name=="NoiseModel" and not args and not kw:
            return dict(tag="noise",rules={})
        if name=="depolarizing_error" and not kw:
            p,k = args
            require(type(k)==int and k in (1,2) and 0<=p<=1)
            return F(str(p)),k
        if name=="AerSimulator" and not args and set(kw)<={"noise_model","method","seed_simulator"}:
            return dict(tag="backend",noise=kw.get("noise_model"))
        if name=="transpile" and args and args[0]["tag"]=="circuit":
            return dict(args[0],compiled=True)
    raise ValueError("expression")


def instruction(call,env):
    obj = value(call.func.value,env)
    args = [value(a,env) for a in call.args]
    name = call.func.attr
    require(not call.keywords)
    if obj["tag"]=="noise" and name=="add_all_qubit_quantum_error":
        (p,k),ops = args
        for op in ([ops] if isinstance(ops,str) else ops):
            require(isinstance(op,str) and op not in obj["rules"] and op not in {"measure","reset"})
            obj["rules"][op] = (p,k,call.lineno)
        return
    require(obj["tag"]=="circuit" and not obj["compiled"])
    n = obj["n"]
    if name=="barrier":
        return
    if name=="measure_all":
        require(not args and not obj["measure"] and not obj["bits"])
        obj["measure"] = dict(enumerate(range(n)))
        return
    if name=="measure":
        a,b = args
        for i,j in zip(a if isinstance(a,list) else [a],b if isinstance(b,list) else [b],strict=True):
            require(type(i)==type(j)==int and 0<=i<n and 0<=j<obj["bits"])
            require(i not in obj["measure"] and j not in obj["measure"].values())
            obj["measure"][i] = j
        return
    require(name in GATES and not obj["measure"])
    for row in ([[i] for i in args[0]] if len(args)==1 and isinstance(args[0],list) else [args]):
        obj["gates"].append([name,*row])
        require(len(obj["gates"])<=128)


def report(call,env):
    backend = value(call.func.value,env)
    require(backend["tag"]=="backend" and len(call.args)==1)
    qc = value(call.args[0],env)
    kw = {k.arg:value(k.value,env) for k in call.keywords}
    require(set(kw)<={"noise_model","shots","seed_simulator","memory"})
    model = kw.get("noise_model",backend["noise"])
    require(isinstance(model,dict) and model["tag"]=="noise" and model["rules"])
    require(qc["tag"]=="circuit" and len(qc["measure"])==qc["n"])
    rates = []
    for op,*wires in qc["gates"]:
        p,k,_ = model["rules"].get(op,(F(0),len(wires),0))
        require(k==len(wires))
        rates.append(p)
    result = analyze(qc["n"],qc["gates"],rates)
    diagnosis = ("no positive rate on source gates" if not any(rates) else
                 "Z blind" if result["tv_z"]=="0" else "Z distinguishes")
    return dict(circuit=qc,run_line=call.lineno,shots=kw.get("shots"),
                rules={op:[str(p),k,line] for op,(p,k,line) in model["rules"].items()},
                rates=list(map(str,rates)),diagnosis=diagnosis,**result,
                injected_tv=analyze(qc["n"],qc["gates"])["tv_z"])


def block(statements,env,out,budget):
    for stmt in statements:
        budget[0]-=1
        require(budget[0]>=0)
        if isinstance(stmt,(ast.Import,ast.ImportFrom,ast.FunctionDef,ast.ClassDef,ast.Pass)):
            continue
        if isinstance(stmt,ast.If) and ast.unparse(stmt.test)=="__name__ == '__main__'":
            block(stmt.body,env,out,budget)
            continue
        if isinstance(stmt,ast.For) and isinstance(stmt.target,ast.Name) and not stmt.orelse:
            for i in value(stmt.iter,env):
                env[stmt.target.id]=i
                block(stmt.body,env,out,budget)
            continue
        require(isinstance(stmt,(ast.Assign,ast.Expr,ast.Return)))
        expr = stmt.value
        if isinstance(expr,ast.Constant):
            if isinstance(stmt,ast.Expr):
                continue
        runs = [x for x in ast.walk(expr) if isinstance(x,ast.Call)
                and isinstance(x.func,ast.Attribute) and x.func.attr=="run"]
        if runs:
            require(len(runs)==1)
            out.append(report(runs[0],env))
            raise ValueError("stop after first run")
        if isinstance(stmt,ast.Assign) and len(stmt.targets)==1 and isinstance(stmt.targets[0],ast.Name):
            env[stmt.targets[0].id]=value(expr,env)
        elif isinstance(stmt,ast.Expr) and isinstance(expr,ast.Call) and isinstance(expr.func,ast.Attribute):
            instruction(expr,env)
        else:
            raise ValueError("statement")


def scan(case):
    src = case["source"]
    out = []
    cues = [i for i,line in enumerate(src.splitlines(),1)
            if re.search(r"fidelity|degrad|detect|noise impact|effect of noise|robust",line,re.I)]
    try:
        tree = ast.parse(src)
        for node in [tree]+[f for f in ast.walk(tree) if isinstance(f,ast.FunctionDef)]:
            try:
                block(node.body,{},out,[512])
            except ERRORS:
                continue
    except (SyntaxError,RecursionError):
        pass
    return dict(id=case["id"],cue_lines=cues,hypotheses=out)


if __name__=="__main__":
    print(json.dumps([scan(case) for case in json.loads(Path(sys.argv[1]).read_text())],indent=2))
