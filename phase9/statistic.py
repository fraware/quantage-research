"""Exploratory extension after the frozen scan. Compile matrix reductions on literals."""
import ast
from fractions import Fraction
import json
import operator
from pathlib import Path
import re
import statistics
import sys
from phase9.semantic import Unsupported, checked, name

OPS = {ast.Gt:operator.gt, ast.GtE:operator.ge, ast.Lt:operator.lt, ast.LtE:operator.le,
       ast.Eq:operator.eq, ast.NotEq:operator.ne}
SCOPE = re.compile(r"\b(median|mean|maximum|minimum|sum) of (?:the )?"
                   r"(?:(positive|negative|nonzero|off-diagonal|all) )?"
                   r"(?:values|entries) of \$?([A-Za-z]\w*)\b")


def math_domain(matrix,field):
    """Signed scalar entries, including both orientations unless explicitly excluded."""
    n = checked(matrix)
    return [(i,j) for i in range(n) for j in range(n)
            if {"all":True,"positive":matrix[i][j]>0,"negative":matrix[i][j]<0,
                "nonzero":matrix[i][j]!=0,"off-diagonal":i!=j}[field or "all"]]


def python_domain(arg,matrix,symbol):
    """Recover the boolean support of a single direct scalar comparison."""
    n = checked(matrix)
    if isinstance(arg,ast.Call) and isinstance(arg.func,ast.Attribute):
        if arg.func.attr not in ("flatten","ravel") or arg.args or arg.keywords:
            raise Unsupported("unexpected reshape")
        arg = arg.func.value
    if isinstance(arg,ast.Name) and arg.id==symbol:
        return [(i,j) for i in range(n) for j in range(n)]
    if not (isinstance(arg,ast.Subscript) and name(arg.value)==symbol
            and isinstance(arg.slice,ast.Compare) and len(arg.slice.ops)==1
            and name(arg.slice.left)==symbol and type(arg.slice.ops[0]) in OPS):
        raise Unsupported("unrecognized selector")
    value = ast.literal_eval(arg.slice.comparators[0])
    if type(value) not in (int,float) or not abs(value)<1e20:
        raise Unsupported("unknown threshold")
    op = OPS[type(arg.slice.ops[0])]
    return [(i,j) for i in range(n) for j in range(n) if op(matrix[i][j],value)]


def report(matrix,indices,agg):
    if not indices:
        raise Unsupported("undefined empty reduction")
    values = [Fraction(str(matrix[i][j])) for i,j in indices]
    stat = {"min":min,"max":max,"median":statistics.median,
            "mean":statistics.mean,"sum":sum}[agg](values)
    return dict(reducer=agg,indices=indices,decimal_rational=str(stat),value=float(stat))


def analyze(cells):
    graphs,requests,operations = {},[],[]
    for i,c in enumerate(cells):
        text = "".join(c["source"])
        if c["cell_type"]=="markdown":
            requests.extend((i,match) for match in SCOPE.findall(text))
        if c["cell_type"]!="code":
            continue
        try:
            rows = ast.parse(text).body
        except (ValueError,SyntaxError,RecursionError):
            continue
        for row in rows:
            if not isinstance(row,ast.Assign) or len(row.targets)!=1:
                continue
            expr = row.value
            if (not isinstance(expr,ast.Call) or not isinstance(row.targets[0],ast.Name)
                    or len(expr.args)!=1 or expr.keywords):
                continue
            callee = ast.unparse(expr.func)
            target = name(row.targets[0])
            if callee=="np.array":
                try:
                    matrix = ast.literal_eval(expr.args[0])
                    checked(matrix)
                    graphs.setdefault(target,[]).append((i,matrix))
                except (TypeError,ValueError,RecursionError):
                    continue
            if callee in ("np.min","np.max","np.median","np.mean","np.sum"):
                operations.append((i,target,callee[3:],expr.args[0]))
    result = []
    for i,(agg,field,symbol) in requests:
        if len(graphs.get(symbol,()))!=1:
            continue
        gi,matrix = graphs[symbol][0]
        for j,target,actual,arg in operations:
            try:
                m = math_domain(matrix,field)
                p = python_domain(arg,matrix,symbol)
                a = report(matrix,m,{"maximum":"max","minimum":"min"}.get(agg,agg))
                b = report(matrix,p,actual)
            except (TypeError,ValueError):
                continue
            result.append(dict(matrix=gi,claim=i,code=j,target=target,declared=a,
                               implementation=b,omitted=sorted(set(m)-set(p)),
                               extra=sorted(set(p)-set(m))))
    return result


if __name__=="__main__":
    reports = {}
    for label in json.loads(Path(__file__).with_name("corpus.json").read_text()):
        path = Path(sys.argv[1])/"tutorials"/(label+".ipynb")
        reports[label] = analyze(json.loads(path.read_bytes())["cells"])
    print(json.dumps(reports,indent=2,sort_keys=True))
