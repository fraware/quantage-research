"""Generate conditional observable hypotheses and adversarial tests from Python.

Only syntax and small numeric forms are interpreted. A hypothesis is not
a proof of the binding, normalisation, control flow, or author's intention.
All coefficients refer to population expectations under ideal readout.
"""
import ast
import json
from pathlib import Path
import re
import sys
import numpy as np
from phase10.discover import analyze, name, words

LABELS = ("constant","population","X parity","real coherence","absolute coherence")
BASIS = np.eye(len(LABELS))


def role(key):
    k = re.sub("[^a-z0-9]","",key.lower())
    if k in {"pop","population","populations","p","pz","popz","zpop","popterm","populationterm","pghz"}:
        return BASIS[1]
    if k in {"par","xparity","parity","ex","xxx","xexp","expvalx","xcorrelation","xexpectation","xx","expvalxxx"}:
        return BASIS[2]
    raise ValueError("unbound")


def lower(expr, n, env, budget=50):
    if budget<=0:
        raise ValueError("too deep")
    def sub(v):
        return lower(v,n,env,budget-1)
    if isinstance(expr,ast.Constant) and type(expr.value) in (float,int) and abs(expr.value)<=1e6:
        return expr.value*BASIS[0]
    if isinstance(expr,ast.Name):
        if expr.id in env:
            return env[expr.id]
        return role(expr.id)
    if isinstance(expr,ast.UnaryOp) and isinstance(expr.op,ast.USub):
        return -sub(expr.operand)
    if isinstance(expr,ast.Attribute) and expr.attr=="real":
        return sub(expr.value)
    if isinstance(expr,ast.Call) and len(expr.args)==1 and not expr.keywords:
        if name(expr.func) in {"float","real"}:
            return sub(expr.args[0])
        if name(expr.func) in {"abs","absolute"} and isinstance(expr.args[0],ast.Subscript):
            if np.array_equal(sub(expr.args[0]),BASIS[3]):
                return BASIS[4]
    if isinstance(expr,ast.Subscript) and isinstance(expr.slice,ast.Tuple):
        i,j = expr.slice.elts
        if {ast.unparse(i),ast.unparse(j)} in ({"0","-1"},{"0",str(2**n-1)},{"0","d - 1"}):
            return BASIS[3]
    if isinstance(expr,ast.BinOp):
        if isinstance(expr.op,ast.Add):
            left,right = expr.left,expr.right
            if all(isinstance(z,ast.Attribute) and z.attr=="real" for z in (left,right)):
                left,right = left.value,right.value
            if isinstance(left,ast.Subscript) and isinstance(right,ast.Subscript):
                a,b = (ast.unparse(v)[1:-1] if isinstance(v,ast.Tuple) else ast.unparse(v) for v in (left.slice,right.slice))
                if (ast.unparse(left.value)==ast.unparse(right.value) and
                    (a,b) in (("0","-1"),("0",str(2**n-1)),("0","(1 << n) - 1"),
                               ("0, 0","d - 1, d - 1"),("0, 0","-1, -1"))):
                    return BASIS[1]
            return sub(left)+sub(right)
        if isinstance(expr.op,ast.Div) and isinstance(expr.left,ast.BinOp) and isinstance(expr.left.op,ast.Add):
            keys = []
            arrays = []
            for side in (expr.left.left,expr.left.right):
                if isinstance(side,ast.Call) and name(side.func) in {"float","int"} and len(side.args)==1:
                    side = side.args[0]
                if isinstance(side,ast.Call) and isinstance(side.func,ast.Attribute) and side.func.attr=="get" and side.args:
                    keys.append(words(side.args[0],n))
                    arrays.append(ast.unparse(side.func.value))
                elif isinstance(side,ast.Subscript):
                    keys.append(words(side.slice,n))
                    arrays.append(ast.unparse(side.value))
            if set(keys)=={"0"*n,"1"*n} and len(set(arrays))==1 and name(expr.right) in ("shots","total","total_shots"):
                return BASIS[1]
        a,b = sub(expr.left),sub(expr.right)
        if isinstance(expr.op,ast.Sub):
            return a-b
        if isinstance(expr.op,ast.Mult):
            if not any(a[1:]):
                return a[0]*b
            if not any(b[1:]):
                return b[0]*a
        if isinstance(expr.op,ast.Div) and not any(b[1:]) and abs(b[0])>1e-12:
            return a/b[0]
    raise ValueError("outside supported fragment")


