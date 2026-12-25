"""Post-review call-site unit analysis for a two-histogram distance.

The score's two divisions and final square are reviewed premises. Observe
sample sizes by static propagation, with slider defaults as separate cases.
No upstream code execution. Source bindings are straight-line only.
"""
import ast
from fractions import Fraction
import json
from pathlib import Path
import math

HERE = Path(__file__).parent


def overlap(a,b):
    """Squared classical Bhattacharyya coefficient, independently normalized."""
    totals = []
    for counts in (a,b):
        if any(type(x) is not int or x<0 for x in counts.values()) or not sum(counts.values()):
            raise ValueError("nonnegative integer counts and positive totals required")
        totals.append(sum(counts.values()))
    return math.fsum(math.sqrt((a[x]/totals[0])*(b[x]/totals[1])) for x in a.keys() & b.keys())**2


def analyze(lines):
    fn = ast.parse("\n".join(text for _,text in lines if 101<=_<=106)).body[0]
    if len(fn.args.args)!=3:
        raise ValueError("unexpected signature")
    a,b,d = [v.arg for v in fn.args.args]
    fractions = [e for e in ast.walk(fn) if isinstance(e,ast.BinOp) and isinstance(e.op,ast.Div)]
    if len(fractions)!=2 or {ast.unparse(e.left.func.value) for e in fractions}!={a,b} or any(
            ast.unparse(e.right)!=d for e in fractions):
        raise ValueError("different normalizers")
    values = {}
    shots = {}
    reports = []
    def expand(node):
        if isinstance(node,ast.Constant) and type(node.value) is int and node.value>0:
            return [node.value]*3
        return values[ast.unparse(node)]
    for lineno,line in lines:
        if 101<=lineno<=106:
            continue
        stmt = ast.parse(line.strip()).body[0]
        dest = ast.unparse(stmt.targets[0]) if isinstance(stmt,ast.Assign) else None
        for e in ast.walk(stmt):
            if not isinstance(e,ast.Call):
                continue
            if isinstance(e.func,ast.Attribute) and e.func.attr=="slider":
                values[dest]=[ast.literal_eval(e.args[i]) for i in (1,3,2)]
            if isinstance(e.func,ast.Attribute) and e.func.attr=="run":
                count, = [k.value for k in e.keywords if k.arg=="shots"]
                shots[dest]=expand(count)
            if isinstance(e.func,ast.Name) and e.func.id==fn.name:
                left,right,den = e.args
                triples = list(zip(shots[ast.unparse(left)],shots[ast.unparse(right)],expand(den),strict=True))
                reports.append(dict(line=lineno,usage=triples,
                                    factor=[str(Fraction(x*y,z*z)) for x,y,z in triples]))
    return reports


if __name__=="__main__":
    print(json.dumps(analyze(json.loads((HERE/"calls.json").read_text())),indent=2))
