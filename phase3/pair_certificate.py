"""Small exact union-code certificates, independent of the row solver."""
from itertools import combinations
from math import comb


# Each site has one column. A set bit switches the site off on that row.
CODES = {
    6: (3, 12, 48, 21, 26, 38, 41),
    7: (3, 5, 9, 18, 36, 72, 56, 84, 98),
    8: (3, 12, 48, 192, 21, 42, 70, 88, 97, 137, 146, 164),
}


def exclude(m, n):
    """Enumerate all families up to a row permutation taking a lightest
    column to a prefix. A depth-first node is a valid partial family.
    Only the small negative instances in this certificate are supported.
    """
    if (m, n) not in {(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 8), (7, 10)}:
        raise ValueError("outside audited search scope")
    if n + comb(n, 2) > 2**m:
        return 0
    # The n distinct unions containing a given column include the column
    # itself, so at least ceil(log2 n) bits must be free.
    cap = m - (n-1).bit_length()
    columns = sorted((i for i in range(1, 1 << m) if i.bit_count() <= cap),
                     key=lambda x: (x.bit_count(), x))
    visited = 0

    def search(prefix, used, choices):
        nonlocal visited
        visited += 1
        if len(prefix) == n:
            raise AssertionError(f"lower bound refuted by {prefix}")
        for pos, x in enumerate(choices):
            if len(choices)-pos < n-len(prefix):
                break
            if not prefix and x & (x+1):
                continue
            extended = prefix + (x,)
            occupied = used | {x} | {x | c for c in prefix}
            remaining = []
            for y in choices[pos+1:]:
                # All earlier unions were already distinct. The only possible
                # collisions now involve y, or a previous site paired with y.
                fresh = {y} | {y | c for c in extended}
                if len(fresh) == len(extended)+1 and fresh.isdisjoint(occupied):
                    remaining.append(y)
            search(extended, occupied, remaining)

    search((), set(), columns)
    return visited


def certificate():
    exclusions = {}
    designs = {}
    for m, n in [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 8), (7, 10)]:
        exclusions[f"{m}x{n}"] = exclude(m, n)
    for n in range(2, 13):
        m = n if n <= 6 else 6 if n == 7 else 7 if n <= 9 else 8
        code = CODES[m][:n] if n > 6 else tuple(1 << i for i in range(n))
        rows = ["".join("0" if c & (1 << j) else "1" for c in code) for j in range(m)]
        signatures = {tuple(all(r[i] == "1" for i in group) for r in rows)
                      for size in (1, 2) for group in combinations(range(n), size)}
        if len(signatures) != n + comb(n, 2):
            raise AssertionError("colliding signatures")
        designs[n] = rows
    return dict(excluded_nodes=exclusions, designs=designs)


if __name__ == "__main__":
    import json
    print(json.dumps(certificate(), indent=2))
