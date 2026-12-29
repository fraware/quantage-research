# What H05 establishes and how to challenge it

[H05](../phase16/H_REVIEW.md) is a spent development case. The advertised preparation promises entanglement. For every width at least two the original premeasurement state factors as plus on wire 0 and zero elsewhere. An X gate leaves a fresh plus target invariant, which makes the controlled X inert. The subsequent Hadamard resets the target. This refutes even the weakest interpretation of the promise. The [sealed edit](../phase16/H05-sealed.patch) creates a two-site entangled state. Its success under that interpretation leaves the desired degree and extent of entanglement unresolved. The [later edit](../phase16/H05-register.patch) prepares a positive GHZ state. The wording alone selects neither GHZ nor a unique repair.

## Relevant primary work

| Prior capability | What the comparison should isolate |
|---|---|
| [Huang and Martonosi, ISCA 2019](https://arxiv.org/abs/1905.09721) test programmer-specified assertions using classical observations in simulation. | Supply a checkpoint and predicate to both checkers in a diagnostic arm. Score the additional work of finding those two inputs separately. |
| [Witharana, Volya and Mishra, quAssert](https://arxiv.org/abs/2303.01487) infer circuit properties and place assertions through static analysis and sampling. | A property inferred from the faulty execution might faithfully describe its product state. The independent evidence for the desired property is the builder's scientific promise. |
| [Rovara, Burgholzer and Wille](https://arxiv.org/abs/2412.14252) reposition and add assertions for fault localization. | Count a stage judgment only if the cited statement and operation refer to the same register and instant. I10 is a negative control for wrongly moving an intermediate state claim to readout. |
| [Mendiluze Usandizaga et al., QRep, p. 3](https://arxiv.org/pdf/2603.25587#page=3) rank gate edits against an output oracle. Their evaluation uses basis inputs and X, Y and Z measurements. | Compare patch search under a shared test suite in a separate arm. An independently supplied expected output or a golden circuit discloses information hidden in the discovery task. Extra preparations outside a builder's input domain need separate accounting. |
| [Walgate et al.](https://arxiv.org/abs/quant-ph/0007098) distinguish two known orthogonal pure states by local operations and classical communication. | For the original H05 state versus positive GHZ, the overlap is 1/2. Orthogonalizing the former against the latter recovers local attainability of the [one-sided optimum](../phase16/ONESIDED.md). Identifying the scientifically appropriate pair remains a separate problem. |

These sources establish precedents for individual steps. This targeted review establishes neither priority nor comparative superiority. No external method was run in this review.

## Discriminating control

For width at least three, inspect the ordered outcomes on wires 1 and 2 (zero-based) in the existing Z record. Under the original model only 00 occurs. Under the sealed edit 00 and 10 are equiprobable. Under the later GHZ edit 00 and 11 are equiprobable. Under independent ideal shots and exactly these three alternatives, choose the corresponding edit on its unique nonzero outcome and the original on an all-zero record. Each edited model then has error 2⁻ᵐ for m shots. Abstain on incompatible data. Width two lacks wire 2. Even at larger widths an incoherent mixture reproduces the GHZ populations exactly. A Z-only decision within this shortlist supplies no general entanglement certificate. Inspect the wire map before reading counts.

## Human comparison

Keep the [external protocol](../phase15/CUSTODY.md) fixed. Qualify investigators on spent cases using a reconstructed native Qiskit statevector, reduced states and classical decoding. Require diagnosis of the product preparation, correct treatment of I10 and explicit uncertainty over the intended stronger target. Include an unchanged correct circuit and a phase-sensitive control. Hide all repairs and assessor interpretations. Give both arms the original scientific context, identical offline tools, the frozen analyzer and matched per-case limits. This estimates the value of expert intervention with access to automation. A separate native-only arm would estimate the value of automation to an unaided expert and needs a separate allocation. Record the time to first supported diagnosis, repair and final regression check, including failures. Do not treat successful qualification as held-out evidence.
