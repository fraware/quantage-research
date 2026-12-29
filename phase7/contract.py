"""Bounded AFM LaTeX and AST compilation to exact covariance coefficients."""
import ast
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import re
import sys

from phase6.current import NEEL, PINS, SQUARE


class Unsupported(ValueError):
    """The input is outside this grammar. Never report agreement on rejection."""


def equations(markdown, n):
    """Keep the prose limits and the displayed limits as separate readings."""
    if type(markdown) is not str or len(markdown) > 16000 or not 1 <= n <= 256:
        raise Unsupported("invalid Markdown or width")
    chunks = markdown.split("$$")
    if len(chunks) != 5:
        raise Unsupported("expected two display equations")
    _, outer, _, inner, tail = chunks
    # Keep TeX control-word boundaries distinct before dropping whitespace.
    controls = set(re.findall(r"\\([a-zA-Z]+)", outer + inner + tail))
    if controls - {"text", "times", "sum", "substack", "le", "neq", "frac",
                   "left", "langle", "rangle", "right", "bf"}:
        raise Unsupported("unexpected TeX command")
    outer, inner = (re.sub(r"\s+", "", s) for s in (outer, inner))
    covariance = (r"g^{(2)}(k,l)=\frac{1}{N_{k,l}}\sum_{(i,j)=(kR,lR)}"
                  r"\left[\langlen_in_j\rangle-\langlen_i\rangle\langlen_j\rangle\right]")
    if inner != covariance:
        raise Unsupported("expected displacement-conditioned connected mean")
    boundary = r"(-?N|-?\d{1,3})\\lek,l\\le(-?N|-?\d{1,3})"
    match = re.fullmatch(
        re.escape(r"S_{\text{Néel}}=") + r"(-?\d{1,4})"
        + re.escape(r"\times\sum_{\substack{") + boundary
        + "(" + re.escape(r"\\(k,l)\neq(0,0)") + ")?"
        + re.escape("}}(") + r"(-?1)" + re.escape(")^{|k|+|l|}g^{(2)}(k,l)"), outer)
    if not match:
        raise Unsupported("unsupported structure factor")
    scale, low, high, omit, sign = match.groups()
    words = " ".join(tail.split())
    prose = re.fullmatch(
        re.escape(r"The sum is over all the pairs of atoms $(i,j)$ whose distance is $"
                  r"{\bf r}_i - {\bf r}_j = (k R,l R)$ in the atomic array coordinate "
                  r"($k$ and $l$ are integers, such that $")
        + r"([^$]+)" + re.escape(r"$, and $R$ is the minimum interatomic distance between the atoms)."),
        words)
    if not prose:
        raise Unsupported("displacement relation or scope not recognized")
    limits = re.fullmatch(boundary, prose[1].replace(" ", ""))
    if not limits:
        raise Unsupported("unsupported displacement-domain prose")

    def bound(s):
        return n if s == "N" else -n if s == "-N" else int(s)

    def domain(a, b):
        if bound(a) > bound(b):
            raise Unsupported("reversed domain")
        return dict(lower=bound(a), upper=bound(b), scale=int(scale), sign=int(sign),
                    omit_origin=bool(omit))

    return domain(*limits.groups()), domain(low, high)


def _coefficients(groups):
    """Collapse transposes only after normalizing inside each displacement."""
    terms = defaultdict(Fraction)
    for pairs, factor in groups:
        for i, j in pairs:
            terms[min(i, j), max(i, j)] += Fraction(factor, len(pairs))
    return {key: value for key, value in terms.items() if value}


def spatial(geometry, *, lower, upper, scale, sign, omit_origin):
    bins = defaultdict(list)
    for i, (x, y) in enumerate(geometry):
        for j, (u, v) in enumerate(geometry):
            k, l = x-u, y-v
            if omit_origin and (k, l) == (0, 0):
                continue
            if lower <= k <= upper and lower <= l <= upper:
                bins[k, l].append((i, j))
    return _coefficients((pairs, scale * sign**(abs(k)+abs(l)))
                         for (k, l), pairs in bins.items())


