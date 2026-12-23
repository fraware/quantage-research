"""Exact minimax comparison of graph edge searches with one protected label.

All questions are containment masks. The auxiliary vertex, when protected,
must belong to every mask. Only the unrestricted solver may omit it.
"""
from functools import lru_cache
from itertools import combinations, product
import json

# (number of surviving singleton sites, sizes of three groups,
#  internal clique flags, AB/AC/BC joins between groups).
# Each singleton site is universal. The auxiliary vertex is last.
CASES = (
    (2, (4, 4, 0), (1, 1, 0), (0, 0, 0)),
    (2, (4, 8, 0), (1, 1, 0), (0, 0, 0)),
    (2, (4, 13, 0), (1, 1, 0), (0, 0, 0)),
    (2, (8, 11, 0), (1, 1, 0), (0, 0, 0)),
    (2, (4, 20, 0), (1, 1, 0), (0, 0, 0)),
    (1, (5, 6, 6), (1, 0, 0), (0, 0, 1)),
    (3, (2, 4, 4), (0, 1, 1), (1, 1, 0)),
    (1, (3, 5, 5), (0, 0, 1), (1, 0, 1)),
)


def instance(case):
    """Expand a case to distinct unordered edges and its auxiliary label."""
    a, sizes, diag, joins = case
    d = a + sum(sizes)
    group = [-1]*a + [g for g,n in enumerate(sizes) for _ in range(n)]
    cross = dict(zip(combinations(range(3), 2), joins, strict=True))
    edges = set()
    for i,j in combinations(range(d+1), 2):
        if i < a:
            edges.add((i,j))
        elif j < d:
            x,y = group[i],group[j]
            if (diag[x] if x == y else cross[x,y]):
                edges.add((i,j))
    return frozenset(edges), d


def _groups(edges, fixed):
    """Only group vertices whose transposition is an actual automorphism."""
    neighbors = {}
    for i,j in edges:
        neighbors.setdefault(i,set()).add(j)
        neighbors.setdefault(j,set()).add(i)
    groups = []
    for i in sorted(neighbors):
        for group in groups:
            j = group[0]
            if fixed not in (i,j) and neighbors[i]-{j} == neighbors[j]-{i}:
                group.append(i)
                break
        else:
            groups.append([i])
    return groups


def _cuts(edges, fixed, half):
    groups = _groups(edges, fixed)
    ranges = [(1,) if g[0] == fixed else range(len(g)+1) for g in groups]
    candidates = []
    for sizes in product(*ranges):
        chosen = {v for group,n in zip(groups,sizes,strict=True) for v in group[:n]}
        if fixed is not None:
            chosen.add(fixed)
        yes = frozenset((i,j) for i,j in edges if i in chosen and j in chosen)
        if yes and yes != edges and max(len(yes),len(edges)-len(yes)) <= half:
            mask = sum(1 << i for i in chosen)
            candidates.append((abs(2*len(yes)-len(edges)),mask,yes))
    return sorted(candidates)


def optimal_test(edges, fixed=None, *, affirmative_only=False):
    """Return a preorder witness at the counting bound or None if impossible.

    Exponential worst case. The optional relaxation keeps only the affirmative
    subtree plus the negative child's capacity. A positive relaxed result is
    merely a chain. A negative result still certifies impossibility.
    """
    if fixed is not None and (type(fixed) is not int or fixed < 0):
        raise ValueError("invalid protected label")
    edges = frozenset(edges)
    if not edges or any(type(i) is not int or type(j) is not int or not 0 <= i < j
                        for i,j in edges):
        raise ValueError("expected nonempty simple edges in increasing order")

    @lru_cache(None)
    def visit(live,h):
        if len(live) == 1:
            return ()
        if len(live) > (1 << h):
            return None
        for _,mask,yes in _cuts(live,fixed,1 << (h-1)):
            a = visit(yes,h-1)
            if a is not None:
                b = () if affirmative_only else visit(live-yes,h-1)
                if b is not None:
                    return (mask,)+a+b
        return None

    result = visit(edges,(len(edges)-1).bit_length())
    visit.cache_clear()
    return result


def height(edges, masks, fixed=None):
    """Replay concrete answers without quotient or search logic."""
    tokens = iter(masks)

    def visit(live):
        if len(live) == 1:
            return 0
        mask = next(tokens,None)
        if type(mask) is not int or mask < 0 or fixed is not None and not mask>>fixed & 1:
            raise ValueError("illegal or missing question")
        children = [[],[]]
        for i,j in live:
            children[(mask >> i) & (mask >> j) & 1].append((i,j))
        if not all(children):
            raise ValueError("empty child")
        return 1+max(visit(children[1]),visit(children[0]))

    if not edges:
        raise ValueError("empty input")
    result = visit(edges)
    if list(tokens):
        raise ValueError("unused questions")
    return result


def classify(edges, dummy):
    """Exact (classical, protected) depths by the one-extra-question theorem."""
    graph = frozenset(edges)
    k = (len(graph)-1).bit_length()
    if optimal_test(graph,dummy) is not None:
        return k,k
    return (k if optimal_test(graph) is not None else k+1), k+1


def audit():
    results = []
    for case in CASES:
        edges,dummy = instance(case)
        h = (len(edges)-1).bit_length()
        unrestricted = optimal_test(edges)
        if unrestricted is None or height(edges,unrestricted) != h:
            raise AssertionError("missing classical upper witness")
        if optimal_test(edges,dummy,affirmative_only=True) is not None:
            raise AssertionError("chain exclusion failed")
        cuts = _cuts(edges,dummy,1 << (h-1))
        results.append(dict(case=case, supports=len(edges), allowed_first_sizes=sorted(
            {len(yes) for _,_,yes in cuts}), classical=h, protected=h+1,
            classical_preorder=unrestricted))
    return results


if __name__ == "__main__":
    print(json.dumps(audit(),sort_keys=True))
