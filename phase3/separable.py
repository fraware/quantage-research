"""Small exact nonadaptive separator for Boolean positive conjunctions."""
from dataclasses import dataclass
from itertools import combinations
from math import comb
from typing import Literal

MAX_SITES = 12
MAX_NODES = 1_000_000


@dataclass(frozen=True)
class Result:
    """Masks indicate sites prepared in zero. All other sites are one."""

    status: Literal["optimal", "limit"]
    probes: tuple[int, ...]
    lower_bound: int
    nodes: int

    @property
    def upper_bound(self) -> int:
        return len(self.probes)


def family(n: int, d: int) -> tuple[int, ...]:
    """Nonempty subsets of n sites of cardinality at most d, as bit masks."""
    if type(n) is not int or type(d) is not int or not 1 <= d <= n <= MAX_SITES:
        raise ValueError(f"require integers 1 <= d <= n <= {MAX_SITES}")
    return tuple(sum(1 << site for site in group)
                 for size in range(1, d + 1)
                 for group in combinations(range(n), size))


def signatures(n: int, d: int, probes: tuple[int, ...]) -> dict[int, int]:
    """Map conjunction mask to the bit mask of experiments returning zero."""
    targets = family(n, d)
    if any(type(p) is not int or not 0 <= p < 1 << n for p in probes):
        raise ValueError("invalid zero-site mask")
    return {t: sum(1 << i for i, p in enumerate(probes) if p & t) for t in targets}


def _lower(n: int, d: int, size: int) -> int:
    bits = (size - 1).bit_length()
    if d >= 2:
        # Distinguishing {i,j} from both singletons requires incomparable columns.
        while comb(bits, bits // 2) < n:
            bits += 1
    return bits


def _upper(n: int, d: int) -> tuple[int, ...]:
    if d != 2 or n <= 9:
        return tuple(1 << i for i in range(n))
    # Columns are distinct lines of the affine plane over F_3. Any two
    # other lines cover at most two of the three points in a column.
    points = tuple((x, y) for x in range(3) for y in range(3))
    lines = [{(a, y) for y in range(3)} for a in range(3)]
    lines.extend({(x, (m*x + b) % 3) for x in range(3)}
                 for m in range(3) for b in range(3))
    return tuple(sum(1 << i for i, line in enumerate(lines[:n]) if point in line)
                 for point in points)


def solve(n: int, d: int, *, max_nodes: int = 100_000) -> Result:
    """Find a minimum probe set or give certified bounds on budget exhaustion.

    A node is a proposed additional row, including those rejected by capacity.
    The site limit bounds initialization and per-node costs independently.
    """
    targets = family(n, d)
    if type(max_nodes) is not int or not 0 <= max_nodes <= MAX_NODES:
        raise ValueError(f"max_nodes must be an integer in [0, {MAX_NODES}]")
    lower = _lower(n, d, len(targets))
    if d == 1:
        # Columns encode 0,...,n-1. Empty target is explicitly excluded.
        code = tuple(sum(1 << i for i in range(n) if i & (1 << j))
                     for j in range(lower))
        return Result("optimal", code, lower, 0)
    incumbent = _upper(n, d)
    if lower == len(incumbent):
        return Result("optimal", incumbent, len(incumbent), 0)

    # A row splits the target universe according to whether the target
    # intersects its zero-set. Constant rows can always be omitted.
    all_targets = (1 << len(targets)) - 1
    if not max_nodes:
        return Result("limit", incumbent, lower, 0)
    # A probe's target incidence is the bitwise OR of site incidences.
    columns = [sum(1 << j for j, t in enumerate(targets) if t & (1 << s))
               for s in range(n)]
    masks = [0]
    split = {}
    for p in range(1, (1 << n) - 1):
        mask = masks[p & (p - 1)] | columns[(p & -p).bit_length() - 1]
        masks.append(mask)
        if mask and mask != all_targets:
            split[p] = mask
    rows = sorted(split, key=lambda p: (p.bit_count(), p))
    nodes = 0

    class Exhausted(Exception):
        pass

    def visit(blocks: tuple[int, ...], start: int, left: int,
              chosen: tuple[int, ...]) -> tuple[int, ...] | None:
        nonlocal nodes
        if not blocks:
            return chosen
        if not left:
            return None
        capacity = 1 << (left - 1)
        for i in range(start, len(rows) - left + 1):
            p = rows[i]
            # By site symmetry the smallest row can be made a low-bit prefix.
            if not chosen and p & (p + 1):
                continue
            if nodes >= max_nodes:
                raise Exhausted
            nodes += 1
            ambiguous = []
            useful = False
            for block in blocks:
                a = block & split[p]
                b = block ^ a
                if a.bit_count() > capacity or b.bit_count() > capacity:
                    break
                useful |= bool(a and b)
                if a & (a - 1):
                    ambiguous.append(a)
                if b & (b - 1):
                    ambiguous.append(b)
            else:
                if useful:
                    answer = visit(tuple(ambiguous), i + 1, left - 1, chosen + (p,))
                    if answer is not None:
                        return answer
        return None

    for size in range(lower, len(incumbent)):
        try:
            probes = visit((all_targets,), 0, size, ())
        except Exhausted:
            return Result("limit", incumbent, size, nodes)
        if probes is not None:
            return Result("optimal", probes, len(probes), nodes)
    return Result("optimal", incumbent, len(incumbent), nodes)
