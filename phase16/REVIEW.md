# G cohort · source-only assessment

This is an internal adjudication. The curator automated collection after the selection freeze. The search results, paths and source excerpts were hidden from the curator until prediction seal eb9173fa24ef91c090aee50351b9382ea4485a89. I subsequently read the pinned source texts before looking at any method predictions, repairs or histories. I did not run candidate code. Original G identifiers remain stable. This review supplies references independently of the outputs. A single team designed and adjudicated the exercise. Neither expert recruitment nor external custody is implied.

## Eligibility

All 30 selected positions remain in the audit. G15 is a public regression fixture with the edit identified in its source. G20 and G24 fail the application screen. G12 is conservatively flagged on repository context. G05 credits an external source, leaving license provenance to be reconciled before redistribution. The lexical screen did not fully implement the exclusions. Do not replace these files or take retrospective credit for the fixture. Distinct repositories share owners in G03/G09 and G26–29, and many repeat the same circuit family. G16 entered a state search via incidental wording. No claim of independent trials is warranted.

## Interpretation

Assume ideal zero initialization on fresh wires, conventional Qiskit ordering with bit zero on the right, and successful circuit construction. Evaluate premeasurement states. Measurement assertions concern probabilities, not exact finite counts. Distinguish comments describing a preparation goal from guarantees about an arbitrary incoming state, and distinguish the source's physical assertion from the behavior of imported packages. A candidate repair must preserve the interface and other scientific requirements or explicitly narrow its scope.

### Direct scientific discrepancies

**G27, lines 39–50 and 56–70.** The preparation in the example is correct. H on wire 0 followed by CX from 0 to 1 creates Φ+. The separate function claiming to recover a state vector returns relative frequencies. On perfectly balanced counts the returned coordinates are (1/2,0,0,1/2) with squared norm 1/2. For any total with both words present the norm is strictly below one. More fundamentally Φ+ and Φ− have disjoint rays and identical Z laws. Even replacing each frequency by its square root cannot recover both phases. If retaining the counts-only interface, rename the result and all callers' descriptions to empirical outcome probabilities. If a state vector is required, derive the simulated state before the measurement or design additional measurements with a clearly stated state model. A label change alone cannot deliver a quantum state.

**G29, lines 10–31, 41–60.** The pair is initially Φ+. The example passes this same circuit to a routine described as preparing a local ket. Its four options apply I, X, H and HX respectively to wire 0. For every choice U the matrix of coefficients is a unitary times 1/√2, up to transpose from wire ordering. Both reduced states remain I/2. No option prepares the indicated pure local ket. For the supplied choice 1 the two words 01 and 10 have equal mass, so the first wire is one with probability 1/2. The choices + and − both give uniform Z words. X on the first wire has expectation zero in both cases instead of +1 and −1. The error concerns the application to a previously entangled pair. The helper is valid for a fresh zero input. Undo the Bell preparation with CX(0,1) followed by H(0) before the local gates to restore the requested local kets. This discards the pair. A protocol retaining Bell entanglement cannot simultaneously assign a pure local state on that same wire. A full workflow repair needs a separate message register or an explicitly different joint encoding and decoding specification. Distinguishing + from − also needs a different readout.

### Domain and interpretation boundaries

* **G01, 11–23 and 26–62.** For k=1,2,3 the two parties each have k wires. Local H gates on the first group followed by bitwise CX give the normalized sum over all x of |x⟩|x⟩, Schmidt rank 2^k across parties. These are valid dimension 2, 4 and 8 preparations. They need no genuine multipartite entanglement across all individual wires. The advertised arbitrary dimension fails at dimension 3, which dispatches to the dimension 2 fallback. Restrict and validate the advertised domain or synthesize the requested dimension.
* **G07, 12–19 and 66–68.** The default is Bell. The interface accepts width 1 and yields a single plus state, hence fails an unrestricted entanglement guarantee. Width 3 yields GHZ rather than an isolated Bell pair. Restrict the Bell path to width 2 or describe the general family explicitly. Lines 42–48 correctly produce uniform amplitudes. The separate oracle uses the printed high bit on wire 0, so its label order needs a convention, and its one-wire path omits the phase flip.
* **G13, 16–23 and 26–36.** The GHZ generator is correct. The transform called qft uses the low-to-high convention then reverses wires. Under standard Qiskit integers, for two wires and input 1 the resulting amplitudes are (1,1,−1,−1)/2 instead of (1,i,−1,−i)/2. Zero input cannot reveal this. The file claims a deterministic family generator and supplies no explicit transform convention, so retain as an ordering question.
* **G16, 16–36.** The initial word is 1100, the first CX does nothing and the second yields 0100. A comment mentions an Rx at line 31 where only CX gates were used. No W-state claim.
* **G19, 19–28 and 31–60.** All four Bell preparations are correct up to global signs. Agreement applies to Φ+ in the documented Z and X examples. Ψ gives opposite Z bits. The intermediate word at line 23 is 10 in Qiskit order, or 01 in ascending wire notation. Clarify conventions.
* **G21, 16–20 and 31–46.** The circuit is correct. The two magnitude checks accept the orthogonal cat with a negative relative sign. They do not substantiate perfect execution. Add the joint XXX expectation or compare the full normalized ray to the intended one.
* **G22, 7–23 and 51–65.** The plus, Bell and GHZ branches are correct. Both branches labelled phase kickback start the target in one, which is not an X eigenstate. After CX the control is maximally mixed and remains fair after the last H. For deterministic π kickback insert H on target 1 after X in both mirrored builders. Then the target is minus and the control reads one. No particular phase or target output is explicitly promised. This is a label-dependent concern.
* **G26, 61–67.** Bell holds before measurement. Separately, lines 32–53 measure before requesting a simulator state vector. A single postmeasurement trajectory for H on zero produces a point law, not the premeasurement 50/50 law. The intended stage and backend behavior are unresolved. If premeasurement probabilities are desired, capture that state before measuring or estimate frequencies across shots.
* **G30, 14–54.** The chain gives the positive cat. Measured words agree. A 500/500 split is possible, not guaranteed. Correlations conditional on a local outcome do not permit changing a remote marginal by a local trace-preserving operation.

