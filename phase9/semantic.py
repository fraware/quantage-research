"""Partial, source-only compilation of radial pair laws. No notebook execution."""
import ast
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path
import re
import sys


class Unsupported(ValueError):
    """This expression has no interpretation in the bounded fragment."""


@dataclass(frozen=True)
class Law:
    """One radial kernel. Pairs are undirected, zero based, with multiplicity."""
    reduce: str
    coefficient: int
    hbar: bool
    power: int
    scale: Fraction
    pairs: tuple

    def dump(self):
        return dict(asdict(self),scale=str(self.scale))

    def apply(self,x):
        """Exact 1D scalar test at unit positive coefficient and hbar."""
        if len(set(x)) != len(x) or not all(type(v) is int for v in x):
            raise Unsupported("distinct integer coordinates required")
        terms = [self.scale/abs(x[i]-x[j])**self.power for i,j in self.pairs]
        return {"sum":sum,"max":max,"min":min}[self.reduce](terms)


def checked(matrix):
    n = len(matrix)
    if not 2 <= n <= 64 or any(len(row)!=n for row in matrix):
        raise Unsupported("expected a square matrix of order 2 through 64")
    if any(type(x) not in (int,float) or x!=matrix[j][i] or not abs(x)<1e20
           for i,row in enumerate(matrix) for j,x in enumerate(row)):
        raise Unsupported("expected finite symmetric matrix")
    return n


def compare(left,right):
    return [k for k in asdict(left) if getattr(left,k)!=getattr(right,k)]


# Mathematical lowering. Match a finite two-index sum and extract its radial
# coefficient only. No spin operator is translated or inferred to be correct.
TERM = re.compile(r"\\frac\{C_(\d+)\}\{(\\hbar)?R_\{([A-Za-z])([A-Za-z])\}\^\{?(\d+)\}?\}")
OUTER = re.compile(r"\\sum_\{([A-Za-z])=1\}\^\{?N\}?")
INNER = re.compile(r"\\sum_\{([A-Za-z])([<>])([A-Za-z])\}")
CLAIM = re.compile(r"\b(maximum|minimum) (?:interaction|energy) (?:of|between) two "
                   r"(non[- ]connected|connected) (?:nodes|atoms)\b",re.I)


def formulas(tex,n):
    """Extract individual terms under the lexical scope of a pair of sums."""
    if len(tex)>50000 or not 2<=n<=64:
        raise Unsupported("width or document bound")
    for display in re.findall(r"\$\$(.*?)\$\$|\\\[(.*?)\\\]",tex,re.S):
        text = re.sub(r"\s+","","".join(display))
        outer,inner = OUTER.findall(text),INNER.findall(text)
        if len(outer)!=1 or len(inner)!=1 or text.count(r"\sum")!=2:
            continue
        i = outer[0]
        j,op,bound = inner[0]
        if i==j or bound!=i or not OUTER.search(text).end()<=INNER.search(text).start():
            continue
        for term in TERM.finditer(text,INNER.search(text).end()):
            c,h,a,b,p = term.groups()
            if {a,b} != {i,j} or not 1<=int(p)<=12:
                continue
            # Only literal unit-prefactor fragments. Do not silently drop factors.
            prefix = text[INNER.search(text).end():term.start()]
            if prefix not in ("",r"\left[","[") and not prefix.endswith("+"):
                continue
            pairs = [tuple(sorted((u-1,v-1))) for u in range(1,n+1)
                     for v in range(1,n+1) if (v<u if op=="<" else v>u)]
            yield Law("sum",int(c),bool(h),int(p),Fraction(1),tuple(sorted(pairs)))


def restrict(law,claim,matrix):
    """Interpret a pair extremum as operating on the positive radial coefficient."""
    n = checked(matrix)
    matches = CLAIM.findall(claim)
    if len(matches)!=1 or law.pairs!=tuple(combinations(range(n),2)):
        raise Unsupported("ambiguous reduction or mismatched universe")
    op,kind = (a.lower() for a in matches[0])
    pairs = tuple((i,j) for i,j in law.pairs if (matrix[i][j]==0)==kind.startswith("non"))
    if not pairs:
        raise Unsupported("empty extremum domain")
    return replace(law,reduce=op[:3],pairs=pairs)


# Static Python lowering. Build the actual support from range and mask
# expressions rather than accepting a helper name, fingerprint or cell position.
def integer(node,env,graph,n):
    if isinstance(node,ast.Constant) and type(node.value) is int:
        x = node.value
    elif isinstance(node,ast.Name) and node.id in env:
        x = env[node.id]
    elif ast.unparse(node) in (f"{graph}.shape[0]",f"{graph}.shape[1]",f"len({graph})"):
        x = n
    elif isinstance(node,ast.BinOp) and isinstance(node.op,(ast.Add,ast.Sub)):
        a,b = (integer(child,env,graph,n) for child in (node.left,node.right))
        x = a+b if isinstance(node.op,ast.Add) else a-b
    else:
        raise Unsupported("unknown bound")
    if not 0<=x<=256:
        raise Unsupported("unsafe index")
    return x


