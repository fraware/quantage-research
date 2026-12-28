# Which measurement would expose the C08 discrepancy?

Post-review analysis. The [source](SOURCES.md#c08--krishnamshahquantumcomputingexperiments) applies CP(π) with a comment naming controlled Pauli X. Under ideal semantics the former is controlled Z. Treat the two readings as hypotheses. Do not assign author intent. The supplied preparation |1⟩ is a Z eigenstate. Editing the comment to controlled Z preserves all probabilities. Changing the gate changes the experiment and leaves |1⟩ outside the eigenstates of X.

## Optimal target preparation with the counting circuit held fixed

For m≥1 counting qubits, N=2^m and any Hermitian unitary U, the branch at integer x acts by U^x. This is I for even x and U for odd x. Resolve the target into the ±1 eigenspaces with projectors (I±U)/2. The Fourier transform of the two branches is supported on 0 and N/2 respectively, since the phase patterns are constant and alternating. For a target density matrix ρ the two probabilities are (1±tr(ρU))/2. Tracing any reference out before applying this formula leaves the same counting law.

Thus the best counting-only one-shot total variation over all target states for alternatives U,V equals ‖U−V‖op/2, by the spectral theorem. For X and Z this equals 1/√2, attained by RY(−π/4)|0⟩ since its Bloch components are x=−1/√2 and z=1/√2. The source target |1⟩ gives 1/2. With three counters its two laws are point mass on 100 under Z and equal mass on 000 and 100 under X. With equal priors the optimal one-shot success rises from .75 to (1+1/√2)/2. This elementary application of spectral discrimination is not a priority claim.

**Repeated observations change the design question.** For the original target the only shared record over k independent shots is k copies of 100. The equal-prior error is 2^(−k−1). For the one-shot optimum at k=2, ties break uniformly and the error remains (1−1/√2)/2 > 1/8. Optimizing single-shot variation is already suboptimal at two shots. If the experiment permits isolating a single gate, preparing control 1 and target 0 and measuring the target suffices for perfect ideal separation. That intervention changes the allowed protocol.

## What was automated

[Post-seal code](post.py) matches literal gate comments and expands bounded range loops for a computational-basis support abstraction. Each wire stores a definite bit or unknown. H forgets the bit. Diagonal gates preserve it. Any zero control disables a flip, all unit controls perform it, and ambiguous activation discards precision. This is sound by induction for the extracted gate trace, including entangled inputs consistent with those bits. Initial bits are zero. C03 fixes every output to one. Replacing the output X layer by H forces abstention on those bits. C08 yields the local comment conflict and the documentation repair clears it.

Scope assumes standard unshadowed APIs, pure arguments, successful construction, no hidden effects and ordinary register ordering. The comment rule ignores negation outside its exact pattern, accepts only direct calls and does not resolve imports or infer intent. The support rule assumes integer loop expressions and one flat circuit. Neither rule was frozen for transfer. C02 and C07 remain manual findings. The [Qiskit reconstructions](native.py) are independently written ideal models with literal repeated powers, not the original software environment. C06 and C07 check sensitive and inactive phase controls. The 80 paired probes use m=1,…,5 and angles jπ/8 for j=0,…,15. These numerical checks test the derivation and bit order, not arbitrary future inputs.

## Exactly optimal feedback over any fixed number of repetitions

Hold the hypothesis fixed. Each trial uses a fresh, freely chosen target and observes only the counting word. Let Z and X have prior probabilities a,b with a+b=1. For k trials the smallest Bayes error is

    (1 − √(1 − 4ab 2^(−k)))/2.

This is an instance of [Acín et al., multiple-copy discrimination](https://arxiv.org/abs/quant-ph/0410097). The useful reduction here exchanges measurement choice and state preparation. Measuring the sign of the unknown Pauli on a target with vector r gives probabilities (1±r·u)/2 for axis u. These are precisely the statistics of testing the pure state of vector u with the binary measurement of vector r. Only counting words are retained. The result excludes coherent memory or additional target readout.

Here is a direct proof. At each node the two conditional distributions have affinity (sum of square roots of corresponding products) at least 1/√2. Indeed its square is (1+xz+√((1−x²)(1−z²)))/2 ≥ 1/2 by x²+z²≤1. Backward summation gives affinity at least 2^(−k/2) for the full transcripts, including adaptive choices. Independent randomization does not improve the optimum since we can condition on its seed. Write P,Q for the two transcript laws. Cauchy–Schwarz on the difference and sum of √(aP), √(bQ) bounds the sum of |aP−bQ| by √(1−4ab 2^(−k)). The error is half of one minus that sum.

At each step choose (x,y,z)=(−b,0,a)/R with R=√(a²+b²), using the current posterior. Outcome sign s has probability (1+s(a−b)/R)/2. Direct substitution yields posterior difference sR whenever that outcome occurs. Indeed (a−b)+sR=sR(1+s(a−b)/R). The posterior product becomes (1−R²)/4=ab/2 on either branch. Repeat and select the larger posterior. This attains the lower bound. Degenerate priors have zero error.

At two shots and equal priors feedback gives error (2−√3)/4 ≈ .06699. For contrast, repeating one fixed target twice gives variation d(1+s) where d=|z−x|/2, s=|z+x|/2, by the three binomial probabilities. Under d²+s²≤1/2 the maximum occurs at s=(√5−1)/4 by differentiation. This comparison concerns identical preparations. The general upper bound applies to all adaptive policies in the stated class.

[Replay](feedback.py) traverses the actual binary tree using likelihoods and direct Bloch probabilities. Its tests also include asymmetric priors. The written derivation supplies the infinite family.