### Remaining controls

* **G02, 8–18 and G03, 12–21.** H on zero then CX gives Φ+. G02 samples the pair. G03 returns it unmeasured. No device performance claim follows.
* **G04, 10–94.** Bell, GHZ, plus and the H-H return to zero are correct. A second H removes the first superposition. For builders already allocating classical bits, check the extra classical register added by measure_all before interpreting labels.
* **G06, 49–70.** For width above one the entangling branch gives a cat and the other branch gives a tensor of plus states. T on the original control changes the phase but leaves Z probabilities unchanged. Width one bypasses that branch.
* **G08, 10–52 and G09, 8–41.** The Bell families are correct. In G08 the input 11 followed by H on 0 and CX gives (10−01)/√2, differing from the common singlet convention only by global sign. The G09 local Pauli operations permute Bell rays.
* **G10, 14–35 and G11, 19–33.** A chain of CX gates copies the initial control value on each of the two branches. The final state is the positive cat. Entanglement requires at least two wires. The runtime note in G11 is outside this review.
* **G14, 14–29.** In a cascade step with r sites left, the four controlled-rotation synthesis gates cancel for control zero. For control one they rotate the fresh target by twice the half-angle. The final CX transfers the excitation on the sine branch. Incoming amplitude √(r/n) leaves 1/√n on the current site and passes √((r−1)/n) forward. This proves the claimed W state and three CX gates per step.
* **G17, 43–94.** The Bell and uniform paths give the stated probabilities. In the three-way path with missing index 1, the first outcomes are 2 and 3. Splitting 2 equally over 0 and 2 gives the requested 1/4,0,1/4,1/2. With missing index 2 the split of 1 gives 1/2,1/4,0,1/4. The comment at 71 misstates the classical trigger. Evaluation presumes the legacy conditional API.
* **G18, 19–40.** The Bell claim is correct before the measurement bases change. The rotated Z correlations equal cosine of the angle difference, giving CHSH success (1+1/√2)/2. NumPy's upper integer limit is exclusive. Interchanging the two output labels preserves the XOR condition.
* **G23, 37–64.** The Bell pair is on 1,2 before the teleportation operations and is independent of the input on 0. Conditioned on Alice's measurements the gates undo the two Pauli changes on 2. Applying the inverse preparation gives zero there, assuming standard ideal semantics.
* **G25, 12–16.** H creates plus, then Z measurement is fair.
* **G28, 8–26.** The unmeasured two-wire Bell state is correct. Its state vector is requested before any measurement.

## Independent finite check

The following Python 3.12 calculation needs no external libraries. It reconstructs the coefficient matrices algebraically rather than invoking a source circuit. Entries are real integer numerators with a common normalization per choice. All four checks and the count-norm check passed. Assertions must be enabled.

```python
from fractions import Fraction as F
for u in (((1,0),(0,1)), ((0,1),(1,0)), ((1,1),(1,-1)), ((1,1),(-1,1))):
    d = sum(x*x for row in u for x in row)
    for a,b in (u,tuple(zip(*u))):
        assert F(sum(x*x for x in a),d) == F(1,2)
        assert F(sum(x*x for x in b),d) == F(1,2)
        assert sum(x*y for x,y in zip(a,b)) == 0
assert 2*F(1,2)**2 == F(1,2)
```
