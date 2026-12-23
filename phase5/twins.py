"""Constructive paired decision trees for one or two active sites.

A surviving singleton is a loop and a doubleton is an undirected edge.
Group identical adjacency rows. Each state stores those rows as bitmasks
on the groups, as well as each group's size. Searches here seek witnesses
only. Failure under the split restriction is never a lower bound.
"""
from bisect import bisect_left, bisect_right
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
import json
from math import isqrt


def triangular(n):
    return n * (n + 1) // 2


def next_capacity(previous, depth):
    """Necessary upper bound on width from the all-positive branch."""
    limit = triangular(previous) + (1 << (depth - 1))
    return (isqrt(8 * limit + 1) - 1) // 2


def _reduce(rows, sizes):
    """Drop empty groups and isolated vertices, then merge equal rows."""
    active = sum((size > 0) << i for i, size in enumerate(sizes))
    groups = {}
    for i, (row, size) in enumerate(zip(rows, sizes, strict=True)):
        row &= active
        if row and size:
            groups.setdefault(row, [i, 0])[1] += size
    representatives = [i for i, _ in groups.values()]
    masks = tuple(sum(((row >> i) & 1) << j for j, i in enumerate(representatives))
                  for row in groups)
    return masks, tuple(size for _, size in groups.values())


def _branches(rows, sizes, selected):
    """A yes retains the selected subgraph. A no deletes its edges and loops."""
    yes = _reduce(rows, selected)
    other = tuple(w - x for w, x in zip(sizes, selected, strict=True))
    shifted = tuple(row << len(rows) for row in rows)
    # First the selected groups, then their complements.
    no = _reduce(shifted + tuple(r | s for r, s in zip(rows, shifted)), selected + other)
    return yes, no


def _count(rows, sizes):
    return sum(w * (sum(v for j, v in enumerate(sizes) if row >> j & 1)
                    + (row >> i & 1))
               for i, (row, w) in enumerate(zip(rows, sizes))) // 2


def _moves(rows, sizes, total, half):
    """Try all queries splitting at most two twin classes, balanced first.

    Once unsplit classes are assigned, the induced edge count is a degree-two
    polynomial in the selected sizes of the two remaining groups.
    """
    moves = []
    indices = range(len(rows))
    eligible = [i for i in indices if sizes[i] > 1]
    for k in range(min(2, len(eligible)) + 1):
        for split in combinations(eligible, k):
            for fixed in product(*((0,) if i in split else (0, sizes[i]) for i in indices)):
                base = _count(rows, fixed)
                if base > half:
                    continue
                terms = []
                for i in split:
                    degree = sum(v for j, v in enumerate(fixed) if rows[i] >> j & 1)
                    diagonal = rows[i] >> i & 1
                    terms.append([(x, x * degree + diagonal * triangular(x))
                                  for x in range(1, sizes[i])])
                cross = k == 2 and rows[split[0]] >> split[1] & 1
                # The last free coordinate contributes a monotone quadratic.
                # Binary search avoids scanning infeasible rectangles.
                lo, hi = max(1, total-half), min(total-1, half)
                if k == 0:
                    if lo <= base <= hi:
                        moves.append((abs(total-2*base), 0, fixed))
                    continue
                for x, add in terms[0] if k == 2 else [(0, 0)]:
                    def score(entry):
                        return base + add + entry[1] + (x*entry[0] if cross else 0)
                    last = terms[-1]
                    begin = bisect_left(last, lo, key=score)
                    end = bisect_right(last, hi, key=score)
                    for item in last[begin:end]:
                        query = list(fixed)
                        if k == 2:
                            query[split[0]] = x
                        query[split[-1]] = item[0]
                        moves.append((abs(total-2*score(item)), k, tuple(query)))
    for _, _, query in sorted(moves):
        yield query


def construct(widths):
    """Build a shared decision DAG for the supplied depth-to-width mapping."""
    plan = {}

    @lru_cache(None)
    def visit(rows, sizes, depth):
        edges = _count(rows, sizes)
        if edges <= 1:
            return True
        if edges > 1 << depth:
            return False
        for query in _moves(rows, sizes, edges, 1 << (depth-1)):
            yes, no = _branches(rows, sizes, query)
            if visit(*yes, depth-1) and visit(*no, depth-1):
                plan[rows, sizes, depth] = query
                return True
        return False

    for depth, width in widths.items():
        if not visit((1,), (width,), depth):
            raise RuntimeError(f"no witness found for {width} at depth {depth}")
    return plan


def replay(plan, width, depth):
    """Check every labelled support independently of quotient transitions.

    Rebuild adjacency sets from concrete survivors at each node. Hash concrete
    queries in preorder with explicit leaf supports to commit to the tree.
    """
    digest = sha256()
    leaves = Counter()

    def walk(order, supports, remaining):
        if len(supports) == 1:
            leaves[depth-remaining] += 1
            digest.update(f"L{supports[0]}\n".encode())
            return
        if not supports or remaining <= 0:
            raise ValueError("empty child or unresolved leaf")
        adjacency = {i: set() for i in order}
        for i, j in supports:
            adjacency[i].add(j)
            adjacency[j].add(i)
        groups = {}
        for i in order:
            if adjacency[i]:
                groups.setdefault(frozenset(adjacency[i]), []).append(i)
        rows = tuple(sum(1 << j for j, group in enumerate(groups.values())
                         if group[0] in neighbors) for neighbors in groups)
        sizes = tuple(map(len, groups.values()))
        query = plan[rows, sizes, remaining]
        selected, rejected = [], []
        for group, x in zip(groups.values(), query, strict=True):
            if type(x) is not int or not 0 <= x <= len(group):
                raise ValueError("invalid query multiplicity")
            selected.extend(group[:x])
            rejected.extend(group[x:])
        digest.update(f"Q{selected}\n".encode())
        ones = set(selected)
        yes, no = [], []
        for i, j in supports:
            (yes if i in ones and j in ones else no).append((i, j))
        walk(selected, yes, remaining-1)
        walk(selected + rejected, no, remaining-1)

    sites = range(width)
    walk(sites, list(combinations_with_replacement(sites, 2)), depth)
    if sum(leaves.values()) != triangular(width):
        raise ValueError("incomplete coverage")
    return dict(width=width, leaves=dict(sorted(leaves.items())), tree_sha256=digest.hexdigest())


def audit(limit=20):
    """A constructive capacity match at depth h covers all smaller widths."""
    if type(limit) is not int or not 0 <= limit <= 20:
        raise ValueError("audited depths are 0..20")
    widths = {0: 1}
    for depth in range(1, limit+1):
        widths[depth] = next_capacity(widths[depth-1], depth)
    plan = construct(widths)
    return {h: replay(plan, w, h) for h, w in widths.items()}


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