def name(node):
    if not isinstance(node,ast.Name):
        raise Unsupported("plain name required")
    return node.id


def domain(loop,matrix,acc,graph):
    n = checked(matrix)
    support = []

    def walk(stmt,env):
        if isinstance(stmt,ast.For) and len(env)<2:
            call = stmt.iter
            if (stmt.orelse or not isinstance(call,ast.Call) or name(call.func)!="range"
                    or call.keywords or not 1<=len(call.args)<=2 or len(stmt.body)!=1):
                raise Unsupported("unsupported loop")
            var = name(stmt.target)
            if var in env or var in (acc,graph):
                raise Unsupported("shadowing")
            for val in range(*(integer(arg,env,graph,n) for arg in call.args)):
                if val>=n:
                    raise Unsupported("out of range")
                walk(stmt.body[0],{**env,var:val})
            return
        if not isinstance(stmt,ast.If) or len(env)!=2 or stmt.orelse or len(stmt.body)!=1:
            raise Unsupported("expected one matrix guard")
        guard = stmt.test
        if (not isinstance(guard,ast.Compare) or len(guard.ops)!=1
                or not isinstance(guard.ops[0],(ast.Eq,ast.NotEq))
                or ast.unparse(guard.comparators[0])!="0"
                or not isinstance(guard.left,ast.Subscript) or name(guard.left.value)!=graph
                or not isinstance(guard.left.slice,ast.Tuple) or len(guard.left.slice.elts)!=2):
            raise Unsupported("unsupported guard")
        a,b = (integer(el,env,graph,n) for el in guard.left.slice.elts)
        if max(a,b)>=n:
            raise Unsupported("out of bounds")
        if (matrix[a][b]==0) != isinstance(guard.ops[0],ast.Eq):
            return
        action = stmt.body[0]
        if not isinstance(action,ast.Expr) or not isinstance(action.value,ast.Call):
            raise Unsupported("no distance append")
        call = action.value
        if ast.unparse(call.func)!=acc+".append" or len(call.args)!=1 or call.keywords:
            raise Unsupported("unknown accumulator")
        dist = call.args[0]
        if (not isinstance(dist,ast.Call) or name(dist.func)!="euclidean"
                or len(dist.args)!=2 or dist.keywords):
            raise Unsupported("unknown metric")
        keys = []
        for arg in dist.args:
            if not isinstance(arg,ast.Subscript):
                raise Unsupported("unknown position")
            if isinstance(arg.slice,ast.JoinedStr):
                match = re.fullmatch(r"(\w+)\.qubits\[f'q\{(\w+)\}'\]",ast.unparse(arg))
                if not match:
                    raise Unsupported("unknown register key")
                keys.append((match[1],integer(ast.Name(id=match[2]),env,graph,n)))
            else:
                keys.append((name(arg.value),integer(arg.slice,env,graph,n)))
        i,j = keys[0][1],keys[1][1]
        if keys[0][0]!=keys[1][0] or i==j or max(i,j)>=n:
            raise Unsupported("incompatible positions")
        support.append(tuple(sorted((i,j))))

    walk(loop,{})
    if not support:
        raise Unsupported("empty domain")
    return tuple(sorted(support))


def reduction(expr,acc,pairs,*,vector=False):
    """Multiplicative normal form. Reject sums, unknown units and ambiguous reducers."""
    scale = Fraction(1)
    coeff = []
    terms = []

    def visit(node,sign):
        nonlocal scale
        if (vector and isinstance(node,ast.Call) and ast.unparse(node.func)=="squareform"
                and not node.keywords and len(node.args)==1 and sign==1):
            visit(node.args[0],sign)
        elif isinstance(node,ast.BinOp) and isinstance(node.op,(ast.Div,ast.Mult)):
            visit(node.left,sign)
            visit(node.right,-sign if isinstance(node.op,ast.Div) else sign)
        elif isinstance(node,ast.Attribute) and node.attr=="interaction_coeff":
            name(node.value)
            coeff.append(sign)
        elif isinstance(node,ast.Constant) and type(node.value) in (int,float) and 0<node.value<1e12:
            scale *= Fraction(str(node.value))**sign
        elif isinstance(node,ast.BinOp) and isinstance(node.op,ast.Pow):
            call = node.left
            if not isinstance(call,ast.Call) or call.keywords or len(call.args)!=1:
                raise Unsupported("metric reducer required")
            function = ast.unparse(call.func)
            power = ast.literal_eval(node.right)
            if type(power) is not int or not 1<=-sign*power<=12:
                raise Unsupported("unsupported radial exponent")
            if vector and function=="pdist":
                name(call.args[0])
                terms.append(("field",-sign*power))
            elif not vector and function in ("min","max","np.min","np.max") and name(call.args[0])==acc:
                terms.append(("max" if function.endswith("min") else "min",-sign*power))
            else:
                raise Unsupported("unbound aggregate")
        else:
            raise Unsupported("non-monomial")

    visit(expr,1)
    if coeff!=[1] or len(terms)!=1:
        raise Unsupported("ambiguous physical factor")
    op,p = terms[0]
    return Law(op,6,True,p,scale,pairs)


