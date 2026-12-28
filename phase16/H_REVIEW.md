# Exploratory H · independent algebraic review

The curator read the candidate sources after the seal 63fe57fb7b31f7ae4027ee156ce714d292ad0a8c, blind to system outputs and history. No third-party code was executed. This is an internal second analysis with the same curator who automated selection. The two mechanism strata reflect earlier findings. No primary G inference follows. H03 is out of scope on application grounds. H13 and H14 are educational scaffolds with unfinished code. Preserve their positions and exclude them from natural-defect credit. H18 and H19 are ordinary test files, useful as controls. H20 is a backup, limiting evidence about active use.

## H05 · explicit false preparation contract

Lines 37–58 promise a highly entangled state. The entangled option at lines 130–141 admits five wires. For any width n≥2 the actual premeasurement state is plus on wire 0, zero on every other site. Initially all sites are plus. CX leaves a fresh plus target unchanged for any control. The following H turns that target into zero. By induction every step preserves a tensor product and every one-site reduced purity equals one. The Z law puts 1/2 on all zeros and 1/2 on the word with only bit 0 set. The contradiction concerns the explicitly advertised builder and the selectable path. The default CLI chooses a different circuit.

There are several distinct local fixes. Preserve the existing H calls and replace the repeated CX by CZ. Given a control bit, the fresh plus target becomes plus or minus. H turns the result into that control bit. This builds the positive GHZ state inductively. Equivalently move each target H before CX. Another one-call change replaces the initial broadcast by H(0). Each target then starts at zero. CX followed by H on that target equals appending a fresh plus site and applying CZ. This builds a linear graph state, genuinely entangled for n≥2. Across any nontrivial cut there is a crossing edge. Fix all other bits at zero. The coefficient matrix contains a Hadamard minor from that edge, so its rank exceeds one. This repair has uniform Z probabilities, distinct from both other cases. A uniform Z law alone cannot establish entanglement. Exclude width one from any entanglement guarantee. The phrase “highly” supplies no quantitative threshold or preferred target. A changed circuit also changes the timing workload. No timing, hardware or claimed acceleration result has been checked.

Independent NumPy replay of the original and CZ variant passed for n=2,…,10. Here the index is little endian and v starts immediately after the H layer.

```python
import numpy as np
for n in range(2,11):
    x=np.arange(1<<n)
    for repair in (False,True):
        v=np.full(1<<n, 2**(-n/2))
        for j in range(1,n):
            c=(x>>(j-1))&1
            t=(x>>j)&1
            u=v*(1-2*c*t) if repair else v[x^(c<<j)]
            v=((1-2*t)*u+u[x^(1<<j)])/np.sqrt(2)
        ref=np.zeros_like(v)
        ref[0]=ref[-1 if repair else 1]=1/np.sqrt(2)
        np.testing.assert_allclose(v,ref,rtol=0,atol=1e-14)
```

## Other entanglement cases

