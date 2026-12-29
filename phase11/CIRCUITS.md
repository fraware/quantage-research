# Exploratory mechanism transfer

After adjudicating R02, inspect a different object, the quantum preparation before readout. Freeze circuits.py before searching for 8–12 new permissively licensed Qiskit functions (n from 2 to 9) constructing and returning circuits. No gate-order or result filtering by the investigator. Restrict to a simple interface and target stabilizer-capable examples, include controls. No issue history. The primary Phase XI result on B stays unchanged. Record the new predictions before reading the curator's assessments. Verify the supported circuits against dense independent implementation, including the synthesized phase flip. Count supported cases, validated probes, documented mismatches and review load separately.

Assume standard gates on the indicated register initially zero. The claims concern the full register before terminal measurements, independent of the actual measured subset, routing or decoding. Gate indices use qubit zero least significant. Arguments other than explicitly bound values must be irrelevant along the recorded path. Unsupported code abstains. No inference about compiler noise insertion, hardware or non-Pauli noise. Pauli noise means classical mixtures of inserted Pauli products with a fixed ideal Clifford sequence. Run python -m phase11.circuits phase11/gates.json.

## What the frozen analyzer established

The [input](gates.json) and [curator notes](gates.md) contain twelve new repository excerpts. The [predictions](../runs/20261225-phase-xi/gate_predictions.json) were committed at 6a891842 before review. G01, G03, G04, G05, G07, G08, G11 and G12 yielded a preparation and a distinguishing operator. [Independent matrix propagation](dense.py) verified every emitted circuit, its single-site Schmidt ranks, complete diagonal Pauli support and ideal-versus-flipped expectations. The two states in each probe have identical computational populations and opposite parity expectations +1 and −1. Each probe is a generated intervention. It does not show that the implementation introduced that error.

G02, G06, G09 and G10 were unsupported, including a product state and graph-state controls. The eight successful examples are variants of Bell or GHZ, a substantial selection limitation. Manual review confirmed the gate lists. G05 has a docstring with a denominator of 2 that yields squared norm 1/2. Its executable preparation uses the correct Hadamard. The analyzer did not diagnose this mismatch. G07 introduces an additional classical register, outside the pre-measurement claims. No frozen diagnostic proved a defect in these executable preparations.

The method implements ordinary Clifford propagation. A diagonal output parity has nonzero expectation precisely when its backward image contains no X component. The binary calculation ignores the sign. Product inputs are detected by the purity of every one-site reduced state. For a stabilizer state a one-site nonidentity moment of magnitude one is equivalent to purity, since each component is zero or ±1. The phase probe searches in order of increasing Pauli weight. A nonzero stabilizer moment with an X or Y factor reverses sign after applying Z at that site, while all Z probabilities stay fixed. Search cost is exponential. The dense validator additionally tests 60 seeded circuits containing gates absent from the eight successes.

## R02, a post-review natural example