def python_laws(src,matrix,graph):
    if len(src)>50000:
        raise Unsupported("source bound")
    body = ast.parse(src).body
    for init,loop,final in zip(body,body[1:],body[2:]):
        if not (isinstance(init,ast.Assign) and isinstance(init.value,ast.List)
                and not init.value.elts and isinstance(loop,ast.For)
                and isinstance(final,ast.Assign)):
            continue
        if len(init.targets)!=1 or len(final.targets)!=1:
            raise Unsupported("multi-target")
        acc = name(init.targets[0])
        if acc==graph:
            raise Unsupported("overwritten graph")
        pairs = domain(loop,matrix,acc,graph)
        yield name(final.targets[0]),reduction(final.value,acc,pairs)


def vector_laws(src,matrix):
    """Recognize coordinate-only all-pairs kernels separately from graph masks."""
    pairs = tuple(combinations(range(checked(matrix)),2))
    for stmt in ast.walk(ast.parse(src)):
        if not isinstance(stmt,ast.Assign) or len(stmt.targets)!=1:
            continue
        if not any(isinstance(v,ast.Call) and ast.unparse(v.func)=="pdist"
                   for v in ast.walk(stmt.value)):
            continue
        try:
            yield name(stmt.targets[0]),reduction(stmt.value,None,pairs,vector=True)
        except (ValueError,TypeError):
            continue


def witness(left,right,n):
    """Finite exact search, isolating support from overall normalization."""
    if n>7 or left.reduce=="field" or right.reduce=="field":
        return None
    grid = list(range(n-1))+[n+3]
    for x in permutations(grid):
        expected,actual = left.apply(x),right.apply(x)
        if expected/left.scale != actual/right.scale:
            return dict(coordinates=x,expected=str(expected),observed=str(actual),
                        normalized=[str(expected/left.scale),str(actual/right.scale)])
    return None


def scan(cells):
    """Infer candidates per document. No execution order, cell IDs or path keys."""
    texts = [(i,c["cell_type"],"".join(c["source"])) for i,c in enumerate(cells)]
    graphs = []
    skipped = []
    for i,kind,text in texts:
        if kind!="code":
            continue
        try:
            body = ast.parse(text).body
        except (ValueError,SyntaxError,RecursionError):
            skipped.append(i)
            continue
        for stmt in body:
            if (isinstance(stmt,ast.Assign) and len(stmt.targets)==1
                    and isinstance(stmt.value,ast.Call) and ast.unparse(stmt.value.func)=="np.array"
                    and len(stmt.value.args)==1 and not stmt.value.keywords):
                try:
                    matrix = ast.literal_eval(stmt.value.args[0])
                    checked(matrix)
                    graphs.append((i,name(stmt.targets[0]),matrix))
                except (ValueError,TypeError,RecursionError):
                    continue
    results,fields = [],[]
    for gi,g,matrix in graphs:
        sources = {}
        for i,k,text in texts:
            if k=="markdown":
                for law in formulas(text,len(matrix)):
                    sources.setdefault(law,[]).append(i)
        for i,k,text in texts:
            if k!="code" or i in skipped:
                continue
            for symbol,actual in vector_laws(text,matrix):
                for law,locations in sources.items():
                    expected = replace(law,reduce="field")
                    fields.append(dict(universe_assumption=gi,formula=locations,code=i,
                                       output=symbol,expected=expected.dump(),observed=actual.dump(),
                                       differences=compare(expected,actual)))
            try:
                code = list(python_laws(text,matrix,g))
            except (ValueError,TypeError,RecursionError):
                skipped.append(i)
                continue
            for symbol,actual in code:
                for j,kind,claim in texts:
                    if kind!="markdown" or not CLAIM.search(claim):
                        continue
                    for law,locations in sources.items():
                        try:
                            intended = restrict(law,claim,matrix)
                        except Unsupported:
                            continue
                        delta = compare(intended,actual)
                        results.append(dict(matrix=gi,formula=locations,scope=j,code=i,
                                            output=symbol,expected=intended.dump(),
                                            observed=actual.dump(),differences=delta,
                                            witness=witness(intended,actual,len(matrix))))
    return dict(graphs=len(graphs),skipped=sorted(set(skipped)),candidates=results,fields=fields,
                decision="review" if results else "abstain")


if __name__=="__main__":
    reports = {}
    for label in json.loads(Path(__file__).with_name("corpus.json").read_text()):
        path = Path(sys.argv[1])/"tutorials"/(label+".ipynb")
        raw = path.read_bytes()
        reports[str(path.relative_to(sys.argv[1]))] = dict(sha256=sha256(raw).hexdigest(),
                                                        **scan(json.loads(raw)["cells"]))
    print(json.dumps(reports,indent=2,sort_keys=True))