* **H01, 39–69 and 142–145.** Controlled gates follow parameterized rotations. Zero data leave the plus product invariant. “Reverse entanglement” labels a layer and makes no universal output promise. Reversing the Pauli index correctly maps to Qiskit wire i.
* **H02, 22–29 and 68–75.** The incoming preparations depend on omitted modules. No final entanglement conclusion follows from topology alone. Lines 101–104 claim entanglement entropy and diagonalize the entire normalized pure-state projector. The spectrum is always 1,0,…,0, so entropy is zero up to the logarithm regularizer. A Bell pair requires one bit across the single-site cut. Specify the partition and trace out its complement before computing entropy. This changes the downstream metric.
* **H04, 49–71.** At zero parameters the hand-built map returns a product of plus states. The wording at line 55 overstates entanglement if read universally. A pair with first angle zero and second π/2 does entangle. The controlled layer is genuinely capable of doing so. The independently imported ZZ builder needs its own parameter conventions.
* **H06, 1–22.** The outward GHZ construction works. Its reported score cannot certify general genuine multipartite entanglement. The separable plus product has extreme populations 2⁻ᴺ each and X parity one, hence score 1/2+2⁻ᴺ before rounding. N=3 already gives .625. Other complementary pairs contribute to X parity. If p is the sum of the two extreme populations and x is the X parity, the extreme coherence contributes at least |x|−(1−p) to twice its absolute real part by positivity of each complementary block. This gives a conservative phase-optimized fidelity lower bound (p+max(0,|x|−1+p))/2. Apply statistical and readout allowances before any finite-shot claim.
* **H07, 12–84.** Two-wire proposal parameter count 17 and four-wire ansatz count 28 agree with their examples. The ring is an architecture. The one-site amplitude formula is correct for a in [0,1].
* **H08, 49–55 and 82–106.** The squared Gram overlap and factor 1/2 relating squared Bloch distance to squared Frobenius distance are correct. Independent external simulation code is absent, so no numerical equivalence conclusion follows.
* **H09, 20–24, 59–84 and 127–135.** Board linkage is distinct from physical entanglement. A collapsed control and fresh plus target remain a product under CX. The converse orientation with plus control and basis target entangles. A map of paired tiles alone is not a quantum witness.
* **H10, 13–71.** Bell signs are correct up to global phase. GHZ, uniform support and the first column of U agree with their contracts.

## Measurement reconstruction cases

* **H11, 5–30.** The histogram path returns counts and a plot. Lines 24–25 mislabel those as a state vector. The function description itself says histogram and a separate simulated state path exists. Documentation issue.
* **H12, 26–59.** Counts refer to parsing integer alternatives in a literal. The state preparation class is external. No measured phase reconstruction claim.
* **H13–14.** Exercises. Zero placeholders and TODOs are not completed estimates. For H14 the Bell state has XX=ZZ=1 and local Z=0.
* **H15, 14–30.** The claimed eigenstate plus is inconsistent with the printed controlled U3 parameters under standard U3 conventions. With c=cos(θ/2), s=sin(θ/2), the squared plus overlap is |c(1+exp(i(φ+λ)))+s(exp(iφ)−exp(iλ))|²/4, about .90589948. The next matrix agrees approximately with U² only up to phase. Direct substitution yields Frobenius norm of the difference 1.56489 and normalized absolute trace overlap above .9999999999. The phase matters under control. Validate both the intended eigenstate and the exact controlled power. The program obtains the state vector before sampling.
* **H16, 10–133.** The square-root map produces a normalized positive-amplitude representative for simple histograms, not a reconstruction of generally phased states. A Bell sign flip defeats such recovery. There is a crucial downstream qualification. In the ideal ansatz qubit 3 is never the RX wire. Every CX targeting 3 is undone around diagonal gates. Thus it ends at zero. Each non-diagonal observable string flips wire 3, giving expectation zero in both true and reconstructed states. The diagonal terms require only populations. A general noiseless energy discrepancy cannot be inferred. For a channel yielding the completely mixed state, however, uniform populations produce the plus product and a spurious XXXX contribution .045322202. Measure the non-diagonal Pauli terms in matching bases for a general noisy energy estimate. Separately, the listed three double-excitation parameters reduce to one index quadruple for four sites.
* **H17, 25–72.** State preparation amplitudes are constants. The supplied dynamical inputs do not affect this measured distribution. The last line is incomplete as an estimator, so reserve downstream interpretation.
* **H18, 16–57 and 72–115.** XX flips both indices and the coefficient pairing is correct. The transition-amplitude test uses multiple basis circuits and a reference. This is distinct from a single Z histogram. External helper implementations are outside the file.
* **H19, 22–81.** Bell is the correct ideal target. Exact states, shots and count labels follow different backend interfaces. No basis-independent reconstruction claim.
* **H20, 66–82.** The stated purpose is counting single-wire outcomes. Converting these to probabilities requires the total and the appropriate register ordering. No general phase claim.