def witness(coeff,n):
    """Extrema on endpoint and exterior complement blocks, plus a product family."""
    c,p,x,r,m = coeff
    rows = []
    for label,mass,par,real,mod in (
            ("cat+",1,1,.5,.5),("cat-",1,-1,-.5,.5),
            ("dephased",1,0,0,0),("quarter-turn",1,0,0,.5),
            ("other pair+",0,1,0,0),("other pair-",0,-1,0,0),
            ("plus times smaller cat+",.5,1,.25,.25)):
        if n<2 and mass!=1:
            continue
        result = c+p*mass+x*par+r*real+m*mod
        rows.append((float(result-mass/2-real),label,float(result),mass/2+real))
    return dict(max_excess=max(rows),min_excess=min(rows),product=rows[-1] if n>=2 else None)


def examine(case):
    base = analyze(case)
    n = case["n"]
    out = dict(id=case["id"],lexical=base["lexical"],candidate_expressions=[],questions=[])
    if base["error"] or n<2:
        return out
    target = case["target"]
    src = case["source"]
    tree = ast.parse(src)
    tags = set(base["evidence"])
    if "hamming" in tags or ".bit_count(" in src:
        out["questions"].append("Which basis and which mask define the measured parity?")
    if "hellinger" in src.lower() or "bhattacharyya" in src.lower():
        out["questions"].append("Does distribution overlap distinguish a phase flip?")
    if "state_access_or_overlap" in tags:
        out["questions"].append("Is the reference a state, projector or diagonal probability vector?")
    if ("spectral" in tags or ("exp(" in src and "parit" in src.lower())):
        out["questions"].append("Do lower harmonics leak into the selected Fourier bin?")
    if not target or target not in ("0"*n,"1"*n):
        return out
    # Analyze expressions within straight-line blocks, drop bindings at branches.
    for block in ast.walk(tree):
        body = getattr(block,"body",None)
        if not isinstance(body,list):
            continue
        env = {}
        for stmt in body:
            if isinstance(stmt, (ast.For,ast.While,ast.If,ast.Try,ast.With)):
                env.clear()
            assign = isinstance(stmt,ast.Assign) and len(stmt.targets)==1 and isinstance(stmt.targets[0],ast.Name)
            candidates = []
            if assign or isinstance(stmt,ast.Return):
                candidates.append((stmt.targets[0].id if assign else "return",stmt.value))
            if isinstance(stmt,(ast.Expr,ast.Assign,ast.Return)):
                for d in ast.walk(stmt):
                    if isinstance(d,ast.Dict):
                        candidates.extend((k.value,v) for k,v in zip(d.keys,d.values)
                                          if isinstance(k,ast.Constant) and isinstance(k.value,str))
            for key,expr in candidates:
                try:
                    coeff = lower(expr,n,env)
                    if not np.isfinite(coeff).all() or abs(coeff).max()>1e6:
                        raise ValueError("range")
                except (ValueError,TypeError,OverflowError,RecursionError):
                    env.pop(key,None)
                    continue
                if assign and expr is stmt.value:
                    env[key] = coeff
                if not any(coeff[1:]) or not (key=="return" or re.search("fidel|score|bound|witness",key,re.I)):
                    continue
                out["candidate_expressions"].append(dict(line=expr.lineno,field=key,
                    expression=ast.unparse(expr),coefficients=dict(zip(LABELS,coeff.tolist())),
                    tests=witness(coeff,n)))
    if "complementary populations" in base["hypotheses"] or "basis_readout" in tags:
        out["questions"].append("Is a second basis used to reject the equal classical mixture?")
    return out


if __name__=="__main__":
    print(json.dumps([examine(c) for c in json.loads(Path(sys.argv[1]).read_text())],indent=2))
