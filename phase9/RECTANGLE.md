# Complete rectangles through dyadic row capacities

[Chang and Hwang (1981)](https://doi.org/10.1137/0602005) proved that two disjoint sets of sizes m,n, each containing exactly one defective, require exactly ⌈log₂(mn)⌉ binary group tests in the worst case when both are nonempty. Asking whether the edge lies in a selected rectangle is equivalent to asking whether the complementary pool contains a defective, with the answer inverted. The paper's proof lifts a strategy by expanding columns on a distinguished path and transferring capacity to row-distinct residuals. The argument here reorganizes that idea around a single forward invariant. The rectangle theorem is classical. No claim of originality is made for this proof.

## Invariant

Think of the unknown pair as one row and one column. Each physical row has a numerical rank and each physical column has a numerical slot. Ranks and slots together must distinguish all live pairs. Slots need not be unique across different rows. This distinction lets one reuse a slot after an answer. Rankings are functions of one physical endpoint alone, so tests on row rank and column slot can be implemented by one mask on their disjoint physical label ranges.

At budget P=2^h use a covering shape with m rows. First q rows may use slots [0,d), where d is a power of two. All m rows may use slots [d,d+n), with n<d. The cover has capacity qd+mn ≤ P, and arbitrary holes are allowed. A complete rectangle starts with q=0 and d=2P. The empty family is trivial.

**Coding lemma.** Assign consecutive blocks of dyadic widths to rows, widest first. Every block starts on a multiple of its width. Until a block fills a whole current interval, its midpoint cannot cut through a block. Indeed every live width divides half the current interval. A split by row rank therefore separates the halves. Once one row fills the interval, binary search by column slot finishes. This argument also handles empty blocks. The Lean proof uses strictly ordered, aligned block starts and requires the fit condition only for occupied rows.

## Induction

With n=0 apply the coding lemma. With n=P and n>0 there can be only one row and q=0, so use binary search. At P=1 the capacity condition implies at most one live pair. In the remaining cases let B=P/2.

If qd>B, then d≤B because q≥1, mn>0 and d is dyadic. Select slots [0,d) on the last B/d of the q long rows. The affirmative child has capacity B and is solved by the coding lemma. The other child retains the original indexing, reducing q by B/d and the cover by B.

If qd≤B, take D the greatest power of two ≤n. It satisfies D≤B, 2D≤d and D≤n<2D. Set

    k = min(m−q, (B−qd)/D).

The quotient is an integer because D divides both d and B. Select the first q and last k rows and slots [D,d+D). Renumber slots by keeping those below d unchanged and subtracting d from the others.

* On yes, the first q rows have d slots and the last k have D. Their combined capacity is qd+kD≤B. Renumber the last k rows consecutively after the first q and apply the coding lemma.
* On no, use q′=m−k, d′=D and n′=n−D. In the first q rows the new low slots come from old slots [0,D). In the next m−k−q rows they come from [d,d+D). In the last k rows no low slots survive. This proves injectivity within each row. The new capacity is mn−kD. If qd+kD=B it is at most B by the original bound. Otherwise k=m−q, giving new capacity qD+m(n−D)≤(qd+mn)/2 by 2D≤d and n≤2D.

Each recursive call consumes a question. The lower bound for a complete rectangle follows from the count of distinct pairs.

## Formal boundary

[Rectangle.lean](../formal/Rectangle.lean) works in the labelled decision-tree semantics of phase VIII. The result named rectangles supplies the missing input to Clique.completion, and completion then gives the reserve bound without a supplied rectangle oracle. [RectangleCount.lean](../formal/RectangleCount.lean) counts distinct pairs on translated coordinate intervals and derives the converse by induction on tree height. Its theorem optimal states that a labelled rectangle is feasible at depth h if and only if a·q ≤ 2^h, including empty rectangles. The historical comparison above is a written argument. The proof does not extract a runtime generator or certify a separate Python implementation.