[Source and context](fresh.md#r02). The recorded helper accepts a common-divisor assumption. Its callers request equal totals. The separate issue concerns what the circuit measures. For either benchmark width all qubits receive H before the chain of CX gates, with entangle=True. This prepares |+⟩ to every tensor factor. CX permutes a uniform superposition and leaves it unchanged. The ideal output is a product even when the flag is true. This proves an operational fact, not a claim about the author's intended meaning of the flag.

For any Clifford circuit on a zero input, pushing a fixed pattern of inserted Pauli errors to the end yields a final Pauli up to phase. Its only effect on a Z distribution is an XOR translation. Thus an ideal uniform Z law is unchanged by **every** classical mixture of such patterns. Conversely, invariance under all final bit flips forces uniformity by transitivity. For a nonuniform law there exists a bit flip changing it, though a particular channel may preserve that law. This statement includes the gate-local depolarization in the [Aer convention](https://qiskit.github.io/qiskit-aer/stubs/qiskit_aer.noise.depolarizing_error.html) on the recorded compiled Clifford gates. It excludes general coherent errors and arbitrary transpilation changes.

The original score uses the two Z histograms. Under independent draws, replacing the noisy simulator by the ideal one leaves the complete joint record distribution unchanged. Every test based only on this pair has power equal to its false-positive rate. For d=2ⁿ and N=1024, let F be the CDF of Binomial(N,1/d). On each label two independent counts A,B obey E|A−B|=2Σᵢ F(i)(1−F(i)), by counting thresholds lying strictly between integer values with the lower endpoint included. Thus the expected intersection score is 1−d Σᵢ F(i)(1−F(i))/N. Its departure from one is sampling variation even with no physical effect in that basis.

[Independent reconstruction](noise.py), following source review, uses Qiskit 2.2.3 and Aer 0.17.2, transpiler seed 251225 at optimization levels 0 and 2, 5% one-qubit and 10% CX depolarization parameters. Compile with final measurements, remove those measurements, obtain the density operator and compute ideal X and Z distributions. The supplemental X analysis assumes perfect basis change. A second intervention applies H only on the control site at the start, preserving the CX chain. This changes the target to a GHZ state. Which intervention is appropriate depends on scientific intent. No third-party Python file was run.

| Width | Mean score from shot noise alone | Original Z TV | Original X TV | Noisy purity | Modified preparation Z TV |
|---|---:|---:|---:|---:|---:|
| 2 | 0.969469 | <2e−15 | 0.1194375 | 0.780450 | 0.050 |
| 3 | 0.953373 | <2e−15 | 0.2046533 | 0.640766 | 0.120 |

Both compiler settings agree. [Raw output](../runs/20261225-phase-xi/noise.json) includes compiled gates. Source calls depend on their actual installed versions. This experiment reconstructs the mechanism under the stated versions. It does not reconstruct historical hardware or shot outcomes.

## One additional product Pauli setting after Z

This derivation concerns deciding if a state equals a known pure stabilizer target from exact distributions. The general local-cover problem is established in [Dangniam, Han and Zhu](https://arxiv.org/abs/2007.09713). We use a constrained extension criterion. No claim of historical priority.

Let S ⊂ F₂²ⁿ be the n-dimensional unsigned stabilizer space of pairs (x,z), with phases carried separately by the target. Let U be its projection on x. The Z measurement supplies all elements (0,z) with z in U-perpendicular. Indeed commutation proves containment and rank-nullity supplies equality. For x in U choose any lift (x,zₓ) in S. Then B(x,y)=zₓ·y is independent of the lift and symmetric by commutation.

One additional product Pauli basis suffices exactly when there exists a bit vector d satisfying

    B(x,y) = Σᵢ dᵢ xᵢ yᵢ  modulo 2  for all x,y in U.

It suffices to check a basis of U by bilinearity. Choose Y at the ones of d and X elsewhere. Each x admits the compatible lift (x,d⊙x) because the required change in z is perpendicular to U. Together with Z these checks generate S. Passing every generator with its ideal sign confines any density operator to the one-dimensional target space.

Conversely, if the measured stabilizers span a proper subspace of S, choose a nontrivial stabilizer syndrome annihilating the span. Its eigenstate has the same measured statistics, since all other Pauli moments in each basis vanish on both states. Thus the compatible lifts from the added basis must project onto U. Any site assigned Z must then vanish on U. At all other sites compatibility fixes zᵢ=dᵢxᵢ, proving the displayed identity. For U zero no additional setting is needed. This concerns exact equality to the target, not estimation of arbitrary fidelities.

[Implementation](extension.py) uses small exhaustive groups and binary elimination. The [comparison](../runs/20261225-phase-xi/extension.json) exhausts 3ⁿ possible settings per circuit on the eight supported examples, the two R02 paths, phased cats and path graph states through six sites. For a cat, 2ⁿ⁻¹ of 3ⁿ product Pauli choices work. For a path graph of at least two vertices U is full and B has nonzero off-diagonal entries, precluding completion with a single setting. These controls are post-review development.
