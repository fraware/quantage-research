# A uniform guarantee for uncertain readout amplitude

This is an exploratory replacement for the [nominal repair](REPAIR_DEVICE.md). The pulse search and its certificate target a different quantity. Nine phase settings share a single sequence, and the estimator uses **only the all-zero event**. It needs no additional diagonal correction. The unknown drive gain g may take any value in [0.99,1.01]. It must be constant throughout each set of nine settings. The input state must be the same across the settings. Distinct estimates may have different gains. All other Hamiltonian parameters, timing, phases and site locations are fixed.

The scope is the same unfiltered, piecewise-constant Rydberg Hamiltonian as the nominal repair. A gain of 1.01 models an unknown field error for a valid nominal command. It does not impose an extra command on the device. Drift during the nine settings, output filtering, imperfect detuning and residual phase error are outside the certificate.

## Frozen schedule and estimation

Use the missing-corner geometry, 352 ns idle, then the 54 amplitude and detuning pairs in [robust.py](robust.py) in reversed list order. Each segment lasts 80 ns. Apply a single common phase 2πk/9 in each setting k=0,…,8. The effect for an all-zero detection averaged over settings is Q(g), the outer product of the all-zero readout row with all cross-weight entries removed. As in the nominal proof the phase cycle implements this projection exactly. The target F is the projector onto the phase-zero checkerboard cat.

This schedule came from bounded numerical optimization of the mean squared Frobenius distance from Q to F at gains 0.99, 1 and 1.01, initialized near the nominal schedule. A separate exact-arithmetic check uses nine gain nodes and proves a bound *throughout* the interval. The nine nodes are mathematical evaluations, not nine extra pulse schedules needed for readout. The search is exploratory. The embedded witness suffices to reproduce the guarantee independently of convergence or initialization.

## Proof of the continuous gain bound

Fix any input density matrix ρ. Define t = 400(g−0.99), so 0≤t≤8, and f(t)=Tr ρ[Q(g)−F]. Interpolate f at the integers 0,…,8. The same proof applies to every ρ.

**Derivative control.** The Hamiltonian derivative in t on each readout segment is (Ω/800) times the sum of eight equatorial Pauli operators, of norm at most 4Ω/400. The integrated commutator norm is bounded by

    J = (8/400) Σ Ωⱼ τⱼ,

with durations in microseconds. The derivative vanishes during idle. The Heisenberg propagator is norm preserving for real t. Around any real t, expand the shifted propagator in an interaction picture. Each order-m term contains m commutator insertions over an ordered time simplex. Their integrated norm is at most Jᵐ/m!. The initial effect can be centered by subtracting I/2 since that term is invariant and its derivatives vanish. Its centered norm is 1/2. Taking the phase average and the expectation preserves the bound. Thus |f⁽⁹⁾| ≤ J⁹/2. The interpolation remainder is at most

    J⁹ |∏ⱼ(t−j)| / (2·9!).

**Exactly evaluated interpolation bound.** At node i let uᵢ be the lattice approximation to the readout row, with Euclidean error εᵢ. The integer recurrence is the one in [the nominal proof](REPAIR_DEVICE.md), here with step 2 ns, degree 18 and lattice denominator 10²⁰. The drive multiplier is (396+i)/400. All Hamiltonian entries at the nodes are rational. Each rounded step accrues its own integrated differential residual. The approximate effect difference Aᵢ = Q(uᵢ)−F differs from the true one in operator norm by at most εᵢ(2+εᵢ).

Let ℓᵢ be the Lagrange basis functions. The absolute value of the interpolant is at most

    √[Σᵢⱼ ℓᵢ ℓⱼ Tr(Aᵢ Aⱼ)] + Σᵢ |ℓᵢ| εᵢ (2+εᵢ).

The first term is a Frobenius norm. Each Gram entry uses the sum of squared inner products of uᵢ and uⱼ restricted to each weight sector, minus the two target overlaps and plus one. Thus it is rational. On each unit interval [k,k+1], use the local variable x=t−k. For a degree-d polynomial with ascending power coefficients aⱼ, its Bernstein coefficients are

    bᵢ = Σⱼ≤ᵢ aⱼ binom(i,j) / binom(d,j).

