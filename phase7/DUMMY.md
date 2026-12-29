# When does protecting one label cost a question?

A nonempty finite simple graph on labels V carries m candidate edges. A deterministic binary question asks whether both endpoints lie in Q. In the protected game every Q must contain d. For the [reachable residuals](../phase6/SEPARATION.md), the edges touching d encode singleton hypotheses. All results below use exact answers and worst-case depth.

## At most one extra question, even on arbitrary residuals

Let K = ⌈log₂ m⌉. Both optima lie in {K, K+1}. Counting gives the lower bound. To construct the upper bound, repeatedly delete a maximum-degree **real** vertex in the remaining graph, counting its edge to d if present. Stop when no edges remain and put d last. Let wᵢ be the degree at deletion i. The positive wᵢ decrease weakly since removing vertices never increases a degree. They sum to m because deletion i owns exactly the edges whose earlier endpoint is i.

Round wᵢ up to the next weakly larger power of two bᵢ. Use H = ⌈log₂ Σ bᵢ⌉ ≤ K+1 because Σ bᵢ < 2m. Place consecutive blocks of widths bᵢ starting at zero inside the 2ᴴ leaves of a complete binary tree. Every earlier width is a multiple of the current width. Each block thus forms one subtree rooted at depth H − log₂ bᵢ. Locate the block by threshold comparisons on the earlier endpoint, skipping vacuous splits. Such comparisons are containment tests on suffixes, which include d. Inside a block, the earlier endpoint is known. Its wᵢ later neighbors can be identified in at most log₂ bᵢ further questions by binary splitting. Include the known endpoint and put d on the affirmative side whenever still a candidate, adding it harmlessly otherwise. This also covers m = 1. In particular Σ bᵢ ≤ 2ᴷ certifies equality at K under protection.

[Damaschke (1994)](https://doi.org/10.1016/0166-218X%2892%2900120-B) established the classical unrestricted plus-one bound. The argument here maintains a prescribed label throughout. [Gerzen (2009)](https://doi.org/10.1016/j.disc.2008.01.055) treats a different restriction on the size of test sets. This targeted comparison does not establish priority.

## Exact recursive characterization by vertex boundaries

Adjoin a formal isolated symbol ★ to V, writing W for the augmented set. For a live edge set F and a nonempty proper subset A, let S be the endpoints of A. Consider only A = F[S], the edges induced by S. Define ∂₊S as the vertices outside S adjacent in F to a member of S.

Compute Pₕ(F) on the same W in every recursive call. Return W if |F| ≤ 1 and ∅ if |F| > 2ʰ. Otherwise take

    Pₕ(F) = ⋃ₐ ((W ∖ ∂₊S) ∩ Pₕ₋₁(A) ∩ Pₕ₋₁(F ∖ A))

over the indicated induced subsets with both child sizes at most 2ʰ⁻¹. The union over no subsets is empty.

Indeed every mask producing A must include S and avoid ∂₊S. Conversely adding any **one** label outside this boundary to S realizes A exactly. Hence the first factor is precisely the set of individually protectable labels at this split. Intersecting both child sets maintains that label after either answer. Induction proves the characterization, since a vacuous question may always be deleted. Different labels may require different trees.

**Strict loss occurs exactly when ★ belongs to Pₖ(F) and d does not**, with k = K. The isolated label imposes no restriction. If ★ fails, both depths are K+1 by the upper bound. This finite structural test can be exponential. It gives no closed formula for the full-register thresholds.

The implementation evaluates membership for one label at a time by enumerating inducing masks. It groups vertices only when their transposition preserves all edges and fixes the protected label. Permutations within such groups preserve both subgames, so one representative per selected count suffices. Concrete witnesses use integer bit masks in preorder with the affirmative subtree first.

## Obstructions beyond the first question

Dropping the negative subtree while retaining its size constraint gives a necessary chain of nested affirmative induced graphs. Its failure excludes a tree. For a surviving singleton group of size a joined to two disjoint loopless cliques of sizes b,c, a protected mask selecting x,y,z real sites has mass

    f(x,y,z) = x(x+1)/2 + x(y+z) + y(y−1)/2 + z(z−1)/2.

Starting from (a,b,c), replace each count by a weakly smaller count until mass one. At height h each new mass and the mass discarded must lie between 1 and 2ʰ⁻¹, then decrease h by one. This count test is exact for chain existence since each nested choice is realizable by taking subsets of the three groups.

| a,b,c | m | Protected first masses meeting capacity | Classical | Protected |
|---|---:|---|---:|---:|
| 2,4,4 (phase VI) | 31 | none | 5 | 6 |
| 2,4,8 | 61 | 29–32 | 6 | 7 |
| 2,4,13 | 121 | 57–59, 61–62 | 7 | 8 |
| 2,8,11 | 124 | 60–62, 64 | 7 | 8 |
| 2,4,20 | 247 | 120–124, 126–127 | 8 | 9 |

Every row fails the protected chain test at K. Each unrestricted tree replays at K. The last four rows show why a feasible first split alone cannot settle the issue.

Three more examples have 64 edges and depths (6,7), with no protected half split. Write + for disjoint union, ∨ for complete join, K for clique and I for independent set. The loopless part, joined to all a surviving singleton sites, is respectively

- a = 1 with K₅ + (I₆ ∨ I₆)
- a = 3 with I₂ ∨ (K₄ + K₄)
- a = 1 with I₅ ∨ (I₃ + K₅).

In contrast a = 8 with I₄ ∨ I₅ gives 128 edges, a classical half split and no protected half split, yet both depths are eight. This control requires checking classical completion. Every example is reachable by negative answers on the missing singleton and missing loopless pair supports. Occurrence on an optimal full-register path remains unproved.

## Reproduction

Run from the repository root with Python 3.10+ and the standard library.

    python -m phase7.dummy
    python -m unittest phase7.test_dummy

The first command emits all eight unrestricted witnesses and checks chain exclusions. Tests separately evaluate chains using integer counts and compare both optima against uncompressed minimax on all 63 nonempty labelled graphs on four vertices with each of four protected labels. These examples were selected by exploratory search. There is no prevalence estimate, infinite family claim or Lean certification here.
