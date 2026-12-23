# Inference from existing experimental workflows

The inputs are three **simulation tutorials** in [Pulser v1.1.1](https://github.com/pasqal-io/Pulser/tree/3c76eddcc2da7026518917ecea341cc9ffe389dc/tutorials). We examined their source before testing generated inputs. All indices below are zero-based, counting Markdown cells. The three experiments belong to one upstream project. They are public development evidence and excluded from the frozen expert pilot.

| Notebook relative to tutorials | Cells | Inferred structure |
|---|---|---|
| [applications/QAOA and QAA to solve a QUBO problem.ipynb](https://pulser.readthedocs.io/en/v1.1.1/tutorials/qubo.html) | 5, 33 | Five site means and ten pair means |
| [quantum_simulation/Bayesian Optimisation for antiferromagnetic state preparation.ipynb](https://pulser.readthedocs.io/en/v1.1.1/tutorials/optimization.html) | 20 | 78 unordered covariance entries including the diagonal on a 12-site ring |
| [quantum_simulation/Shadow estimation for VQS.ipynb](https://pulser.readthedocs.io/en/v1.1.1/tutorials/shadow_est.html) | 41, 73, 74 | 15 Pauli strings including four four-site products |

[The analyzer](science.py) recognizes reviewed function bodies by SHA-256 and parses the matrix, ring loop and Pauli data as syntax trees. It accepts different square literal matrices, aligned literal lists of Pauli terms and even ring widths 2–256. The meaning of the operator expressions comes from human review of these specific functions. It does not infer a general Python program's semantics. The analysis assumes the supplied cells are effective at the call site and the declared site order is correct.

The quadratic form contributes both orientations of every off-diagonal entry since the matrix is used in full. Diagonal bits square to themselves. For the connected estimator, terms are joint means minus products of marginal means. This is a plug-in covariance when supplied with counts. It can be biased for finite samples. For Pauli products, each string receives its own compatible-shot denominator and each nonidentity axis contributes the recorded sign. A missing basis makes the estimate undefined. We reject it before constructing energy. Exact rational arithmetic refers to decimal literals and supplied data, with no assertion of bitwise floating point equality.

## A ranking reversal on the ring

The ring function enumerates k from −6 to +6 inclusive. Both endpoints generate the same opposite-site pair list under addition modulo 12. The code counts that displacement twice. Compare with the alternative that uses each residue once. For the equal mixture of the zero word and word x, the latter gives

    (Σ_i (−1)^i x_i)² / 12.

The extra endpoint contributes Σ_i x_i x_{i+6 mod 12} / 12. This follows by substituting Cov(n_i,n_j)=x_i x_j / 4. The state-vector replay uses equal superpositions. Because all operators are diagonal, phases have no effect. Switching all bit labels to their complements preserves each covariance, including its diagonal.

| Second word x | Notebook | Each displacement once |
|---|---:|---:|
| 111111111111 | 1 | 0 |
| 000000000101 | 1/3 | 1/3 |
| 010101010101 | 7/2 | 3 |

The first two preparations exchange rank. Normalizing by the corresponding ideal alternating superposition score, 13 or 12 respectively, preserves the reversal. A pure basis histogram instead gives zero connected covariance everywhere. The notebook itself reports 13 in cell 24. This is a concrete question about the intended boundary convention. There is no independent adjudication that one convention was required. The preparations distinguish observables mathematically. Reachability with the optimized pulse family has not been demonstrated.

## A phase-blind score

The [optimization tutorial](https://pulser.readthedocs.io/en/v1.1.1/tutorials/optimization.html#structure-factor) describes a loss intended to vanish for the antiferromagnetic state and be positive otherwise. Its reference state in cell 24 is the equal positive superposition of checkerboard words a and b. The orthogonal negative superposition (a−b)/√2 also gives 13 and hence zero population-level loss. Every occupation statistic and every distribution of losses derived solely from these shots is identical on both states. This remains true under either endpoint convention. The result rules out uniqueness **if the target is that particular coherent state**. An objective that rewards alternating order regardless of phase may intentionally assign both states the same score.

The ambiguity has a discriminating experiment. The twelve-site product of Pauli X operators swaps a and b, giving expectation +1 for the positive superposition and −1 for the negative one. The replay checks this and their zero overlap. This is a theoretical additional measurement setting. No hardware implementation or pulse reachability is assumed.

At finite sample size M under independent perfect measurement, let p be the sample fraction on a. The normalized plug-in structure factor on this two-word support is 4p(1−p), since every covariance scales with p(1−p). Hence loss is (2p−1)² and its expectation on either state is 1/M. At the notebook's 1000 shots that is 0.001. The finite-sample loss need not vanish even on the reference. This calculation concerns the ideal estimator, not a measured optimization error.

## Reproduction and limits

From the repository root with Python 3.12, NumPy and QuTiP 5.3.1, run the following against a local checkout of pasqal-io/Pulser at 3c76eddcc2da7026518917ecea341cc9ffe389dc with the tutorials directory present.

    python -m unittest phase6.test_science
    python -m phase6.science pulser_v111

The second command checks the exact source digest of all six cells before compiling and executing those cells alone. No other notebook code runs. It compares all 32 five-bit preparations plus one mixed sample, 16 sign patterns with uneven basis coverage, three ring witnesses and both alternating superpositions against the original estimators. Comparisons use absolute tolerance 1e-10 and relative tolerance 1e-12. The logging environment determines the numerical packages, so this is a replay of selected historical source under contemporary dependencies. These checks cover no state-preparation hardware, measurement noise, changes in optimizer behavior, or claims of independent validation.
