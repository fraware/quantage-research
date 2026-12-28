# Phase XIV · Which observations settle the scientific question?

28 December 2026 · P14-01 · [Protocol](protocol.md) · [Frozen scope](../../phase14/SCOPE.md)

**Primary result — zero confirmed autonomous scientific contradictions in eight fresh files.** The new engine recovered both development examples. It made no substantive prediction on transfer. Neither Phase XIII baseline emitted a hypothesis or review question there. These are eight abstentions per system. No false-positive rate, precision, population recall, time advantage or expert superiority follows.

## Evidence sequence

Base d4ff647730576e02d6367c9e90aa9a0a61d861b2. Protocol 5ece1c6a. Freeze 12a7fbaaa599cec1865d40402015bc034e3c20cf preceded collection. Commit 2350a0d3b6589ddf904ac6f9811cfc1152576770 sealed [predictions](predictions.json), [first baseline](baseline.json), [second baseline](questions.json) and input hashes before assessment. Source publication on the fork followed the seal. The curator performed [manual review](../../phase14/REVIEW.md) after the seal, blind to the predictions. This was an internal convenience sample. The curator saw source during selection. The same team selected and assessed files. No external custody, independent scientists or correction histories. [Manifest and licenses](../../phase14/SOURCES.md). A second fetch checked all eight original files and license texts. No third-party program was executed.

### Development under known answers

The partial interpreter pairs named methods, enumerates state labels and recovers a noisy circuit, measurement map and one-shot score. We supplied naming conventions, standard gate semantics, noise semantics, times m log 2 for m=0,1,2 at T₂=1 and one-shot inputs. These choices used knowledge of the development cases. The engine is a hypothesis generator. It does not certify Python execution, external imports, compiler behavior or intent.

* A03 has 12 comparisons, four agreements at zero and eight discrepancies. For Φ+ at log 2 the stated mean is 1/2 and the reconstructed mean is 5/8. Noise on H does not change parity after CX with target zero. The CX replacement attenuates parity once. Subsequent X and Z each add attenuation. With d=exp(−t/T₂), write x,z for the two optional gate indicators. The model predicts (−1)^x ((1+3d)/4)^(1+x+z). An in-memory formula change preserves all 12 measured laws' means and eliminates the discrepancies. Reading one bit twice reintroduces ten. This aligns a formula to the circuit. It does not establish the intended physics. The linear estimator extends to positive shot counts by expectation.
* A08 supplies two missing-variable findings, linked to three fit calls. Source-level marginals are fair coins. Inspection confirms linear normalized scores. The earlier compiled reconstructions and active controls remain separate evidence. Using t in an RX removes the syntactic alarm, which by itself cannot certify sensitivity.
* A02 repeats the prior registration diagnosis. [Raw traces](development.json), [regression checks](../../phase14/check.py) and [previous simulator replay](../20261227-phase-xiii/reconstruction.json). The rational law was compared with 160 independent dense calculations, seed 1414, one to four qubits, ten gates, partial readout and nonuniform rates. This is finite testing.

### What the frozen analyzer missed

C08 has a literal gate/comment discrepancy. Under standard semantics the code yields 100 with certainty. Following the comment yields equal probabilities on 000 and 100. The current preparation supports the code's Z interpretation. A comment repair preserves behavior. No experimental failure or historical repair was established. C03 fixes the entire ten-bit output to ones despite its phase tuning. C07 has inactive inverse-transform phases on this preparation. C02 needs an inversion domain. [Post-review rules](../../phase14/post.py) recover C03 and the C08 comment issue. These cases are spent for future prospective scoring.

[Counting probes](../../phase14/PROBES.md) reduce the C08 alternatives to known binary state discrimination. With equal priors, optimal two-trial feedback yields 6.699% error, versus 12.5% for the source and 8.373% for the best identical preparation. Counting only, ideal gates, fixed hypothesis and fresh freely prepared target each trial. The local gate test is easier if the circuit boundary changes. [Native reconstruction](../../phase14/qpe.json) covers C06–C08 and 80 paired preparations. [Likelihood trees](../../phase14/feedback.json) check 221 prior/depth combinations. Rare outcomes use rationalized probabilities after direct subtraction lost numerical accuracy.

### Physical measurement

[Detector model and constructions](../../phase14/PHYSICAL.md) and [exact output](../../phase14/physical.json). Keep only the earlier two vacuum-event guarantees and allow arbitrary within-shot dependence subject to conditional per-bit rates. At nominal 1% and 5% rates the least one-shot full-word TV is 0.01363967. A conservative two-sided decision with each error below .05 needs 32,252 shots by the stated sufficient rule. At ±0.23095 percentage points the two classes intersect. The original independent-detector rule has a null example with false alarm above 95.45% in this enlarged class. This leaves its original assumptions intact.

At the published example's 2.5% and 10% rates the exact replay constructs identical reported laws with different channels and true vacuum masses about .53250 and .70742. Reachability and shared calibrated channels remain open. The example's 5 MHz setting also invalidates a direct transfer of the earlier 8 MHz calculation. Thirteen constant blocks fall below the amplitude minimum. [Cropped simulation](../../phase14/surrogate.json) gives .78244 reference and .67634 readout at 5 MHz versus .92240 and .92173 at 8 MHz. These are closed-system sensitivities with invalid blocks retained. The [layout proxy](../../phase14/layout.json) passes at 60 traps and rejects 61 at eight atoms. No live calibration, hardware claim, purchase or QPU execution.

### Adaptive mathematics

[Written audit](../../phase14/AUDIT.md). For K=n+1 deterministic adaptive local product settings with exact populations and adversarial full-distribution TV error ε, put δ=2ε and r equal to the smallest complementary geometric mean. The proposed minimax absolute error for phase-optimized cat overlap is δ/(K sin(π/(2K))) for 0<δ/r≤K⁻⁴⁰ at even n≥2 and ≤K⁻¹² at odd n≥3. The cyclic permutation argument controls worst assignments. An alternative final query supplies the missing support inequality. These sufficient intervals are tiny, with r≤2⁻ⁿ. No sharp threshold or priority claim. [Diagnostics](../../phase14/proof.json) include 15 finite-field rank certificates, 5,912 permutation tests and 80 numerical stress trials. [Lean](../../formal/PhaseBlind.lean) treats local mass invariance and algebraic identities only. The analytic minimax proof and source semantics remain outside Lean.

## Reproduction and decision

Use the [workflow](../../.github/workflows/phase11.yml) for exact commands, dependency pins, fresh checkout and Lean checks. Python 3.12, NumPy and SciPy for numeric work, Pulser 1.9.0 for layout, Qiskit 2.2.3 and Aer 0.17.2 separately. Local sensitivity used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0. CI records installed versions. From the repository root run the following in the numeric environment.

    sha256sum -c runs/20261228-phase-xiv/*.sha256
    python -m phase14.discover phase14/examples.json | diff runs/20261228-phase-xiv/predictions.json -
    python -m phase14.check
    python -m phase14.post
    python -m phase14.feedback
    python -m phase14.proof
    python -m phase14.physical
    OPENBLAS_NUM_THREADS=1 python -m phase14.physical --surrogate

Next freeze a state-sensitive analyzer before externally held examples. Require explicit contract evidence and assess correct changes, ambiguity, repair regressions, effort and cost under matched budgets. For deployment obtain joint calibration and redesign the waveform under the intended device limits. Reserve C23. No expert or externally held trial has run.
