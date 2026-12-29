"""Block lifting for arbitrary widths. All intervals are half-open."""
from functools import lru_cache
from itertools import combinations_with_replacement

from phase5.general import bounds, identify
from phase5.twins import construct, next_capacity


def seed(n):
    """Return guaranteed depth, seed depth, seed width and local bit count."""
    low, _ = bounds(n)
    width = 1
    choices = []
    for h in range(21):
        if h:
            width = next_capacity(width, h)
        bits = ((n-1)//width).bit_length()
        choices.append((h+2*bits, h, width, bits))
        if h >= low:
            break
    return min(choices)


@lru_cache(maxsize=3)
def _plan(depth, width):
    return construct({depth: width})


def locate(n, contained):
    """Identify a promised support without allocating n sites.

    The query is a sorted tuple of disjoint half-open index intervals. The
    oracle must return a Boolean indicating containment in their union.
    Return ordered endpoints with repetition for a singleton.
    """
    _, h, width, bits = seed(n)
    size = 1 << bits
    plan = _plan(h, width)
    order = list(range(width))
    live = list(combinations_with_replacement(order, 2))

    def ask(intervals):
        intervals = tuple(sorted((a, min(b, n)) for a, b in intervals if a < n))
        reply = contained(intervals)
        if type(reply) is not bool:
            raise TypeError("expected Boolean containment response")
        return reply

    while len(live) > 1:
        neighbors = {i: set() for i in order}
        for a, b in live:
            neighbors[a].add(b)
            neighbors[b].add(a)
        groups = {}
        for i in order:
            if neighbors[i]:
                groups.setdefault(frozenset(neighbors[i]), []).append(i)
        rows = tuple(sum(1 << j for j, g in enumerate(groups.values()) if g[0] in adj)
                     for adj in groups)
        sizes = tuple(map(len, groups.values()))
        chosen = plan[rows, sizes, h]
        included, excluded = [], []
        for g, count in zip(groups.values(), chosen, strict=True):
            included.extend(g[:count])
            excluded.extend(g[count:])
        response = ask((i*size, (i+1)*size) for i in included)
        selected = set(included)
        live = [(a, b) for a, b in live if ((a in selected and b in selected) == response)]
        order = included if response else included + excluded
        h -= 1

    a, b = live[0]
    if b*size >= n:
        raise ValueError("reply identifies a padding block")
    if a == b:
        base = a*size
        i, j = identify(min(n-base, size), lambda x, y: ask([(base+x, base+y+1)]))
        return base+i, base+j

    def find(block, other):
        lo, hi = block*size, min(n, (block+1)*size)
        while hi-lo > 1:
            mid = (lo+hi)//2
            if ask([(lo, mid), (other*size, (other+1)*size)]):
                hi = mid
            else:
                lo = mid
        return lo
    return find(a, b), find(b, a)