The Bernstein basis is nonnegative and sums to one. The largest coefficient bounds the squared norm polynomial from above. The greatest absolute coefficient bounds each Lagrange polynomial and the remainder product. [The program](robust.py) computes every coefficient in rational arithmetic and rounds square roots upward by integer square root. It takes the maximum of the eight interval bounds. The integer schedule, exact-arithmetic Python implementation and written proof form the trust boundary. No Lean certificate is claimed.

## Result and cost

The global upper bound on absolute fidelity error is **0.011581** rounded outward. The maximum occurs in the first interval of the *bound*, with terms below 0.011425, 3.2×10⁻¹³ and 0.000157. The rational sum is evaluated before rounding. This statement concerns systematic error of the mean. It is not a bound on a single shot. The calculation took about 74 CPU seconds and 26 seconds elapsed using three workers.

For independent shots on a fixed contrast of m matched selections per arm, take 111 shots at each of nine phases, or 999 per selection. A one-sided 95% upper allowance on the mean difference is

    2 × 0.011581 + R √[log(20)/(999 m)].

Here R=1 for ideal detection. If the independent Phase IX readout channel is known exactly, replace the all-zero indicator by the product of eight signed factors. Each reported zero contributes 0.95/0.94 and each reported one contributes −0.05/0.94. Conditional on the underlying bit, the expected factor is one for zero and zero for one. The range of the product is R=(0.95/0.94)⁷/0.94 < 1.146. The formula follows by adding the two systematic bounds and applying Hoeffding to the independent signed scores from both arms. With m=48 the total allowance is below 0.03107 for ideal detection and 0.03222 for the specified channel using its exact range. These are prospective allowances under the model, not results from an independent measurement campaign.

## Reproduction and secondary numerical check

From the repository root, run

    OPENBLAS_NUM_THREADS=1 python -m phase10.robust --workers 3

For the secondary diagnostic, taking 17 gains with a dense complex readout calculation gave maximum sampled operator norm error below 0.010295. Across all 288 selected states on the missing-corner geometry in the Phase X archive, including repeats, the largest observed absolute error on that grid was below 0.002949. These figures are descriptive and post hoc. The following code uses the same archived vectors but reconstructs the pulses by dense diagonalization independently of the integer propagation.

    import numpy as np
    from phase10.robust import REVERSE, UNIT, IDLE, STEP
    from phase10.device import geometry, DRIVE, TARGET, COORDS, WEIGHT
    v = geometry(COORDS)[0]
    with np.load("runs/20261225-phase-x/amplitudes.npz", allow_pickle=False) as data:
        psi = data["state"][2].reshape(-1,256)
    for gain in np.linspace(.99,1.01,17):
        row = np.eye(256)[0]
        for a,d in REVERSE:
            h = np.diag(v-d*WEIGHT/UNIT) + gain*a/(2*UNIT)*DRIVE.toarray()
            eig,V = np.linalg.eigh(h)
            row = V @ (np.exp(-1j*STEP*1e-3*eig)*(V.T@row))
        row *= np.exp(-1j*IDLE*1e-3*v)
        amp = row[None,:]*np.exp(-1j*np.outer(np.arange(9)*2*np.pi/9,WEIGHT))
        diff = amp.conj().T @ amp / 9 - .5*np.outer(TARGET,TARGET)
        print(gain, np.linalg.norm(diff), abs(np.linalg.eigvalsh(diff)).max(),
              abs(np.einsum("si,ij,sj->s",psi.conj(),diff,psi)).max())

A separate [native check](../runs/20261225-phase-x/robust_native.json) of this robust schedule on two inputs found signed errors +0.00002035 and −0.00022148 at nominal gain. The maximum absolute discrepancy in a single setting relative to the matrix calculation was 0.000366. These checks complement the uniform analytical bound. Hardware relevance still depends on a bound for discrepancies in the actual waveforms and the time dependence of the gain.

## Relationship to robustness literature

Robust control, differential sensitivity, interaction-picture bounds, phase averaging and polynomial interpolation are established techniques. [O’Neil, Jonckheere and Schirmer](https://arxiv.org/abs/2310.17094) study structured perturbations of piecewise-constant gate controls. [Kosut, Lidar and Rabitz](https://arxiv.org/abs/2507.01215) derive interaction-picture guarantees for target unitaries under bounded uncertainty. The objective here is one measured effect. Accuracy of the entire unitary is unnecessary. The technical contribution to evaluate is the combination of phase averaging, exact lattice residuals and polynomial enclosures for that effect on this array. These neighboring references do not establish priority.
