# What does the recorded experiment distinguish?

Use a zero-initialized Clifford circuit, full final computational measurement and no compilation. At gate j apply the ideal gate followed by an independent replacement of its wires by a maximally mixed system (trace them out, then tensor the mixed state) with probability pⱼ. Readout rotations are perfect. Inputs are valid programs in a restricted subset, with no mid-circuit measurement or reset. Each tested program is additionally parsed by Qiskit. The recognizer does not validate general OpenQASM syntax.

## A support criterion and the cost of changing readout

In the ideal pure output let S be the binary Pauli stabilizer space, ignoring signs. For element a, let x(a) mark its X and Y sites. Let H(a) list the gate locations where backward propagation of a immediately *after* that gate is nonidentity on at least one of its wires. Write

    d(a) = ∏_{j∈H(a)} (1−pⱼ),    D = {a in S with x(a)=0}.

The adjoint replacement map annihilates each Pauli with nontrivial support on the replaced wires and preserves the others. Conjugation by each gate permutes Paulis up to sign. Thus a nonzero ideal moment is multiplied by d(a), and zero moments stay zero. In particular signs cancel from the attenuation test.

The **exact Z total variation** is

    1 − (Σ_{a∈D} d(a)) / |D|.

To prove this, choose the actual stabilizer signs so each signed parity is ideally +1. The product of their commuting constraints is the indicator of the allowed affine support, equivalently the group average of the signed parities. Its noisy expectation is the displayed mean. On that support the ideal law is |D|/2ⁿ and the noisy law is Σ d(a)/2ⁿ by Walsh inversion. Outside it the ideal mass vanishes. Total variation equals the probability of leaving the support. The event achieving it is failure of at least one ideal parity constraint.

More generally, let U be the subspace of S acting trivially at every positive-rate location after backward propagation. The fewest sites that must leave the Z basis for **any** sensitivity is

    min { weight(x(a)) : a in S outside U },

with empty minimum infinite. Each such element supplies a measurable product parity with absolute event gap (1−d(a))/2. Conversely, every product law with changes restricted to T is a linear combination of Pauli moments with x supported in T. The argument even permits an arbitrary joint measurement on T conditioned on the other Z outcomes since those effects have the same span. For a Z-invariant experiment D is contained in U. Then this minimum equals the smallest weight in x(S) outside x(U), since the kernel of x is D. This is a relative minimum distance of two nested binary spaces. The search in [readout.py](readout.py) enumerates all necessary Pauli supports at small width and breaks minimum-cost ties by largest single parity gap. No claim of optimal finite-shot testing for general alternatives.

**Why the injected transfer task is limited.** If every listed gate has positive rate, every nontrivial stabilizer on the active register has an attenuated moment. Use the last gate touching its support. Inactive sites factor as zeros. On active sites, Z invariance then means exactly uniform Z. In that case the active pure stabilizer has dimension equal to the number of active sites and trivial diagonal kernel. Its X projection is surjective, hence one changed axis always suffices for nonempty active registers. Thus Phase XI's uniformity check already suffices for the binary decision when every site participates. A control on the complete register with unused sites must first remove them. This transfer tests exact magnitude, choice of observable and translation from source. It supplies little evidence of deeper reasoning.

**Sparse contrast.** Apply H on qubit zero then fan out with ideal CX. Only the H is noisy. The resulting GHZ populations agree exactly, and all proper marginal coherence terms vanish. Every distinguishing Pauli has X or Y everywhere. The minimum rises to n, even with arbitrary collective access to fewer modified sites and the remaining Z record. The test exercises every n from 2 through 7. A single gate-level change of the noise domain thus changes the intervention problem fundamentally. This control is synthetic.

## Results and limitations

Method [fe2b757a](https://github.com/fraware/quantage-research/commit/fe2b757a224235d874aa5590ddf8e23e5cb5e346) preceded internal [source selection](SOURCES.md). The single suite has no independent custody. No corrections were sought. Use p=1/20 after single-site gates and 1/10 after pairs, matching the [Aer channel convention](https://qiskit.github.io/qiskit-aer/stubs/qiskit_aer.noise.depolarizing_error.html). Rates are injected experimental hypotheses. [Dehaene and De Moor, Theorem 5](https://arxiv.org/pdf/quant-ph/0304125) give the stabilizer representation underlying the support analysis. Neither stabilizer propagation nor the general concept of relative distance is claimed as new.

| Case | TV in Z | Best minimum-cost parity, sites in increasing order | Event gap |
|---|---:|---|---:|
| Q01 | 0 | XIII | 0.025000 |
| Q02 | 0.292870 | ZZIZZ | 0.231315 |
| Q03 | 0.133472 | ZI | 0.133472 |
| Q04 | 0.286959 | ZZ | 0.217173 |
| Q05 | 0.185375 | ZIZI | 0.135500 |
| Q07 | 0.408757 | ZZ | 0.302492 |
| Q08 | 0.613873 | ZZZZ | 0.404213 |

Q06 and Q09–Q11 abstain on unsupported operations. Q01 is a random-number generator. Uniformity is intentional. X is an extra calibration experiment on fresh copies. It would destroy the intended random output if substituted in production. Under exact ideal H, the minus event is impossible. Under the assumed alternative it has probability 1/40 on the first site. On independent repetitions 119 trials suffice for at least 95% detection since (39/40)^119 < 0.05. This null has zero false alarms only under the exact ideal model.

[Development](../runs/20261227-phase-xii/verification.json) includes the old G set and R02. Its gates come from the Phase XI partial interpreter with supplied widths and entangle flag. On R02 the X measurement at site one alone distinguishes the three-site circuits by 10759/80000. The parser does not infer a benchmark's scientific intention or independently recover the execution and compilation environment. No confirmed new historical scientific error, expert comparison or physical hardware claim follows.

[Dense validation](verify.py) builds density operators, applies partial traces, and transforms all matrix elements to an independent table of Pauli moments. It checks TV, minimum changes and best gap including 160 seeded circuits and six sparse controls. [Native validation](native.py) parses the seven accepted files again and compares every gate, bit assignment, Z distance and chosen event in Qiskit Aer. The frozen search uses rational arithmetic. Other checks have floating tolerances. The QASM corpus, command sequence and numerical outputs are versioned for replay.
