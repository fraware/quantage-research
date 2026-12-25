# Formal scope of phase VIII

The [Lean workflow](../.github/workflows/phase8.yml) compiles against the repository toolchain using Std and the local modules below. The audited theorems use only standard Lean logical axioms. The declaration types matter as much as the printed axioms. A quantified premise about a class of decision trees remains an obligation even when it introduces no axiom.

## Two equivalent encodings used in the arguments

[Protected](../formal/Protected.lean) works on a family of candidate pairs and a mask. With a protected vertex, every query must contain it. Edges to that vertex encode singleton hypotheses. The boundary lemma requires that edges be loopless. The region recurrence characterizes the existence of a tree of height at most h and gives strict loss at any given unrestricted optimum. It does not prove the separate plus-one bound or verify the Python solver. The recurrence permits redundant questions and empty branches.

[Residual](../formal/Residual.lean) reuses the same tree semantics with no extra vertex. A singleton appears directly as a loop. The proof of boundary realization for loopless graphs is not used on these loops. R(l,a,b) orders each pair by its two labels and shifts the underlying interval by l. Tree restriction, joining the children, the one-target base case, a suffix query and a prefix query are proved on the labels themselves.

## Growth

[Growing](../formal/Growing.lean) proves that the potential bound gives a finite decomposition certificate for every a,b,h. This is unconditional. Residual.concrete turns that certificate into actual feasible trees assuming two terminal results.

* Every complete rectangle fits a budget containing at least its cardinality. This is the [two disjoint sets theorem](https://doi.org/10.1137/0602005).
* A looped clique fits when the budget is at least twice its cardinality. The [ordered construction](../phase7/DUMMY.md) gives this in writing.

[Clique](../formal/Clique.lean) discharges the second premise using a suffix split on the smaller endpoint and then identifying the other endpoint in a star. For an odd budget exponent it first splits off a square and a narrower part. Consequently Clique.completion has just the complete-rectangle hypothesis left. The integer inequality for a loss of 3h sites follows in Growing.width. No theorem equates the width to the positive-branch ceiling for all h.

## Five universal sites

[Five](../formal/Five.lean) proves the arithmetic dichotomy under geometric rules. It uses a direct construction for h=5 and a uniform construction for h≥6. This removes the finite Python bridge previously used in the written argument. For h≥6 use y=2^(h−3)−3 and pad b to floor((2^h−17)/5). The resulting five-row cone meets the stronger six-column-mass criterion in [GROWTH.md](GROWTH.md).

[Geometry](../formal/Geometry.lean) uses labelled interval predicates to justify the splits. In particular ordinary rows, private leaves and columns may have gaps in their labels. [Counting](../formal/Counting.lean) counts surviving supports, bounds a tree by its leaves and proves the necessary first split on actual masks. Geometry.excludeFive consequently has no terminal hypotheses.

[Rows](../formal/Rows.lean) codes a single row by its second endpoint and allocates private edges between two balanced blocks. [Hook](../formal/Hook.lean) handles the three-row hook, eliminating two rows on an initial set of columns, then the third on those columns. A smaller rectangle with a disjoint star remains. Strong induction also handles this case, so this part requires no rectangle oracle.

The final theorem QuantAge.HookProof.five has **no geometric premise**. For 15+5b ≤ 2^h it proves both

* Sol 5 b h if and only if 15+5b+1 ≠ 2^h
* Sol 5 b (h+1).

Sol asserts that for every offset a labelled query tree of at most the stated height separates all supports. The general leaf bound and the count 15+5b give the corresponding counting lower bound. This is a feasibility proof in Lean's logic, without a claim about a compiled solver or Python correspondence. The six-site classification is a written proof with computational checks.

## Reproduction

Run in the repository root using the pinned Lean toolchain. The workflow compiles these modules in dependency order and prints the axioms.

    export LEAN_PATH="$(mktemp -d)"
    for file in Protected Growing Five Residual Counting Geometry Rows Hook Clique
    do
        lean -o "$LEAN_PATH/$file.olean" "formal/$file.lean" || exit 1
    done