def _integer(node, n):
    """Evaluate integer offset expressions, never Python code."""
    if isinstance(node, ast.Name) and node.id == "N":
        return n
    if isinstance(node, ast.Constant) and type(node.value) is int and abs(node.value) <= 512:
        return node.value
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -_integer(node.operand, n)
    if isinstance(node, ast.BinOp):
        a, b = _integer(node.left, n), _integer(node.right, n)
        if isinstance(node.op, ast.Add):
            return a+b
        if isinstance(node.op, ast.Sub):
            return a-b
        if isinstance(node.op, ast.FloorDiv) and b > 0:
            return a//b
    raise Unsupported("unsupported Python integer expression")


SKELETON = "1bcc2c096cef86e51285d415fb1592197e5dcc320c7e0e5a02aa787d377c4345"


def implementation(code, n):
    """Capture the exact range, scale and periodic index arithmetic."""
    if type(code) is not str or len(code) > 12000 or not 1 <= n <= 256:
        raise Unsupported("invalid Python estimator or width")
    try:
        tree = ast.parse(code)
        _, pair, _, score = tree.body
        indexing = pair.body[0].value.elt.elts[1]
        loop = score.body[2]
        start, stop = (_integer(v, n) for v in loop.iter.args)
        power = loop.body[1].value.left
        scale = _integer(power.left, n)
        sign = _integer(power.right.left, n)
        shift = ast.unparse(indexing)
        if shift not in ("(i + k) % N", "(i - k) % N"):
            raise Unsupported("nonperiodic index")
        pair.body[0].value.elt.elts[1] = ast.Name(id="Shift", ctx=ast.Load())
        loop.iter.args = [ast.Name(id="Start", ctx=ast.Load()), ast.Name(id="Stop", ctx=ast.Load())]
        power.left = ast.Name(id="Scale", ctx=ast.Load())
        power.right.left = ast.Name(id="Sign", ctx=ast.Load())
    except (AttributeError, IndexError, ValueError, RecursionError, SyntaxError) as exc:
        raise Unsupported("unsupported estimator syntax") from exc
    if sha256(ast.unparse(tree).encode()).hexdigest() != SKELETON:
        raise Unsupported("unrecognized helper, normalization or control flow")
    if not (-2*n <= start < stop <= 2*n+1 and sign in (-1, 1)):
        raise Unsupported("invalid loop domain or parity sign")
    direction = 1 if shift == "(i + k) % N" else -1
    terms = _coefficients(([(i, (i+direction*k) % n) for i in range(n)], scale*sign**abs(k))
                          for k in range(start, stop))
    return terms, dict(start=start, stop=stop, scale=scale, sign=sign, direction=direction)


def witness(left, right, n):
    """Minimize the number of differing bits, then enumerate lexicographically."""
    for size in (1, 2):
        for sites in combinations(range(n), size):
            values = [sum((weights.get((i, j), 0) for i in sites for j in sites if i <= j),
                          Fraction())/4 for weights in (left, right)]
            if values[0] != values[1]:
                return dict(words=["0"*n, "".join("1" if i in sites else "0" for i in range(n))],
                            scores=list(map(str, values)))
    if left != right:
        raise Unsupported("noncanonical covariance coefficients")
    return None


def extract(root):
    path = Path(root) / "tutorials" / (NEEL[0]+".ipynb")
    cells = json.loads(path.read_bytes())["cells"]
    for i, kind in ((10, "code"), (28, "markdown"), (29, "code")):
        if cells[i]["cell_type"] != kind:
            raise Unsupported("unexpected notebook layout")
    sources = {i: "".join(cells[i]["source"]) for i in (10, 28, 29)}
    hashes = {i: sha256(value.encode()).hexdigest() for i, value in sources.items()}
    if hashes[10] != PINS[10]:
        raise Unsupported("unreviewed geometry")
    specs = equations(sources[28], len(SQUARE))
    ring, implementation_spec = implementation(sources[29], len(SQUARE))
    result = (*[spatial(SQUARE, **spec) for spec in specs], ring)
    report = dict(sha256=hashes, spatial=specs, code=implementation_spec,
                  terms=list(map(len, result)), ambiguous=result[0] != result[1],
                  discrepancies=[witness(s, ring, len(SQUARE)) for s in result[:2]])
    return result, report


def weights(root):
    """Prose, displayed formula, executable. Each maps sorted pairs to exact weights."""
    return extract(root)[0]


if __name__ == "__main__":
    print(json.dumps(extract(sys.argv[1])[1], sort_keys=True))
