# Fidelity readout with filtered pulses

## Question and outcome

Can one still measure the phase-zero checkerboard fidelity with the Phase X all-zero estimator after Pulser-style modulation on the eight-site array? The [earlier schedule](../phase10/ROBUST.md) fails on the target itself, with absolute bias **above 0.1286619** at nominal gain. After redesign, the systematic error in the mean is **below 0.004216151** for every input density matrix and every static gain in [0.99, 1.01]. Both statements use the real-arithmetic filter and dynamics defined here. Native emulation provides an independent implementation check. No hardware run or calibrated hardware bound is claimed.

The [new command](filter_design.py) was found by exploratory bounded L-BFGS-B minimizing the mean squared Frobenius error of the phase-averaged effect over gains 0.99, 1, 1.01. The surrogate used a symmetric diagonal–drive–diagonal splitting at 1 ns, differentiated by backward propagation. The first 2,900 iterations used left-end samples starting from the earlier command. Another 1,400 used adjacent sample means. Parameters were scaled by 12.55 and 32, constrained to [0.001,1] and [−1.5,1.5] respectively in scaled units, then frozen at 6 decimal places in rad/µs. The final surrogate loss was 1.1703×10⁻⁵ or less. These search settings describe provenance. The search trace is not distributed. The embedded command suffices for exact replay of the bound without any optimizer.

## Mathematical experiment

Positions in site order are 5 µm times (1,0), (2,0), (2,1), (2,2), (1,2), (0,2), (0,1), (1,1). The first site is the most significant bit. The bit value 1 means Rydberg excitation. Write W for the sum of the eight occupation projectors, V for their pair interaction with coefficient 865723.02 rad µm⁶/µs divided by distance to the sixth power, and D = exp(iφW). The Hamiltonian is

    Hφ(s) = V − δ(s)W + g(s) Ω(s) D(Σ Xᵢ)D† / 2.

Time s runs from 0 to T = 4.852 µs. Phase φ is fixed within each pulse train. Prepare the input state at s = 0 with a fresh filter history. Issue 352 ns idle, 54 reversed-list commands at 80 ns each, then 180 ns guard. The two command coordinates are amplitude and detuning in 10⁻⁹ rad/µs. Gains apply to filtered amplitude alone. The room for gain variation describes a response uncertainty on the nominal command. Concatenating a preparation with nonzero filter memory would change the experiment.

For the all-zero row r of the phase-zero unitary, the row at φ is rD†. Average the all-zero probability over the nine phases 2πk/9. Weight differences range from −8 to 8, so the resulting effect Q is r†r with cross-weight entries deleted. The target F projects onto (|85⟩ + |170⟩)/√2. The estimation bias on state ρ is Tr ρ(Q−F). The operator norm controls it uniformly, and the Frobenius norm is a convenient upper bound. The two target words have equal weight, making the target itself a witness against the old schedule.

## Exact filter definition and error analysis

