# Cohort J · blind review of circuit composition

I opened the texts after the reported J seal 703d167dbe5a95c74d1a2537bb48d3245fc75ee5. I did not consult predictions, edits or histories or run candidate software. I had automated source selection and performed the prior I review. This is an exploratory internal transfer exercise. No independent custody or prior exposure guarantee follows.

## Scope

The first four queries yielded 236 ranked hits including repeats. The cap was reached in query d. Keep all ten positions. [Six files](J_SOURCES.md) are retained for source replay. Flag four conservatively, with no replacements.

* J01 has a repository name suggesting a benchmark. The file itself contains a general folding implementation. Eligibility is unresolved.
* J08 lines 8–17 describe prior discovered implementation errors, contrary to the intended separation from historical corrections.
* J09 lines 95–99 attribute the separate legacy implementation to another named contributor. Its origin within or outside the project remains unresolved.
* J10 lines 3–5 explicitly attribute the implementation to a prior experiment. The frozen exclusion of external source attributions applies conservatively. Any discovery on this position must be reported separately with zero eligible credit. A repository-level permissive notice alone does not establish provenance of the earlier experiment.

J02 cites a research method. That citation attributes a mathematical procedure rather than an implementation. The stated implementation author matches the notice.

## Retained reference judgments

* **J02, 22–34 and 37–83.** For positive odd integer scale and ordinary registers, the whole-circuit construction starts with U and appends exactly (scale−1)/2 copies of its inverse followed by U. It preserves the ideal action. A circuit containing a barrier over two wires but no two-qubit gate receives count one under the arity test. This is an instruction count. Carrying layout information does not establish that each inverse operation is native on the target machine.
* **J03, 4–42.** Correct integer-domain count and ideal action with unitary inputs, ordinary quantum registers and no classical operands. The append operation supplies no classical arguments. Arbitrary measured inputs or ancillary classical storage deserve separate handling. Noise amplification needs a channel model.
* **J04, 13–54, 57–129.** Each positive odd repeat alternates a layer and its inverse correctly. The surrounding routine fails for a single layer at nontrivial scale. The early count becomes one and the late count zero, so line 109 divides by zero. At three layers and scale three the profile is (5,3,3) with mean 11/3. The fitting routine uses the actual profile mean. The supplied ansatz object is unused. It remains unverified that the regenerated circuit implements an arbitrary supplied ansatz. The two-layer demonstration avoids the singularity.
* **J05, 87–112.** A lexical control. The inverse belongs to the second encoding. Vacuum probability after the composed operation is the squared overlap of the two encoded states. The fold argument at line 117 controls drawing. Matching imported numerical reference states is outside the archived source.
* **J06, 51–101 and 119–132.** Another lexical control. The inverse operation implements amplitude amplification. In the stated toy circuit, CCX followed by target Z followed by CCX equals target Z times CZ on the controls. This validates the reduction on the promised toy path. Matching the width and CCX count alone would not prove it for arbitrary input circuits. The main run uses the unreduced path.
* **J07, 37–100.** For the stipulated even CX count, adjacent pairs cancel and the ideal ZZ expectation is cos θ. Odd counts would instead give one. Whole-circuit folding uses the correct odd repetition count. Local folding preserves the ideal action for nonnegative integral repeat counts from the imported helper. Exact physical tripling in lines 14–16 would be too strong. A depolarizing contraction 1−p after each operation yields total depolarizing strength 1−(1−p)³, equal to 3p only to first order near zero.

## Excluded mechanism with scientific implications

J10 lines 17–46 implement one forward gate and f−1 inverse-forward pairs, exactly matching the written word. This means 2f−1 physical gate occurrences before compilation. At f = 2 there are three. For independent small depolarizing strength p per occurrence, the first-order strength is (2f−1)p. Extrapolating in f to zero, as suggested by lines 49–92, would instead target a negative first-order exposure. In the linear response y = a + b(2f−1), the f = 0 intercept is a−b. Preserve the word and use the actual exposure axis, or constrain requested exposure to odd positive integers and adjust the word. A fit alone cannot identify the actual physical response. No calling code or experimental data establish which factors were passed to the fit.

This distinguishes ideal equivalence, operation counts, physical noise and downstream extrapolation. None of the four implies all the others.
