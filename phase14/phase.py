"""Generate exact observational-equivalence questions for terminal phase gates.

Extract contiguous straight-line gate traces only. Each conclusion is local
to the recorded trace and an ideal unitary gate interpretation.
"""
import ast

DIAGONAL={"p","rz","z","s","sdg","t","tdg","cz","cp","rzz","u1"}
MONOMIAL=DIAGONAL|{"x","y","id","cx","cnot","swap","ccx","cy","barrier"}
PARAM={"p","rz","cp","rzz","u1"}
TERMINAL={"measure","measure_all"}


def traces(tree):
    for scope in ast.walk(tree):
        body=getattr(scope,"body",[])
        if not isinstance(body,list):
            continue
        run=[]
        for stmt in body:
            call=stmt.value if isinstance(stmt,ast.Expr) else None
            if (not isinstance(call,ast.Call) or not isinstance(call.func,ast.Attribute)
                    or not isinstance(call.func.value,ast.Name)):
                run=[]
                continue
            receiver=call.func.value.id
            op=call.func.attr
            if run and run[-1][0]!=receiver:
                run=[]
            if op in TERMINAL and run:
                for _,gate,node in run:
                    if gate not in PARAM or not node.args or node.keywords:
                        continue
                    angle=ast.unparse(node.args[0])
                    yield dict(kind="phase",line=node.lineno,gate=gate,angle=angle,
                               through=call.lineno,receiver=receiver,
                               claim="all final Z probabilities invariant under changing only this gate angle")
                run=[]
            elif op in MONOMIAL:
                run.append((receiver,op,call))
            else:
                run=[]
