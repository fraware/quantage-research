# Preparing and reading out a checkerboard superposition in one schedule

## Operational question

Does a register initialized in the ground state reach a squared overlap above 1/2 with (|85⟩+|170⟩)/√2 before the Phase XII measurement? At the prescribed [reference cut](../phase12/MEMORY.md), the answer is yes in the model. The two words differ everywhere. Across each nontrivial bipartition the target has two equal Schmidt coefficients. A product across that partition has squared overlap at most 1/2 by Cauchy–Schwarz. Convexity extends the bound to all biseparable states even if their partitions vary. Exceeding it witnesses genuine eight-partite entanglement in this qubit model.

The result concerns the reference preparation at the end of the gap, defined by a zero suffix at the same total length. It is not a measurement of an unknown laboratory state. [Omran et al.](https://arxiv.org/abs/1905.05721) previously generated and characterized alternating cat states in neutral-atom arrays using optimized controls. The 1/2 threshold and use of optimal control are established. The particular optimization, uniform certification and composed witness concern this specific model.

| Quantity | Value |
|---|---:|
| Previous 560 ns stress preparation with 208 ns gap, numerical | 0.0121651 |
| New 940 ns preparation, nominal rational enclosure | [0.922404514111, 0.922404514334] |
| Static preparation gain in [0.99,1.01], lower bound | 0.920144266754 |
| Arbitrary measurable preparation gain in the same interval, lower bound | 0.649185947608 |
| Above arbitrary preparation gain plus Phase XII affine readout gain, lower mean all-zero probability | 0.631245755097 |
| Nominal full-sequence nine-phase mean, numerical | 0.921729969792 |

The earlier stress preparation was deliberately unoptimized. This comparison checks the threshold and does not measure superiority to a competitive control algorithm.

## Search and operating envelope

Use the eight Phase XII sites and global Rydberg drive, the 8 MHz channel and the continuous filtered Hamiltonian in [Phase XI](../phase11/FILTER.md). The [47 chronological commands](prep.json) are pairs (amplitude, detuning) in rad/µs, each 20 ns at phase zero. Detuning starts at zero. Append 208 ns of zero controls, then the unchanged 4852 ns suffix, including its initial 352 ns idle, at one of nine phases. Total 6000 ns. Native schedules combine the two adjacent delays. [AnalogDevice v1.9.0](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-core/pulser/devices/_devices.py) limits the sequence to 6000 ns, pulse lengths to at least 16 ns on a 4 ns clock, amplitude to 4π, and absolute detuning to 40π. Commands use at most 12.55 and 48 respectively. Register layout authentication, calibration, actual phase scheduling shot by shot and hardware availability are outside this calculation. No QPU job or detector samples.

[Search](prep_search.py) used 18 starts, seeds 0 through 17. Initial commands are three simple sweeps, with normal perturbations for the last fifteen. L-BFGS-B optimized nominal reference fidelity using a midpoint diagonal–drive–diagonal splitting at 4 ns for up to 250 iterations then 1 ns for up to 130. The linear map from commands to midpoint values uses the full global spline after convolution. Reverse propagation differentiates each exponential, then multiplies by the transpose of that map. The [C++ gradient kernel](prep_search.cpp) is only a design tool. Across 36 central finite difference checks, the largest absolute directional discrepancy was below 2.64×10⁻⁸. The checks use the unconstrained extension of the objective. Across 7515 optimizer evaluations, the final 1 ns objectives ranged from 0.58084 to 0.92241 when rounded outward. Seed 9 won by the surrogate before the independent checks. Iteration limits preclude any claim of optimality. Commands were rounded to six decimal places and frozen for validation. The loss is measured on the intended reference including the wait. The readout schedule stays fixed.

[Forward simulation](prep.py) uses the separate Phase XII DOP853 implementation, starting from the ground state. It recomputes the global spline for the reference and for each physical phase. An initial run at relative tolerance 10⁻¹⁰ returned 0.922404513980, about 1.31×10⁻¹⁰ below the tight rational interval. Tightening to 10⁻¹² gave 0.922404514218, inside the interval. The full-sequence mean bias was −0.000674544427. Nominal numerical checks do not establish the continuous uncertainty result.

## Rational preparation certificate

[The checker](prep_cert.py) uses the integer Gaussian DFT enclosure, not-a-knot cubic, reflection symmetry and polynomial residual argument of [Phase XI](../phase11/FILTER.md). The differences are important.

1. Period lengths are 6170 and 6340. Command samples u in block j range from 20j to 20j+19 and contribute at lags t−85−u modulo the period. Only 940 command samples are nonzero on the reference path. The earlier kernel error below 10⁻²⁷ still holds since the same normalized frequency average and truncation threshold apply. Knots are rounded down at scale Q=10¹². The residual is checked over all 6000 ns, including the zero-command suffix, before restriction to the cut at 1148 ns. The continuous errors in each control are below 8/Q. The integrated generator discrepancy costs at most (4·1.01+8)·1.148·8/Q.
2. On each nanosecond the forward cubic coefficients at denominator 6Q are (6yᵢ,6(yᵢ₊₁−yᵢ)−2mᵢ−mᵢ₊₁,3mᵢ,mᵢ₊₁−mᵢ), where m are the knot second derivatives. Feed these in chronological order into the same local propagator with initial ground vector. This computes a forward column. The degree-13 state-polynomial residual bounds each terminal vector error by e below 10⁻¹². Evaluate |ψ₈₅+ψ₁₇₀|²/2 with integer arithmetic and charge e(2+e).
3. Interpolate this scalar probability at the nine gains 0.99+j/400. On each unit interval in j the minimum Bernstein coefficient of the scalar interpolant bounds it from below. The checker uses the Phase XI routine with a zero Gram argument to extract only basis coefficients and absolute propagation and remainder charges. The derivative remainder follows from centering the target projector at I/2 and bounding each interaction-picture commutator by (8/400)|Ω|. Subtract the ninth-order remainder, amplification of the node errors and the integrated control error. The [eight cell minima](prep_cert.json) apply to static gain throughout preparation.
4. For arbitrary pointwise gain, let u,v be the nominal and perturbed unit vectors and w the unit target. Variation of constants gives ‖v−u‖ ≤ h = 0.04∫|Ω|dt ≤ 0.349802439221. The drive norm per unit amplitude is four. The checker integrates each absolute polynomial term and adds the filter error. Hence |⟨u,v⟩| ≥ b = 1−h²/2. If |⟨w,u⟩|² ≥ f, decompose both w and v along u and its orthogonal complement. The reverse triangle inequality and Cauchy–Schwarz give |⟨w,v⟩| ≥ max(0,√f b−√((1−f)(1−b²))). Square the outward-rounded lower bound. No slow-drift condition enters this preparation inequality. The subsequent readout still needs static or affine gain.
5. The Phase XII readout bound costs at most 0.017940192510786 in absolute probability for the affine case with 208 ns additional gap. This already pays for the phase dependence before the cut and for inherited filter memory. Every phase is sampled freshly and uniformly conditional on the prior history, input, gain profile and any other disturbances fixed before the choice. Fixed phase cycles are excluded from the drift guarantee.

## Conditional entanglement test with dissipation and detection flips

Adopt the [Phase XI independent local Lindblad model](../phase11/FILTER.md) with jumps √(γ/2) Z and √κ |0⟩⟨1| per site. The following rates are hypothetical, not inferred device values. A bounded event changes by at most T C for C=4γ+8κ over T µs by centering at I/2 and using unital contraction. Compare the noisy full sequence to the noisy zero-suffix reference up to the cut followed by noisy standalone readout. The control mismatch proof still applies since identical dissipators cancel in the generator difference and trace distance contracts. Removing only the readout dissipators costs 4.852 C. Under the null the noisy reference is biseparable in every shot, with arbitrary preparations in the certified envelope. Hence the conditional mean of the event is at most 1/2 + 0.017940192510786 + 4.852 C. Under the designed alternative the reference overlap is at least 0.649185947608 − 1.148 C, so subtract the same readout bias to obtain the alternative mean floor.

At γ=κ=0.00025 µs⁻¹ the noisy preparation lower bound is 0.645741947608. The readout bias allowance increases to 0.032496192510786. Conditional means are at most 0.532496192510786 under the null and at least 0.613245755097214 under the alternative. The two-point readout guarantee does not extend to these rates. The entanglement test uses the larger allowance.

Allow independent exactly calibrated detection flips with probabilities 0.01 for 0→1 and 0.05 for 1→0. Score each full shot by multiplying eight factors 95/94 on a reported zero and −5/94 on a reported one. The conditional expectation is the true all-zero probability by the single-site inverse identity. Let L=−(95/94)⁷(5/94) and W=(95/94)⁷(100/94). Shift by −L and divide by W to get a variable Y in [0,1]. Apply the same transform to the null ceiling, threshold 0.573 and alternative floor to obtain p<t<q.

**Decision.** Reject the biseparable null when the mean original score over 1200 shots is at least 0.573. For λ>0, convexity gives conditional E exp(λY) ≤ 1+p(exp(λ)−1) under the null. Iterate conditional expectations, apply Markov's inequality and choose exp(λ)=t(1−p)/(p(1−t)). The upper tail is bounded by exp(−1200 D(t‖p)), where D is binary relative entropy. For λ<0 under the alternative the same argument uses q to bound the lower tail. [Rational check](prep_witness.py) evaluates each logarithm via z=(x−1)/(x+1) and 2(z+z³/3+z⁵/5), charging 2|z|⁷/(7(1−z²)) for the tail. Both exponents exceed 3, hence each error is below 5%. A second check uses Hoeffding's conditional bound at 1300 shots. These calculations are prospective. An observed rejection would challenge the all-shots biseparable null under the model. It would not certify every shot or isolate entanglement from calibration or model errors.

## Replay

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, g++ 14.2.0 locally. Run in repository root. The C++ search is optional and its trajectory depends on the platform. Validation uses the saved commands. No optimization reproducibility claim depends on identical final seeds across machines.

    export OPENBLAS_NUM_THREADS=1
    python -m phase13.prep --workers 3
    python -m phase13.prep_cert --workers 3 | diff - phase13/prep_cert.json
    python -m phase13.prep_witness | diff - phase13/prep_witness.json

Optional exploration with three concurrent starts at most.

    work=$(mktemp -d)
    g++ -O3 -march=native -ffp-contract=off -fno-math-errno -fno-signed-zeros -fcx-limited-range -fPIC -shared phase13/prep_search.cpp -o "$work/prep.so"
    export work
    seq 0 17 | xargs -P3 -I{} sh -c 'python -m phase13.prep_search "$work/prep.so" {} >"$work/opt{}.json"'
    python -m phase13.prep --workers 3 --search-dir "$work"
