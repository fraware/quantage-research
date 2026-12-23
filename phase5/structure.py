"""Conservative source recognition for two local Pulser callbacks and pure variants.

No importing, evaluating or calling the source under review. The certificate concerns
the returned scalar under the closed input and runtime contract in STRUCTURE.md.
"""
import ast
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys


class Unsupported(ValueError):
    """The source or measurement is outside the recognized fragment."""


# SHA-256 of every byte before the callback definition. Never pin the answer.
_PREFIXES = {
    "914e4cfe1b609be6f04f62874a084852d7193b86731cdd0a1e04de1cd7cc0a78": "basis",
    "265e7ef53df6124fb9bfb0a7f9c3f1b560d5ffd94a3d02c2dcb9c8ab214c668a": "order",
    sha256(b"").hexdigest(): "pure",
}
_HEAD = "def compute_observable(counts):\n"
_PRELUDE = {
    "pure": "",
    "basis": '''    histogram = {bits: operator.index(k) for bits, k in counts.items()}
    if histogram != counts:
        raise ValueError("nonintegral counts")
    print("COUNTS", json.dumps(histogram, sort_keys=True))
''',
    "order": '''    print("ORDER_COUNTS", json.dumps({s: int(n) for s, n in counts.items()}, sort_keys=True))
''',
}


@dataclass(frozen=True)
class Inference:
    source_sha256: str
    order: tuple[str, ...]
    positions: tuple[int, ...]

    @property
    def support(self):
        return frozenset(self.order[i] for i in self.positions)

    @property
    def mask(self):
        """For the adaptive oracle, bit i means the ith character of a shot."""
        return sum(1 << i for i in self.positions)

    def estimate(self, counts):
        """Evaluate the inferred support exactly on plain positive-mass data."""
        if type(counts) is not dict:
            raise Unsupported("expected a plain histogram")
        successes = total = 0
        for word, count in counts.items():
            if (type(word) is not str or len(word) != len(self.order)
                    or set(word) - {"0", "1"} or type(count) is not int or count < 0):
                raise Unsupported("invalid histogram entry")
            total += count
            if all(word[i] == "1" for i in self.positions):
                successes += count
        if not 0 < total <= 2**53:
            raise Unsupported("mass outside profile")
        return Fraction(successes, total)


def _template(profile, bit, quantity, positions, cast):
    table = "histogram" if profile == "basis" else "counts"
    predicate = " and ".join(f'{bit}[{i}] == "1"' for i in positions)
    expr = (f"sum({quantity} for {bit}, {quantity} in {table}.items() if {predicate})"
            f" / sum({table}.values())")
    if cast:
        expr = f"float({expr})"
    return ast.parse(_HEAD + _PRELUDE[profile] + "    return " + expr)


def infer(source, order):
    """Infer an AND by checking the whole AST against a reconstructed derivation."""
    if (type(order) is not tuple or not 1 <= len(order) <= 4096
            or any(type(s) is not str or not s for s in order) or len(set(order)) != len(order)):
        raise Unsupported("expected a nonempty tuple of distinct site names")
    if type(source) is not bytes or len(source) > 4096 or not source.isascii():
        raise Unsupported("expected bounded ASCII module bytes")
    prefix, marker, body = source.partition(b"def compute_observable(")
    profile = _PREFIXES.get(sha256(prefix).hexdigest())
    if not marker or profile is None:
        raise Unsupported("unrecognized enclosing module")
    try:
        tree = ast.parse((marker + body).decode("ascii"))
        last = tree.body[0].body[-1]
        expr = last.value
        cast = isinstance(expr, ast.Call)
        if cast:
            expr = expr.args[0]
        loop = expr.left.args[0].generators[0]
        bit, quantity = (target.id for target in loop.target.elts)
        predicate = loop.ifs[0]
        clauses = predicate.values if isinstance(predicate, ast.BoolOp) else [predicate]
        indices = tuple(c.left.slice.value for c in clauses)
        if (len(indices) not in (1, 2)
                or any(type(i) is not int or not 0 <= i < len(order) for i in indices)
                or len(set(indices)) != len(indices) or bit == quantity
                or "__debug__" in (bit, quantity)):
            raise Unsupported("invalid conjunction")
        expected = _template(profile, bit, quantity, indices, cast)
        if ast.dump(expected) != ast.dump(tree):
            raise Unsupported("unsupported callback")
    except Unsupported:
        raise
    except (SyntaxError, ValueError, TypeError, RecursionError, AttributeError, IndexError) as exc:
        raise Unsupported("malformed or unsupported callback") from exc
    return Inference(sha256(source).hexdigest(), order, tuple(sorted(indices)))


def witness(left, right):
    """Return a one-shot histogram per register order, or None for equal supports."""
    if set(left.order) != set(right.order):
        raise Unsupported("register sets differ")
    if left.support == right.support:
        return None
    excited = left.support if right.support - left.support else right.support
    return tuple({"".join("1" if s in excited else "0" for s in side.order): 1}
                 for side in (left, right))


def replay(path):
    """Additional comparison after qualification.replay validates the evidence."""
    source = Path("qualification/basis_fixture.py").read_bytes()
    payload = json.loads(path.read_bytes())
    if payload["sources"]["qualification/basis_fixture.py"] != sha256(source).hexdigest():
        raise ValueError("source changed since capture")
    seen = 0
    orders = set()
    for scan in payload["scans"]:
        for row, record in zip(scan["rows"], scan["result"]["records"], strict=True):
            result = infer(source, tuple(row["order"]))
            if result.estimate(row["counts"]) != Fraction(record["observable"]):
                raise ValueError("inferred scalar disagrees with captured callback")
            orders.add(result.order)
            seen += 1
    if (seen, len(orders)) != (442, 33):
        raise ValueError("incomplete structural replay")
    print(f"Inferred callback agrees on {seen} captured histograms in {len(orders)} orders")


if __name__ == "__main__":
    replay(Path(sys.argv[1]))
