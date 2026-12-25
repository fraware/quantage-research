# Minimum noiseless probes for positive conjunctions

One unknown target is a **nonempty** set of at most d of the n labelled sites. Its output on a prepared binary string is the AND of its selected bits. All strings are allowed. The probes are fixed before any response. The goal is to distinguish every pair of targets, which is stronger than testing one known reference against all alternatives. This is a finite application of nonadaptive group testing. No novelty claim is made for the constructions.

## Interface

From the repository root, using Python 3.11 or newer, run `python -m unittest phase3.test_separable`. No dependencies outside Python are needed.

```python
from phase3.separable import solve, signatures

r = solve(12, 2, max_nodes=100_000)
print(r.status, r.lower_bound, r.upper_bound, r.nodes)
codes = signatures(12, 2, r.probes)
assert len(set(codes.values())) == len(codes) == 78
```

Site i is bit i counting from the least significant bit. A probe mask selects **zero** sites. Prepare the other sites in one. Each target mask maps to an integer whose bit j is one exactly when the conjunction returns zero on probe j. Thus the signature is the OR of the selected site columns. Any bit set in the XOR of two signatures identifies a distinguishing probe.

## Guarantees and limits

A binary transcript needs at least ceil(log2 M) bits for M distinct targets. For d ≥ 2 the site columns must also form an antichain, since containment would make a pair indistinguishable from a singleton. For m probes a random maximal chain in the Boolean lattice passes through a particular weight-w column with probability 1 / binomial(m,w). These events are disjoint for incomparable columns. Hence n ≤ binomial(m,floor(m/2)).

Single-site zero probes always suffice. For d = 1, use the binary codes 0 through n−1 as columns. The all-zero column is safe because the empty target is excluded. For d = 2 and 10–12 sites, the nine points of the affine plane over F₃ index rows and distinct lines index columns. Each line contains three points. Two other lines cover at most two of these points. For unequal targets choose a line belonging to only one of them. A point on that line outside the opposing union separates the targets.

Search visits row sets in increasing size below the constructive upper bound. Repeated, constant or already uninformative rows cannot occur in a minimum solution. Under permutations of the full site universe, one minimum-weight row can be relabelled to the first mask of that weight. All remaining rows are then visited in increasing (weight, mask) order. A block of still indistinguishable targets larger than two to the power of the remaining row count cannot be resolved. These reductions rely on the unrestricted, permutation-invariant domain.

The solver accepts 1 ≤ d ≤ n ≤ 12. It counts proposed row extensions, including capacity failures, up to 100,000 by default and 1,000,000 maximum. Precomputation is outside the node budget and stores up to 2ⁿ incidence masks of up to 2ⁿ−1 bits each. Search can be combinatorial. A zero budget still returns a construction. An optimal status closes both bounds. A limit status retains a valid probe set and the most recent unexcluded size as lower bound.

| Sites | Maximum order | Lower | Upper | Status with default budget |
|---:|---:|---:|---:|---|
| 5 | 1 | 3 | 3 | optimal |
| 5 | 2 | 5 | 5 | optimal |
| 6 | 2 | 6 | 6 | optimal |
| 12 | 2 | 7 | 9 | limit |

The tests independently evaluate AND outputs, exhaust small row sets through four sites, and check all four-row choices from the thirty nonconstant probes at five sites for d = 2. These are software checks. No stochastic readout guarantee, hardware feasibility, error correction or formal machine proof is implied.

## Stronger independent column search for order two

The general row solver above keeps its original limits. Run `python -m phase3.pair_certificate` for the tighter results. The [frozen output](../runs/20261223-phase-iii/pairs.json) lists preparations in site order, with 0 for an unexcited site. Direct AND evaluation checks every single and pair.

For m preparations, column Cᵢ records the rows on which site i is zero. The zero signatures must all be distinct among columns Cᵢ and unions Cᵢ ∪ Cⱼ. Empty columns are impossible for n ≥ 2 because adding one to another leaves the other unchanged. Each Cᵢ has at least n distinct supersets among these signatures (itself and its n−1 pairs), so its weight is at most m−ceil(log₂ n).

Sort columns by weight and then integer value. Permute the rows so a lightest column is the low-bit prefix of that weight. That column remains first because it is now the smallest integer of its weight. Enumerate extensions in increasing order and remove choices colliding with an existing signature or with another new signature. Such collisions persist in every extension. Stop when too few choices remain. This is exhaustive modulo the stated symmetry. Restricting to fewer columns or padding with duplicate rows preserves separation, so excluding m rows at n sites also excludes every smaller design for every larger register.

| n sites | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum pure preparations | 2 | 3 | 4 | 5 | 6 | 6 | 7 | 7 | 8 | 8 | 8 |

In particular, no seven-row design exists for ten sites. Eight rows work for twelve. These are finite exhaustive computer results, not Lean certificates. The independently implemented exploratory C++ search visited 94,342 non-root nodes on the (7,10) exclusion, agreeing with the Python count of 94,343 including the root. The density observable adds no probe here because a nonconstant preparation gives it a nonbinary value.
