# Estimating a checkerboard coherence by using the interaction

**Scope.** This exploratory calculation followed the [failed 128 ns rotation](DEVICE.md). The certificate applies to the specified closed, piecewise-constant Hamiltonian on the eight labelled sites of the missing-corner geometry. Its conclusion concerns every input density matrix at the end of preparation. It does not cover filtering, timing drift, calibration error, decoherence, misclassification, QuTiP discretization or a physical device. No shots were taken on hardware.

## Construction

The idea is to rotate a *single effect* close to the desired projector, reject interference across excitation sectors by cycling the global optical phase, then correct the diagonal using one computational readout distribution. A pulse sequence does not have to implement a product basis change to measure a particular fidelity.

Let N be the number of excited sites and V the diagonal Rydberg interaction. A constant segment uses

    H(φ) = V − δN + (Ω/2) Σᵢ [cos(φ)Xᵢ + sin(φ)Yᵢ].

Use 352 ns idle, then 54 consecutive 80 ns pulses, with one common phase per sequence. Coefficients in [repair_device.py](repair_device.py) are listed in reverse chronological order in billionths of rad/µs. Including the 1000 ns preparation, nominal duration is 5672 ns. The commands satisfy the clock, amplitude and duration bounds of the simulated global channel. Let r be the all-zero output row at phase zero including idle. Since D=exp(iφN) conjugates the whole evolution, the output row for input x is rₓ exp(−iφ |x|), where |x| is its Hamming weight.

Average the all-zero probability over nine phases 2πk/9. Every nonzero weight difference has magnitude at most eight, so this measures the expectation of the matrix

    Q(r)ᵢⱼ = conjugate(rᵢ) rⱼ 1{|i|=|j|}.

For n sites this projection works with n+1 phases. It discards exactly the cross-sector entries of the rank-one effect. A single surviving sector can still contain many unwanted terms. The control schedule suppresses them for this geometry and target.

Let F project onto the equal, positive superposition of words 85 and 170. For an approximation u to r, assign the Z-basis outcome i the score

    zᵢ = Fᵢᵢ − |uᵢ|².

The practical estimator is the mean all-zero frequency plus the empirical average of z in fresh Z shots. The implemented expectation is Tr ρ[Q(r)+diag(z)]. The correction does not require the unknown populations ahead of time. Its coefficients are supplied as exact integers divided by the square of the state scale in the report.

## A bound independent of the prepared state

For any unit row r and approximation u within Euclidean error ε, the outer products differ in operator norm by at most ε(2+ε), by adding and subtracting one mixed outer product. The sector projection is a convex average of unitary conjugations and cannot increase this norm. Consequently

    |Tr ρ[Q(r)+diag(z)−F]| ≤ ‖offdiag(Q(u)−F)‖F + ε(2+ε).

The norm on the right is Frobenius. After scaling, every squared term is an integer. The verifier rounds the square root upward and checks the resulting rational bound against 1/100. For the embedded schedule the bound is **less than 0.004676** in absolute fidelity. This argument uses a written proof and executable integer arithmetic outside Lean.

### Bounding the propagated row

At phase zero each Hamiltonian is real symmetric. Transposition turns the desired row into a column calculated by applying the reversed list to the all-zero state, ending with the idle. The pair energies use the rational value 865723.02 divided by the cube of the squared distance in µm. Each 1 ns substep is governed in normalized time by an anti-Hermitian generator G=−iH/1000.

Store complex coefficient components on the lattice with spacing 1/S, S=10²¹. Take b₀ as the incoming numerical column. For j from 1 through 18, floor the real and imaginary parts of G bⱼ₋₁/j to that lattice to obtain bⱼ. Each rounding changes the Euclidean vector by at most √512/S < 23/S. The outgoing column is the exact sum on that lattice.

For the degree-18 polynomial p(t)=Σ bⱼtʲ, integrate the norm of p′−Gp from zero to one. Each lower term contributes at most 23/S, since integrating j t^(j−1) gives one. The final term contributes at most ‖G b₁₈/19‖₂. Bound this by the sum of absolute lattice components of one further floored coefficient plus 23/S. Variation of constants and unitarity show that the incoming error increases by at most this integrated defect. Summing all substeps gives ε ≤ 2215648/S. The argument avoids any assumption about floating-point eigensolver accuracy.

## Search and independent checks

The schedule was found by exploratory bounded numerical optimization. We started with 27 segments of 160 ns, a 320 ns idle, a smooth amplitude envelope and a detuning sweep. Reflection across the diagonal reduced the dynamics from 256 to 144 dimensions for this objective. L-BFGS-B optimized all-zero transfer from the target with derivatives of the matrix exponential. Splitting each segment into two, the objective became the squared Frobenius term above. The final stage adjusted the idle to 352 ns to accommodate phase scheduling. The search inspected intermediate results and controls. The reproducible witness is the schedule. The exploratory optimizer trace was not archived. No optimality claim is made.

A separate dense eigendecomposition on 256 states yields Frobenius error 0.004676 and operator norm 0.003512 to six decimals. Over the 16 previously selected states the largest absolute numerical bias is 0.001078. The certificate uses no test state. The independently propagated hardware-input stress tests with the original correction illustrate loss of accuracy.

| Readout perturbation | Operator norm error | Largest selected absolute error |
|---|---:|---:|
| Extra 4 ns idle | 0.01398 | 0.00641 |
| Drive gain 0.99 | 0.09612 | 0.03143 |
| Drive gain 1.01 | 0.09597 | 0.04157 |
| Interaction factor 1.001 | 0.00779 | 0.00291 |

The perturbed rows are numerical diagnostics, not uniform bounds over a continuous range. The nominal program has little control-error margin. The positive gain test concerns actual field deviation at fixed commands.

## Shot budget

For one fixed contrast of two means over eight matched pairs, allocate independent samples of 100 shots per phase and 100 Z shots per selection. The nine binary frequencies are averaged with equal weights. Let R be the range of the Z scores, less than 0.01650. The one-sided 95% Hoeffding radius for this contrast is

    √[log(20) (1/900 + R²/100) / 8] < 0.02043.

Add twice the deterministic allowance for a total under 0.02978. This is a fixed-design calculation under ideal independent sampling. It does not include feedback selection on the new shots, multiple comparisons or input-model error. These numbers do not represent a new experimental run.

## Reproduction

Run from the repository root with the Phase IX dependencies.

    OPENBLAS_NUM_THREADS=1 python -m phase10.repair_device
    OPENBLAS_NUM_THREADS=1 python -m phase10.repair_device after

The first command recomputes the integer certificate, numerical checks, sensitivity and shot allowance. The second additionally emulates the first seed's two selections at all nine phases using QutipBackendV2 on the pinned checkout and unmodulated command inputs. This diagnostic tests 18 full sequences. Sampling and interpolation of discontinuous controls need separate scrutiny. The analytical guarantee is specific to the exact commanded Hamiltonian. Experimental validation would require a calibrated control transfer model and measurement error bounds.

Across the 18 native sequences, the maximum difference in all-zero probability from the dense propagation was 0.000383 or less. Applying the same diagonal correction, the signed and periodic estimates respectively were 0.001692 and 0.024657. Direct target fidelities were 0.000627 and 0.024226. Their absolute discrepancies were 0.001065 and 0.000431 or less. Both target fidelities are small, so this is a narrow transfer check. See [the continuous-gain repair](ROBUST.md) for a separate schedule with a wider model guarantee.
