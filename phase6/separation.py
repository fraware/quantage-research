"""Small labelled certificates separating two reachable residual games.

All masks identify the set on which both endpoints must lie. Under the
singleton/pair restriction bit 10 must be included in every such mask.
"""
from itertools import combinations, product
import json

DUMMY = 10
A = range(2)
B = range(2, 6)
C = range(6, 10)
# Internal vertices in preorder, containment child before its complement.
# A leaf consumes no token. No outside solver or search is used in replay.
CLASSICAL = (
    223, 79, 77, 69, 5, 9, 7, 3, 10, 23, 17, 18, 131, 129, 24,
    383, 47, 35, 33, 36, 259, 257, 48, 707, 515, 513, 576, 896, 384, 1025,
)
RESTRICTED = (
    1025, 1247, 1118, 1038, 1030, 1026, 1034, 1046, 1042, 1048,
    1055, 1031, 1027, 1033, 1155, 1153, 1089, 1327, 1059, 1057,
    1068, 1060, 1281, 1651, 1539, 1537, 1072, 1472, 1344, 1664,
)


def residual():
    """Replay the common transcript and check its survivor characterization."""
    full = {frozenset(e) for e in combinations(range(DUMMY + 1), 2)}
    live = full.copy()
    for b, c in product(B, C):
        live = {edge for edge in live if not edge <= {b, c, DUMMY}}
    expected = {e for e in full if e.intersection(A) or e <= set(B) or e <= set(C)}
    if live != expected or len(live) != 31:
        raise ValueError("unexpected residual family")
    return live


def replay(masks, *, restricted):
    """Check legal, proper splits, complete coverage and exact witness depth."""
    live = residual()
    if len(masks) != len(live) - 1:
        raise ValueError("wrong number of internal vertices")
    tokens = iter(masks)

    def visit(edges):
        if len(edges) == 1:
            return 0
        mask = next(tokens, None)
        if type(mask) is not int or not 0 <= mask < 2**(DUMMY + 1):
            raise ValueError("missing or malformed query")
        if restricted and not mask & (1 << DUMMY):
            raise ValueError("dummy excluded from restricted containment query")
        selected = {i for i in range(DUMMY + 1) if mask & (1 << i)}
        yes = {e for e in edges if e <= selected}
        if not yes or yes == edges:
            raise ValueError("uninformative query")
        # Evaluation order matters for preorder decoding.
        left = visit(yes)
        right = visit(edges - yes)
        return 1 + max(left, right)

    return visit(live)


def audit():
    """Combine upper witnesses with independent lower bounds on both depths."""
    live = residual()
    sizes = {sum(edge <= {DUMMY, *sites} for edge in live)
             for k in range(DUMMY + 1) for sites in combinations(range(DUMMY), k)}
    if sizes.intersection({15, 16}):
        raise ValueError("restricted depth-five obstruction failed")
    classical = replay(CLASSICAL, restricted=False)
    restricted = replay(RESTRICTED, restricted=True)
    lower = (len(live)-1).bit_length()
    if (classical, restricted) != (lower, lower+1):
        raise ValueError("bounds do not meet")
    return dict(survivors=len(live), restricted_sizes=sorted(sizes),
                classical_depth=classical, restricted_depth=restricted)


if __name__ == "__main__":
    print(json.dumps(audit(), sort_keys=True, indent=2))