The model follows Pulser 1.9.0 [modulation](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-core/pulser/channels/base_channel.py#L519-L584), [rise time](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-core/pulser/channels/modulation.py#L98-L116) and [sampling](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-core/pulser/sampler/samples.py#L426-L427). It uses the 8 MHz channel parameter in Pulser's convention. Pad the 4,852 one-nanosecond command samples on both sides by 85 zeros for amplitude and 170 for detuning. The latter uses edge padding with both endpoints zero. On these arrays of length M = 5022 or 5192 multiply each DFT component by

    hⱼ = 2^(−31250 j² / M²),   j = min(k,M−k).

After inverse transformation, take the first 4,852 amplitude samples and the same number starting at offset 85 for detuning. In original command coordinates both kernels therefore act at lag t−85−u for input u and output t. Append a zero at time 4,852 and interpolate on the uniform grid by the not-a-knot cubic spline. See the [terminal sample](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-simulation/pulser_simulation/simulation.py#L172-L173), [Hamiltonian construction](https://github.com/pasqal-io/Pulser/blob/v1.9.0/pulser-simulation/pulser_simulation/hamiltonian.py#L436), and QuTiP 5.3.1 [default order](https://github.com/qutip/qutip/blob/v5.3.1/qutip/core/cy/qobjevo.pyx#L191) and [spline evaluation](https://github.com/qutip/qutip/blob/v5.3.1/qutip/core/cy/coefficient.pyx#L460-L474). The phase is constant on the ideal waveform. The native diagnostic checks the complex drive, including padding. Tiny floating-point tails and finite solver tolerances are outside the proof.

[filter_kernel.py](filter_kernel.py) avoids trusting a numerical FFT. The following absolute bounds use S = 10⁴⁰ and Q₀ = 10¹².

1. Machin's formula uses 40 alternating terms in each arctangent. The remainder is at most 16/(81·5⁸¹) + 4/(81·239⁸¹). For ln 2 use 50 terms of twice arctanh(1/3), with tail at most 2/(101·3¹⁰¹)(9/8). Both constants after flooring are within 2/S.
2. Center cosine arguments in [0,π]. Argument rounding costs at most 3/S. Degree-68 cosine truncation costs at most 3.15⁷⁰/70!. Each Horner floor costs at most 1/S locally. Its total amplified contribution is at most cosh(3.15)/S, so total error is below 100/S. For retained frequencies evaluate exp(−y) with y = (31250 ln 2)j²/(128M²) below one. The degree-42 series costs at most 1/43!, floors below 3/S and argument error at most 3/S. Seven squarings with local error ≤1/S and amplification ≤3 give final error below 10⁶/S.
3. At cutoff 31250 j² ≥ 96 M² omit the component, including Nyquist. Each omitted weight is at most 2⁻⁹⁶. The real inverse DFT kernel is a normalized sum of cosine-weight products. Including its floor its error is below 10⁻²⁷ per entry. Prefix sums of two kernel periods implement each constant block exactly on this lattice. Convolution over at most 4,852 samples of magnitude at most 48, then flooring to Q₀, costs below 2/Q₀ per output sample.
4. Measure second derivatives in grid units and sample errors in lattice units. Let dᵢ be a centered second difference. The spline second derivatives m satisfy mᵢ₋₁ + 4mᵢ + mᵢ₊₁ = 6dᵢ in the interior. Not-a-knot gives m₀ = 2m₁−m₂, hence m₁ = d₁, and the reflected condition at the other end. The program checks interior residual ≤6. Errors at the first and last interior knots are ≤8. At any remaining interior maximum of absolute error E, diagonal dominance gives 2E ≤ 6 + 6·8, hence E ≤ 27. End errors are ≤ 2·8 + 27 = 43. The cubic correction to linear interpolation has basis functions (x³−x)/6 and its reflection, with absolute sum ≤1/8. Thus each continuous waveform error is below (2 + 43/8)/Q₀ < 8/Q₀.

By unitary variation of constants, the vector norm error is at most the integrated Hamiltonian error, (4·1.01+8)T·8/Q₀ = 4.6734464×10⁻¹⁰. The same bound applies to each probability by centering the projector at I/2. This charge is added once after gain interpolation.

## Piecewise polynomial propagation

[Static](filter_certificate.py) and [ramp](filter_drift.py) checks propagate the transposed phase-zero evolution from the all-zero basis column. Each instantaneous Hamiltonian is real symmetric, so the transposed product follows the reversed schedule with unchanged sign. The diagonal reflection of the array permutes sites and preserves both the interaction and the all-zero input. The code checks the symmetry and evaluates one coordinate per orbit. Each single-bit flip in the X sum retains its multiplicity. There are at most two words per orbit.

Let x run from 0 to 1 in one reversed nanosecond and write the generator as −iH/1000 = Σ Gⱼ xʲ. Its degree d is 3 for static gain, 4 for affine gain. For the latter, in reversed interval j starting at zero, physical time is s/T = (N−j−x)/N, N = 4852. Keep coefficients b₀,…,bₚ on a lattice of denominator 10²⁰. Starting at the previous endpoint, round each real and imaginary component down in

    bₙ = (Σₐ Gₐ bₙ₋₁₋ₐ) / n,

using zero for negative subscripts. Use p = 13 for static gain and p = 10 for affine gain. Let y be the resulting polynomial. Each retained coefficient defect in y′−Gy integrates to norm at most √512/10²⁰ < 23/10²⁰ because the factor n cancels the integral of xⁿ⁻¹. For n = p+1,…,p+d+1 keep bₙ zero, compute the rounded right-hand side, and add its full real-plus-imaginary ℓ¹ norm plus 23/10²⁰. Doubling the representative ℓ¹ sum bounds the full norm. There are no higher defects. Variation of constants under a skew-Hermitian generator bounds the endpoint error by the sum of integrated residuals, with no exponential amplification. The largest numerical row error was below 5.70×10⁻¹⁴ for the static redesign and 1.15×10⁻¹³ for the drift calculation. The distinct filter error above remains payable.

## From gain nodes to continuous guarantees

The static proof uses the [Phase X interpolation argument](../phase10/ROBUST.md) with the filtered controls, including idle and guard. In node coordinate a = 400(g−0.99), use nine integer nodes. Bound the absolute integrated amplitude by integrating each absolute polynomial coefficient times its monomial. The result is below 29.954. At a node with row error ε, the outer product error is at most ε(2+ε), still valid after averaging over phases. Compute a rational Gram matrix of approximate effects minus F. For any two rows the Frobenius inner product between the two effects equals the sum over weights of squared restricted row overlaps. Subtract the two target overlaps and add one. On each unit interval bound the squared Frobenius norm of the interpolant by its largest Bernstein coefficient and take an upward-rounded square root. Charge the row errors using absolute bounds on the Lagrange basis functions. The ninth-derivative remainder uses commutator length J = (8/400)∫|Ω|ds, giving J⁹ |∏ᵢ(a−i)|/(2·9!). The maximum sum plus filtering is 0.004216150016 or less.

### Exploratory linear drift extension

Allow g(s) = (1−s/T)g₀ + (s/T)g₁ with **independently chosen endpoints** in the same interval. In each endpoint coordinate x = 200(g₀−0.99), y = 200(g₁−0.99) use five nodes 0,…,4. The gain multiplies the already filtered amplitude. Endpoint derivative lengths Jₓ,Jᵧ are bounded by (8/200)∫|Ω|ds weighted respectively by 1−s/T and s/T. Use the maximum of each weight on each nanosecond. This gives bounds below 0.587175 and 0.611201.

For any density matrix consider f(x,y) = Tr ρ(Q−F). For p+q > 0 its mixed derivative satisfies

    |∂ₓᵖ ∂ᵧᑫ f| ≤ Jₓᵖ Jᵧᑫ / 2.

To see this, expand the shifted Heisenberg evolution in the interaction picture of an arbitrary real base point. Center the initial all-zero effect at I/2. Unitary conjugation preserves the norm 1/2. Each insertion is a linear combination of endpoint commutators with norms bounded by the integrands defining Jₓ,Jᵧ. Summing all orderings of p and q insertions over the ordered simplex gives a coefficient bounded by Jₓᵖ Jᵧᑫ / (2 p! q!). This follows by partitioning the labeled time cube into ordered regions and dividing by p! q! for within-type permutations. The absolutely convergent exponential majorant justifies differentiation. The same argument for the row itself replaces each J by J/2 and removes the leading 1/2 because the generator acts on vectors instead of observables.

Let Lₓ,Lᵧ be the univariate interpolators, Rᵢ = I−Lᵢ, and mᵢ = max |∏ⱼ(t−j)|/5! on the current cell coordinate, bounded by absolute Bernstein coefficients. Set rᵢ = mᵢ Jᵢ⁵. Bound the local Lebesgue factor Λᵢ by the largest sum of absolute Lagrange coefficients at one Bernstein index. Two checks give separate valid remainder bounds.

* Telescoping gives I−LₓLᵧ = Rₓ + LₓRᵧ or the reverse ordering. The bound is min(rₓ + Λₓrᵧ, rᵧ + Λᵧrₓ)/2.
* Inclusion and exclusion give I−LₓLᵧ = Rₓ + Rᵧ − RₓRᵧ. Apply the scalar x remainder to Rᵧ f. Differentiation in x commutes with Rᵧ, so apply the y remainder to ∂ₓ⁵ f, using the mixed derivative above. The total is at most (rₓ + rᵧ + rₓrᵧ)/2.

For each of 16 cells form the Bernstein coefficients of the operator interpolant. These are linear combinations of the 25 approximate node effects minus F. The tensor Bernstein basis is nonnegative and sums to one. Hence the largest Frobenius norm of a coefficient bounds the interpolant. Evaluate each coefficient norm by the rational Gram matrix, and likewise bound the propagated errors by absolute weights. Adding the corresponding cell remainder and filter cost gives **0.015924682** by telescoping and **0.013661049** by the mixed estimate, both rounded outward. Neither calculation covers arbitrary time dependence within a shot.

## Shot protocol and conditional sign guarantee

The phase average assumes a common gain profile across the nine settings. A fixed sequence of settings can break this condition. The [phase-locked witness](../runs/20261225-phase-xi/adversary.json) has bias exceeding 0.02720. To retain the guarantee while gains vary between shots, take **one fresh uniform choice among all nine phases per shot**. Conditional on the past, the state and the gain profile, the phase must remain uniform. For instance, sample after the profile has been fixed. Gains may depend on previous outcomes. The hardware response must not depend on the new phase beyond the specified conjugation. A random permutation without replacement does not satisfy this conditional uniformity.

For a post-hoc check use the 48 signed and 48 periodic selections of [Phase X](../runs/20261225-phase-x/amplitudes.npz) on geometry index 2 across all four conditions, Bayesian method index 0, including repeats. Treat each stored complex vector as normalized. Truncate real and imaginary parts toward zero after scaling by 2⁵⁰. Their Euclidean truncation error is at most √512/2⁵⁰. The truncated norm is checked to be at least 1/2. Normalizing both vectors therefore costs at most 4√512/2⁵⁰ < 92/2⁵⁰ by the reverse triangle inequality. Centering a probability effect at I/2 gives the same expectation error bound. Inner products use exact integer arithmetic with the squared truncated norm as denominator.

For a normalized state ψ, the phase-averaged probability is the squared norm of the vector with entries Σᵢ rᵢ ψᵢ in each weight sector. [Static sign analysis](filter_sign.py) interpolates these probabilities directly and uses the scalar Bernstein enclosure plus all residuals. For the [ramp analysis](filter_ramp_sign.py), directly interpolating probabilities gives a large remainder. Instead interpolate the **row before squaring**. By testing against every real linear functional of norm one, the vector version of the telescoping remainder follows from the row derivative bound. Use rᵢ = mᵢ(Jᵢ/2)⁵, no 1/2 prefactor, and add ΛₓΛᵧ times the largest node row error. The resulting row error is below 0.000335639. Sector contraction with normalized ψ is a contraction by Cauchy–Schwarz. If the squared interpolated sector norm has upper bound H, the probability error is at most 2√H ε + ε² plus filter and input charges.

To compute H and a corresponding lower bound, form the real Gram matrix of all 25 complex sector vectors. Regroup its indices (i,j),(i′,j′) as (i,i′),(j,j′). Left and right multiplication by the Bernstein coefficient maps of products ℓᵢℓᵢ′ and ℓⱼℓⱼ′ yields the degree-(8,8) coefficient net of the squared norm, covering all cells. Minima and maxima enclose the polynomial. The arrays use Python integers in object storage to avoid machine integer overflow.

| Allowed gain within each shot | Periodic minus signed conditional mean, rounded outward | Ideal shots | Corrected shots |
|---|---:|---:|---:|
| Constant | [−0.003372816, −0.002549496] | 470,496 | 701,760 |
| Linear ramp | [−0.005178789, −0.000733051] | 5,720,832 | 8,517,984 |

The true fidelity contrast is below −0.002967251. Each row allows independently varying profiles for every shot. The counts suffice to make a nonnegative estimate have probability below 5% on these fixed states under the assumptions. This is a conservative planning result with no executed shots. It gives no confidence interval for an unknown population, preparation error, or scientific ranking outside these states.

For the corrected column assume independent detection flips 0→1 with probability 0.01 and 1→0 with probability 0.05. Multiply the eight factors 95/94 on a reported zero and −5/94 on a reported one. The conditional mean is the true all-zero indicator. Write v₀,v₁ for the single-site second moments conditional on the actual bit. They equal (99·95² + 5²)/(100·94²) and (5·95² + 95·5²)/(100·94²). The product second moment is bounded by p v₀⁸ + (1−p)v₁v₀⁷ for all-zero probability p. The score width R is (95/94)⁷(100/94). For ideal readout take v₀ = 1, v₁ = 0, R = 1.

With m shots per selection and arm sign ±1, subtract each shot's conditional mean to obtain martingale differences bounded above by R. Let h bound the sum of the two arm mean probabilities, and let G be the magnitude of the negative upper bound on the contrast. The predictable quadratic variation is at most 48m V, where V = h v₀⁸ + (2−h)v₁v₀⁷. Nonnegative contrast requires an upward fluctuation of at least 48m G. [Freedman's inequality, scalar form, Theorem 1.1](https://doi.org/10.1214/ECP.v16-1624) bounds this probability by exp(−48m G²/[2(V + RG/3)]). Taking m = ceil(6(V+RG/3)/(48G²)) suffices since exp(−3) < 0.05. Counts use the exact rational bounds before display rounding.

## Physical limits

[filter_limits.py](filter_limits.py) examines a specified local Lindblad model. At each site use dephasing jump √(γ/2) Z and decay jump √κ |0⟩⟨1|, with γ,κ in µs⁻¹. Thus a single coherence decays at rate γ+κ/2 in the absence of drive. These parameters are hypothetical. For a jump L the dual dissipator has norm at most 2‖L‖² on operators and annihilates I. Center effects at I/2 and use contraction of unital completely positive evolution on self-adjoint operators. Integrating the generator difference then costs at most T(4γ+8κ). Similarly a residual gain error bounded pointwise by b and detuning error by c rad/µs cost at most 4b∫|Ω|ds + 4Tc, centering W at 4I for detuning. A conservative total addition to either uniform bound is

    119.813 b + 19.408 c + 19.408 γ + 38.816 κ.

These are sufficient allowances, potentially very loose. For independently miscalibrated flips at most η away from either specified probability, each expected inverse factor is within η/0.94 of its ideal value, so the additional product bias is at most (1+η/0.94)⁸−1. For η = 10⁻⁴ this is below 0.000852. The shot counts above require exact calibration and the unperturbed model. Correlated errors, leakage and state-dependent gains require a separate analysis.

**A necessary boundary from the prefix.** Take the even and odd checkerboard cats, whose target probabilities are 1 and 0. During the first τ = 0.330 µs the integrated amplitude is below 4.318×10⁻⁵, including filter error. Omitting drive for this prefix changes either evolved state in trace distance by at most e = 4·1.01∫[0,τ] |Ω|ds < 0.000174439, by variation of constants, trace-norm contraction and the commutator bound. Without drive the difference of the two states has only the two complementary off-diagonal entries. The interaction and detuning give only a phase. A decay jump cannot act nontrivially on both sides of either complementary entry. Their trace distance therefore becomes exp(−(8γ+4κ)τ). With drive it is at most that value plus 2e.

Any common downstream quantum channel and measurement with event effect in [0,I] can produce a difference of probabilities at most that trace distance. The same holds for a mixture of settings independent of which cat was input, and for exact inverse detection correction in expectation. Hence at least one absolute bias is at least

    (1−exp(−(8γ+4κ)τ))/2 − e.

At 8γ+4κ ≥ 0.128 µs⁻¹ this exceeds **0.02049950**, using exp(−z) ≤ 1−z+z²/2 at the threshold and monotonicity beyond. This obstruction also holds if all controls after that prefix are redesigned while its waveform stays fixed. It does not cover a shorter prefix, extra information about the input, or unbounded or signed reconstructions whose effective quantum observable lies outside [0,I]. The sufficient and necessary noise conditions leave a gap.

## Native comparison and replay

[Pulser 1.9.0, QuTiP 5.3.1](../runs/20261225-phase-xi/packages.txt) with modulation enabled, no shot sampling and no noise were run independently of the certificate. Inject the first signed and periodic Phase IX states returned by [inputs](../phase10/device.py), plus the even and odd cats. In each of nine settings rebuild the global channel. The native sampler and an independent NumPy FFT agreed to below 2.2×10⁻¹⁴ in amplitude and detuning. Mean signed errors are shown below.

| Command | Signed input | Periodic input | Even cat | Odd cat |
|---|---:|---:|---:|---:|
| [Phase X filtered](../runs/20261225-phase-xi/filter_native.json) | +0.045853 | +0.088212 | −0.128663 | +0.083359 |
| [Redesigned](../runs/20261225-phase-xi/filter_repair.json) | −0.00000297 | +0.00005980 | −0.00074053 | +0.000000151 |

A separate [DOP853 calculation](stress.py) evolves a full 256-component vector with SciPy's cubic spline. [Numerical diagnostics](filter_check.py) compare the lattice and FFT samples, test the cubic interpolation at eleven locations per interval and compare three off-grid ramp effects with tensor interpolation of independently integrated node effects. Maximum differences were below 1.02×10⁻¹² at knots, 1.22×10⁻¹² on the cubic grid and 1.02×10⁻⁸ in operator norm for the three off-grid residuals. The diagnostic also checks exact degree-four reproduction and the degree-five error product at rational points. These probes are implementation checks. The analytic derivative proof and rational coefficient bounds carry the continuous guarantee.

Run from the repository root with the archived data and dependencies above.

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    python -m phase11.filter_native
    python -m phase11.filter_native --repair
    python -m phase11.filter_certificate --workers 3
    python -m phase11.filter_drift --workers 3
    python -m phase11.filter_check
    python -m phase11.filter_limits

The optional flag `--rows PATH` on the static certificate exports the nine integer rows and numerical residual estimates. Local node calculations took approximately 165 CPU seconds for the original nominal point plus nine static nodes and 384 CPU seconds for 25 ramp nodes. Both ran with four workers, about 52 and 112 elapsed seconds respectively. All interpolation bounds, witness inequalities and shot ceilings use integer or rational arithmetic. Decimal JSON fields are nearest floating-point displays. The gain uniform bounds additionally include exact numerators and denominators. Trust rests on the model, frozen data, the written argument, Python arithmetic and the implementation. No machine-checked proof of these dynamics is claimed.
