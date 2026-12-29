"""One-way source scan for equation and Python fragments, without execution."""
import ast
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

from phase7.contract import Unsupported, equations, implementation

COMMIT = "03458f54d67d189f8f06217510838ad9c171d981"
SOURCES = (
    "applications/QAA to solve a MWIS problem",
    "quantum_simulation/Spin chain of 3 atoms in XY mode",
    "advanced_features/State Preparation with the SLM Mask",
    "advanced_features/Local addressability with DMM",
)

MATH = re.compile(r"\$\$(.*?)\$\$|\$([^$]+?)\$|\\\[(.*?)\\\]|\\\((.*?)\\\)",re.S)
NUMBER = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
SCALAR = re.compile(r"([a-zA-Z]\\?[a-zA-Z_0-9]*|\\[a-zA-Z]+(?:_[a-zA-Z0-9]+)?)=("+NUMBER+r")")


def normalize(name):
    """Use only the literal spelling of symbols modulo TeX commands and case."""
    return name.lstrip("\\").casefold()


def formula(expr):
    """Structural features are retrieval hints. Only full scalar identities bind."""
    compact = re.sub(r"\s+", "", expr)
    result = set()
    scalar = SCALAR.fullmatch(compact)
    if scalar:
        result.add(("scalar",normalize(scalar[1]),str(Fraction(scalar[2]))))
    if r"\sum" in compact:
        result.add(("sum",))
    if compact.count(r"\langle") >= 3 and "-" in compact:
        result.add(("connected_candidate",))
    for k in re.findall(r"\^\{?(-?[36])(?![0-9])",compact):
        if "/" in expr or r"\frac" in expr or k.startswith("-"):
            result.add(("inverse_candidate",str(abs(int(k)))))
    for bits in re.findall(r"(?:\\ket\{|\|)([01grud↑↓]{2,})(?:\}|>|\\rangle)",compact):
        result.add(("ket_candidate",bits))
    for axis in re.findall(r"\\(?:sigma|hat\{?[Ss]\}?)\^\{?([xyzXYZ+\-])",compact):
        result.add(("spin_candidate",axis.lower()))
    return result


def code_features(src):
    """Recognize lexical code shapes. No cell execution or runtime state."""
    tree = ast.parse(src)
    result = set()
    for stmt in tree.body:
        if isinstance(stmt,ast.Assign) and len(stmt.targets)==1 and isinstance(stmt.targets[0],ast.Name):
            literal = ast.unparse(stmt.value)
            if re.fullmatch(NUMBER,literal):
                result.add(("scalar",normalize(stmt.targets[0].id),str(Fraction(literal))))
    for node in ast.walk(tree):
        if isinstance(node,ast.Call):
            name = ast.unparse(node.func).split(".")[-1].lower()
            if name in ("sum","nansum","fsum"):
                result.add(("sum",))
            if name in ("sigmax","sigmay","sigmaz","sigmap","sigmam"):
                result.add(("spin_candidate",{"p":"+","m":"-"}.get(name[-1],name[-1])))
        if isinstance(node,ast.BinOp):
            if isinstance(node.op,ast.Div):
                den = node.right
                if isinstance(den,ast.BinOp) and isinstance(den.op,ast.Pow):
                    k = ast.unparse(den.right)
                    if k in ("3","6"):
                        result.add(("inverse_candidate",k))
            if isinstance(node.op,ast.Pow) and ast.unparse(node.right) in ("-3","-6"):
                result.add(("inverse_candidate",ast.unparse(node.right)[1:]))
            if isinstance(node.op,ast.Sub) and isinstance(node.right,ast.BinOp) and isinstance(node.right.op,ast.Mult):
                result.add(("connected_candidate",))
        if isinstance(node,ast.Constant) and isinstance(node.value,str):
            if re.fullmatch("[01grud↑↓]{2,}",node.value):
                result.add(("ket_candidate",node.value))
    return result


def scan(cells):
    """Results are candidates for review, never automatic correctness labels."""
    maps = {"markdown":{}, "code":{}}
    transfer = {"markdown":[], "code":[]}
    skipped = []
    expressions = 0
    for i,cell in enumerate(cells):
        kind = cell["cell_type"]
        if kind not in maps:
            continue
        src = "".join(cell["source"])
        try:
            (equations if kind=="markdown" else implementation)(src,12)
        except Unsupported:
            pass
        else:
            transfer[kind].append(i)
        if kind == "markdown":
            features = set()
            for match in MATH.finditer(src):
                expressions += 1
                features.update(formula(next(v for v in match.groups() if v is not None)))
        else:
            try:
                features = code_features(src)
            except (SyntaxError,ValueError,RecursionError):
                skipped.append(i)
                continue
        for feat in sorted(features):
            maps[kind].setdefault(feat,[]).append(i)
    links = []
    for a,locations in sorted(maps["markdown"].items()):
        for b,targets in sorted(maps["code"].items()):
            if a==b or (a[0]==b[0]=="scalar" and a[1]==b[1]):
                links.append(dict(equation=a,code=b,markdown_cells=locations,code_cells=targets))
    return dict(expressions=expressions,skipped=skipped,legacy=transfer,links=links,
                features={kind:[(key,idx) for key,idx in sorted(table.items())]
                          for kind,table in maps.items()},decision="abstain")


def run(root):
    reports = {}
    for path in SOURCES:
        raw = (Path(root)/"tutorials"/(path+".ipynb")).read_bytes()
        reports[path] = dict(sha256=sha256(raw).hexdigest(),**scan(json.loads(raw)["cells"]))
    return dict(commit=COMMIT, reports=reports)


if __name__=="__main__":
    print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
