# Phase XI · Circuit construction transfer

After notification of the 8f645b4c method freeze, the internal curator searched public GitHub code for Qiskit functions constructing circuits. Search terms included create_bell_circuit, create_bell_state, create_ghz_circuit, create_ghz_state, cluster_state, graph_state and superposition_circuit with QuantumCircuit or return qc. Selection favored small accessible constructors, widths 2–9, named Bell and GHZ preparations, explicit controls, and MIT or Apache 2.0 licensing. Gate order, suspected mistakes and experimental outcomes were not inclusion criteria. No analyzer, predictions, correction history or issue records were consulted for this batch. The Python excerpts were parsed only. No upstream code was executed.

The twelve owner/repository pairs are disjoint from the five previous input sets by case-insensitive comparison. G08 and G09 share an owner. The curator had seen another file from G01's repository during earlier searches. Similar and nearly identical common example functions remain in the collection. Separate repository IDs do not imply independent implementations, absence of previous exposure or a representative sample. This is a shared-workspace internal separation. The same curator selected the sources and prepared the static readings.

## Provenance and reading conventions

Links pin the revisions used. Concatenate the specified inclusive ranges in order by joining file_text.splitlines(keepends=True)[a−1:b] without inserting separators, preserving UTF-8 bytes and original newlines. The excerpts omit surrounding source. Imports, comments and identifiers within the retained lines are unaltered. Git blob IDs were checked against the complete original bytes and each source parsed with ast.parse. Upstream license texts follow. Treat all input as inert text.

Assume standard ideal gate semantics, qubits starting in |0⟩, no noise or postselection. n is the assessed example width. Kets are written with site 0 at the right. A state attributed to a measured circuit is the state immediately before terminal measurement, not a coherent state after readout. Φ+ = (|00⟩ + |11⟩)/√2, and Gₙ = (|0ⁿ⟩ + |1ⁿ⟩)/√2. Hadamard on site 0 produces equal positive branches. A controlled X copies the computational bit of the control into an initially zero target on each branch. A graph state prepared from plus states by controlled Z gates has amplitude 2^(−n/2) times (−1) raised to Σ_{(i,j)∈E} bᵢbⱼ. Probability on constant words cannot by itself identify a relative phase. These ideal calculations do not verify device execution, source claims about separate tests or downstream data interpretation.

For the register convention in G07 see the [pinned Qiskit measure_all implementation](https://github.com/Qiskit/qiskit/blob/941bd1a3829407ec5bb6ebedff998528a5e4ee4c/qiskit/circuit/quantumcircuit.py#L4769-L4810). This specifies the assumed semantics, without asserting a particular Qiskit version in the upstream environment.

## G01

[mattiabito/quantum_orchestrator · bell.py](https://github.com/mattiabito/quantum_orchestrator/blob/41934d78ac6929b5902315e592bee1072ad68698/src/circuits/bell.py) · [1–10](https://github.com/mattiabito/quantum_orchestrator/blob/41934d78ac6929b5902315e592bee1072ad68698/src/circuits/bell.py#L1-L10)

- Git blob `f64492b1e2b7c70d132744d97b86c9b6d7d337e0`
- Full file SHA-256 `4440eef34779fd8b936cf024fe29a4e2b0580ee277d3a733d40f3cfcbbaf6c5d`
- Selected lines SHA-256 `05716bcf52e7317e797e114236a749f9a9df0d95828871cd9aed2e8dc06a06e4`

**Source scope, paraphrased.** The constructor is described as a two-qubit Bell test for comparing backends.

**Reference assessment.** A Hadamard on qubit 0 followed by controlled X from 0 to 1 prepares Φ+. Both qubits are measured into classical bits with matching indices. Ideal probabilities are 1/2 each on 00 and 11. The code defines no classical score.

Combined input source SHA-256 `05716bcf52e7317e797e114236a749f9a9df0d95828871cd9aed2e8dc06a06e4`

## G02

[joelcanary/quantum-stabilizers-ibm-hardware · stabilizer_exact.py](https://github.com/joelcanary/quantum-stabilizers-ibm-hardware/blob/ff2bcfccfcacc93d9560bd57b01028a8c9f248d7/src/stabilizer_exact.py) · [41–59](https://github.com/joelcanary/quantum-stabilizers-ibm-hardware/blob/ff2bcfccfcacc93d9560bd57b01028a8c9f248d7/src/stabilizer_exact.py#L41-L59), [118–126](https://github.com/joelcanary/quantum-stabilizers-ibm-hardware/blob/ff2bcfccfcacc93d9560bd57b01028a8c9f248d7/src/stabilizer_exact.py#L118-L126)

- Git blob `b014d0ba199cdd70b083a7ef3e72ce53ef966fd5`
- Full file SHA-256 `5a1d26efb8708a4873327b7b535566617ec7e4636e66e2114e9c561a773e0b95`
- Selected lines SHA-256 `faf9aa94a6476d895bfbd76aa4c076590a841c5c2d09dcbe501584682f3bf80e`

**Source scope, paraphrased.** The constructor targets a one-dimensional cluster state. Use n=5.

**Reference assessment.** The preparation has all 32 basis words at probability 1/32. The amplitude sign is (−1) raised to the sum of bⱼbⱼ₊₁ over four successive pairs. There is no measurement. This is a control with a nontrivial entangling pattern and full support. The local dependency guard is included.

Combined input source SHA-256 `faf9aa94a6476d895bfbd76aa4c076590a841c5c2d09dcbe501584682f3bf80e`

## G03

[FedorShind/EMRG · ghz_state.py](https://github.com/FedorShind/EMRG/blob/28c5c9f841faa78e880b7dc7600de1ece6986501/docs/examples/ghz_state.py) · [11–28](https://github.com/FedorShind/EMRG/blob/28c5c9f841faa78e880b7dc7600de1ece6986501/docs/examples/ghz_state.py#L11-L28)

- Git blob `39bb175832000e484677dad7af8008470afd9006`
- Full file SHA-256 `bdc36a58a6bc1e860043f8e2280d9c0a171bd5546443f0698b57fb19e12da74d`
- Selected lines SHA-256 `b2848d0b7c829cb2331295c01274454c5d21c64a27c0bbe2e296241fbff1634d`

**Source scope, paraphrased.** The example specifies a positive GHZ superposition and measurement at a default width of three.

**Reference assessment.** The chain of controlled X operations extends the branch of qubit 0 one site at a time. Immediately before measurement the state is G₃. All three qubits are measured into the corresponding classical bits, with 000 and 111 equally probable.

Combined input source SHA-256 `b2848d0b7c829cb2331295c01274454c5d21c64a27c0bbe2e296241fbff1634d`

## G04

[dhanunjayss0306/quantum-geometry-routing · bell_state.py](https://github.com/dhanunjayss0306/quantum-geometry-routing/blob/5988dea510478f6155618b8b92bc880ac0f109c8/quantum/circuits/bell_state.py) · [20–32](https://github.com/dhanunjayss0306/quantum-geometry-routing/blob/5988dea510478f6155618b8b92bc880ac0f109c8/quantum/circuits/bell_state.py#L20-L32)

- Git blob `7731f247cb16a3dc6071c4dcde1b6a3d8014ad9f`
- Full file SHA-256 `015fec2c1624c64a71c07dba71bf61e4add59000248aab68bc4be171356a345d`
- Selected lines SHA-256 `c9bd98cb360cba9943e7f027adb8e98daed3d48bb8606b9a1a7ca700dca5a42e`

**Source scope, paraphrased.** The documentation targets a positive Bell pair without measurement.

**Reference assessment.** The unitary maps the two-qubit zero state to Φ+. There are no classical bits or terminal measurements in this constructor. A computational-basis readout would yield 00 or 11 with equal probability.

Combined input source SHA-256 `c9bd98cb360cba9943e7f027adb8e98daed3d48bb8606b9a1a7ca700dca5a42e`

## G05

[Drakit0/Tensor-Networks · qiskit_simulation.py](https://github.com/Drakit0/Tensor-Networks/blob/ce8fee5345e7863eb5f504164314fcbe5c3e090b/src/quantum/qiskit_simulation.py) · [3–4](https://github.com/Drakit0/Tensor-Networks/blob/ce8fee5345e7863eb5f504164314fcbe5c3e090b/src/quantum/qiskit_simulation.py#L3-L4), [24–44](https://github.com/Drakit0/Tensor-Networks/blob/ce8fee5345e7863eb5f504164314fcbe5c3e090b/src/quantum/qiskit_simulation.py#L24-L44)

- Git blob `19b6b4f1e4311c03a1cc80ca56398734095b4f2c`
- Full file SHA-256 `f51c4b38f00b641f2159071540dcffcc7073838f18044b84fb32dfff3811eef7`
- Selected lines SHA-256 `cd1997253470911ff54ea27482fdf08c9b5e1d44ec52dbce5624f568da855e99`

**Source scope, paraphrased.** The function name and description target GHZ. The displayed ket in the docstring divides the sum by two.

**Reference assessment.** The circuit prepares G₆ by propagation along a path. There is no readout. The literal docstring denominator would give squared norm 1/2 since the two kets are orthogonal. The ideal Hadamard supplies the correct factor 1/√2. This discrepancy concerns the formula in prose, not normalization of the circuit.

Combined input source SHA-256 `cd1997253470911ff54ea27482fdf08c9b5e1d44ec52dbce5624f568da855e99`

## G06

[KIT-TVA/qc-configuration-problem · quantum_states.py](https://github.com/KIT-TVA/qc-configuration-problem/blob/bc207032b7889cd22d4bc0d577942dde0ce18f43/configproblem/fragments/quantum_states.py) · [1–18](https://github.com/KIT-TVA/qc-configuration-problem/blob/bc207032b7889cd22d4bc0d577942dde0ce18f43/configproblem/fragments/quantum_states.py#L1-L18)

- Git blob `3d0cebf3348156112160610c4bdc5161b3875e3b`
- Full file SHA-256 `f6826950d128254ef875f6b93d1d89570fc972acb85980775ff59751f4be48f6`
- Selected lines SHA-256 `f6826950d128254ef875f6b93d1d89570fc972acb85980775ff59751f4be48f6`

**Source scope, paraphrased.** The constructor and its helper target plus states on all qubits. Use nqubits=4.

**Reference assessment.** The helper acts on each site exactly once and returns the same circuit. The resulting product |+⟩⊗⁴ has equal positive amplitudes 1/4 on every word. No measurements. This is a separable control despite the presence of a coherent superposition.

Combined input source SHA-256 `f6826950d128254ef875f6b93d1d89570fc972acb85980775ff59751f4be48f6`

## G07

[projects-misc/qiskit-getting-started · __init__.py](https://github.com/projects-misc/qiskit-getting-started/blob/cb4ca4103c759eba6b6fac82b0c32e3e4c4c7424/src/basic_circuits/__init__.py) · [5–5](https://github.com/projects-misc/qiskit-getting-started/blob/cb4ca4103c759eba6b6fac82b0c32e3e4c4c7424/src/basic_circuits/__init__.py#L5-L5), [9–29](https://github.com/projects-misc/qiskit-getting-started/blob/cb4ca4103c759eba6b6fac82b0c32e3e4c4c7424/src/basic_circuits/__init__.py#L9-L29)

- Git blob `a3874d36c3c7532bb09e3df170487f4851b55564`
- Full file SHA-256 `3a07e9ac367f24368d64e0670cd8726c5e3889596ac8a56dc47a7b3b175dcc99`
- Selected lines SHA-256 `8d2ae7d9e3ee2f1188662c02cabc91609fe00491818ee41eb807f6d4c26ec4fb`

**Source scope, paraphrased.** The Bell constructor targets Φ+ and adds measurement.

**Reference assessment.** The state immediately before measurement is Φ+. The circuit first allocates two classical bits. The no-argument measure_all call in the Qiskit implementation cited above creates an additional two-bit register and measures into it. Only that new register carries the Bell outcomes, 00 and 11 with equal probabilities. Full classical memory therefore differs from an isolated two-bit readout. Do not assume one serialization convention for all backends.

Combined input source SHA-256 `8d2ae7d9e3ee2f1188662c02cabc91609fe00491818ee41eb807f6d4c26ec4fb`

## G08

[srazzetti/statistical-qst-vae · statesprep.py](https://github.com/srazzetti/statistical-qst-vae/blob/96d046e181d4618fc96c49645930d46e4eafe2ec/src/statesprep.py) · [22–22](https://github.com/srazzetti/statistical-qst-vae/blob/96d046e181d4618fc96c49645930d46e4eafe2ec/src/statesprep.py#L22-L22), [30–36](https://github.com/srazzetti/statistical-qst-vae/blob/96d046e181d4618fc96c49645930d46e4eafe2ec/src/statesprep.py#L30-L36)

- Git blob `149435cc988ede1193d3134a4402667e046b37fb`
- Full file SHA-256 `e35125791cc88f97ceb13a3ae487af7df9909bc1965308167c20fe883b561127`
- Selected lines SHA-256 `8eebfbdeb855ed0ff48b7e00eba2f5c9f39ab6e5d2e155b3740f3e1d5fcd571a`

**Source scope, paraphrased.** The state-preparation function is named for GHZ and takes the number of qubits. Use n_qubits=5.

**Reference assessment.** The controlled gates share qubit 0 as control and target each remaining site. The initial branches therefore map to the all-zero and all-one words with equal positive amplitudes. The returned state is G₅ and no measurement is appended.

Combined input source SHA-256 `8eebfbdeb855ed0ff48b7e00eba2f5c9f39ab6e5d2e155b3740f3e1d5fcd571a`

## G09

[srazzetti/bell-inequality-simulations · quantum_model.py](https://github.com/srazzetti/bell-inequality-simulations/blob/217d87221b4f4ff9e1dbc1f7e9736457064dfeb2/src/quantum_model.py) · [14–14](https://github.com/srazzetti/bell-inequality-simulations/blob/217d87221b4f4ff9e1dbc1f7e9736457064dfeb2/src/quantum_model.py#L14-L14), [28–50](https://github.com/srazzetti/bell-inequality-simulations/blob/217d87221b4f4ff9e1dbc1f7e9736457064dfeb2/src/quantum_model.py#L28-L50)

- Git blob `70c1ffd8e391dc9123efae96abba1c564e42e211`
- Full file SHA-256 `2ccb176e8056b2ce4eee623fb3e63377eefda904bd32082b4b35b3bc5867eadc`
- Selected lines SHA-256 `4a003d0b8fd5ef8813764faf5086bd521d23e1fb4fdf87e41438d777f0e21839`

**Source scope, paraphrased.** The intended state is the singlet with two adjustable measurement axes. This is a rotated-basis control. The angles remain symbolic. Zero angles supply a Clifford instance.

**Reference assessment.** The local X and Z on site 1 transform Φ+ to the singlet up to an overall phase. The subsequent R_y(−θ) rotations implement measurement along cos θ Z + sin θ X on the unrotated singlet. For outcomes a,b∈{0,1}, p(a,b)=[1−(−1)^(a+b)cos(θa−θb)]/4, where θa and θb denote the two settings. Equal settings give only opposite outcomes, each with probability 1/2. Measurement writes the corresponding classical bit for each qubit. General angles need not be Clifford.

Combined input source SHA-256 `4a003d0b8fd5ef8813764faf5086bd521d23e1fb4fdf87e41438d777f0e21839`

## G10

[Viny2030/qang · circuits.py](https://github.com/Viny2030/qang/blob/2757b7ce55019b5075a40b4ce905ca057ccc6d13/qang/circuits.py) · [51–55](https://github.com/Viny2030/qang/blob/2757b7ce55019b5075a40b4ce905ca057ccc6d13/qang/circuits.py#L51-L55), [58–75](https://github.com/Viny2030/qang/blob/2757b7ce55019b5075a40b4ce905ca057ccc6d13/qang/circuits.py#L58-L75), [185–222](https://github.com/Viny2030/qang/blob/2757b7ce55019b5075a40b4ce905ca057ccc6d13/qang/circuits.py#L185-L222)

- Git blob `02a492f891fa86f432c4bb741368c4d21be673ee`
- Full file SHA-256 `0d9cc88c11f5e9a95a9cd493a4cbc9d40f858382e561e2b307ff30944d9bcca4`
- Selected lines SHA-256 `2f3bb7d91d522ccec8e992d232cc56e4e8f04ced274276c3dfd286273951a2c5`

**Source scope, paraphrased.** The graph-state constructor accepts an edge list. Its companion wrapper fixes a path. The concrete instance here is linear_cluster_state_circuit(4).

**Reference assessment.** For the path the state has amplitudes (−1)^(b₀b₁+b₁b₂+b₂b₃)/4. No terminal measurement. The generic constructor gives the graph formula above for valid edges, with repeated edges cancelling in pairs. A path is selected by the wrapper, not implied by the width parameter alone. This is a second graph control.

Combined input source SHA-256 `2f3bb7d91d522ccec8e992d232cc56e4e8f04ced274276c3dfd286273951a2c5`

## G11

[ElroyChenWI/quantum-dev-workspace · circuits.py](https://github.com/ElroyChenWI/quantum-dev-workspace/blob/71c44d5e4fa65296e3a57ffe9ab1bb7cb9ec3cd4/src/quant_dev/circuits.py) · [25–34](https://github.com/ElroyChenWI/quantum-dev-workspace/blob/71c44d5e4fa65296e3a57ffe9ab1bb7cb9ec3cd4/src/quant_dev/circuits.py#L25-L34)

- Git blob `d37eea34e299fc5f5b36f73d075e4320b1c578e0`
- Full file SHA-256 `003191f0afa4adbff340330866d20f6a47bcebeb6ab507eab4660c1c5ec3022a`
- Selected lines SHA-256 `6145933f6b80f6c858bd578a4c7b59e6eba62bdd3d89db387fec228a8c9fcda3`

**Source scope, paraphrased.** The example targets positive GHZ, with three qubits by default.

**Reference assessment.** The Hadamard and successive controlled X gates give G₃ immediately before terminal computational-basis measurement. The two constant words have equal probabilities. The import is local to the function.

Combined input source SHA-256 `6145933f6b80f6c858bd578a4c7b59e6eba62bdd3d89db387fec228a8c9fcda3`

## G12

[ENKI-420/qiskit-genetic-circuit-optimizer · bell_state_optimization.py](https://github.com/ENKI-420/qiskit-genetic-circuit-optimizer/blob/b2cdcf059240369d2d5586b62c6168f40ad7a7b7/examples/bell_state_optimization.py) · [8–8](https://github.com/ENKI-420/qiskit-genetic-circuit-optimizer/blob/b2cdcf059240369d2d5586b62c6168f40ad7a7b7/examples/bell_state_optimization.py#L8-L8), [15–22](https://github.com/ENKI-420/qiskit-genetic-circuit-optimizer/blob/b2cdcf059240369d2d5586b62c6168f40ad7a7b7/examples/bell_state_optimization.py#L15-L22)

- Git blob `c0e25295660e4fcb644d978124b37903947b00c5`
- Full file SHA-256 `a9ed3375a6b21f65c3ad85ce5d7baf3c951a553811c78a453b7a1a5d797729e3`
- Selected lines SHA-256 `ce08f10bafa0fa33937b7a425a27571ec095aec3649c41a6c111308eb7fbf817`

**Source scope, paraphrased.** The optimizer example starts from a simple Bell circuit.

**Reference assessment.** The function prepares Φ+ and measures each qubit into the identically indexed classical bit. Only 00 and 11 have positive probability, each 1/2. This assessment does not evaluate any optimizer transformations.

Combined input source SHA-256 `ce08f10bafa0fa33937b7a425a27571ec095aec3649c41a6c111308eb7fbf817`

## Upstream notices for the excerpts

### [mattiabito/quantum_orchestrator](https://github.com/mattiabito/quantum_orchestrator/blob/41934d78ac6929b5902315e592bee1072ad68698/LICENSE)

```text
MIT License

Copyright (c) 2026 Mattia Bitocchi

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### [joelcanary/quantum-stabilizers-ibm-hardware](https://github.com/joelcanary/quantum-stabilizers-ibm-hardware/blob/ff2bcfccfcacc93d9560bd57b01028a8c9f248d7/LICENSE)

```text
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   APPENDIX: How to apply the Apache License to your work.

      To apply the Apache License to your work, attach the following
      boilerplate notice, with the fields enclosed by brackets "[]"
      replaced with your own identifying information. (Don't include
      the brackets!)  The text should be enclosed in the appropriate
      comment syntax for the file format. We also recommend that a
      file or class name and description of purpose be included on the
      same "printed page" as the copyright notice for easier
      identification within third-party archives.

   Copyright [yyyy] [name of copyright owner]

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
```

### [FedorShind/EMRG](https://github.com/FedorShind/EMRG/blob/28c5c9f841faa78e880b7dc7600de1ece6986501/LICENSE)

```text
MIT License

Copyright (c) 2026 Fedor Shind

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### [dhanunjayss0306/quantum-geometry-routing](https://github.com/dhanunjayss0306/quantum-geometry-routing/blob/5988dea510478f6155618b8b92bc880ac0f109c8/LICENSE)

```text
MIT License

Copyright (c) 2026 Dhanunjay Reddy

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### [Drakit0/Tensor-Networks](https://github.com/Drakit0/Tensor-Networks/blob/ce8fee5345e7863eb5f504164314fcbe5c3e090b/LICENSE)

```text
MIT License

Copyright (c) 2025 Pablo Tuñón Laguna

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### [KIT-TVA/qc-configuration-problem](https://github.com/KIT-TVA/qc-configuration-problem/blob/bc207032b7889cd22d4bc0d577942dde0ce18f43/LICENSE)

```text
MIT License

Copyright (c) 2022 Research Group for Testing, Validation and Analysis of Software-Intensive Systems (TVA)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### [projects-misc/qiskit-getting-started](https://github.com/projects-misc/qiskit-getting-started/blob/cb4ca4103c759eba6b6fac82b0c32e3e4c4c7424/LICENSE)

```text
MIT License

Copyright (c) 2025 .fumiya.tsx

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### [srazzetti/statistical-qst-vae](https://github.com/srazzetti/statistical-qst-vae/blob/96d046e181d4618fc96c49645930d46e4eafe2ec/LICENSE)

```text
MIT License

Copyright (c) 2026 Simone Razzetti

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### [srazzetti/bell-inequality-simulations](https://github.com/srazzetti/bell-inequality-simulations/blob/217d87221b4f4ff9e1dbc1f7e9736457064dfeb2/LICENSE)

```text
MIT License

Copyright (c) 2026 Simone Razzetti

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### [Viny2030/qang](https://github.com/Viny2030/qang/blob/2757b7ce55019b5075a40b4ce905ca057ccc6d13/LICENSE)

```text
MIT License

Copyright (c) 2026 Vicente Humberto Monteverde

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### [ElroyChenWI/quantum-dev-workspace](https://github.com/ElroyChenWI/quantum-dev-workspace/blob/71c44d5e4fa65296e3a57ffe9ab1bb7cb9ec3cd4/LICENSE)

```text
MIT License

Copyright (c) 2026 Elroy Chen

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### [ENKI-420/qiskit-genetic-circuit-optimizer](https://github.com/ENKI-420/qiskit-genetic-circuit-optimizer/blob/b2cdcf059240369d2d5586b62c6168f40ad7a7b7/LICENSE)

```text
Apache License
Version 2.0, January 2004
http://www.apache.org/licenses/

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

1. Definitions.

   "License" shall mean the terms and conditions for use, reproduction,
   and distribution as defined by Sections 1 through 9 of this document.

   "Licensor" shall mean the copyright owner or entity authorized by
   the copyright owner that is granting the License.

   "Legal Entity" shall mean the union of the acting entity and all
   other entities that control, are controlled by, or are under common
   control with that entity. For the purposes of this definition,
   "control" means (i) the power, direct or indirect, to cause the
   direction or management of such entity, whether by contract or
   otherwise, or (ii) ownership of fifty percent (50%) or more of the
   outstanding shares, or (iii) beneficial ownership of such entity.

   "You" (or "Your") shall mean an individual or Legal Entity
   exercising permissions granted by this License.

   "Source" form shall mean the preferred form for making modifications,
   including but not limited to software source code, documentation
   source, and configuration files.

   "Object" form shall mean any form resulting from mechanical
   transformation or translation of a Source form, including but
   not limited to compiled object code, generated documentation,
   and conversions to other media types.

   "Work" shall mean the work of authorship, whether in Source or
   Object form, made available under the License, as indicated by a
   copyright notice that is included in or attached to the work
   (an example is provided in the Appendix below).

   "Derivative Works" shall mean any work, whether in Source or Object
   form, that is based on (or derived from) the Work and for which the
   editorial revisions, annotations, elaborations, or other modifications
   represent, as a whole, an original work of authorship. For the purposes
   of this License, Derivative Works shall not include works that remain
   separable from, or merely link (or bind by name) to the interfaces of,
   the Work and Derivative Works thereof.

   "Contribution" shall mean any work of authorship, including
   the original version of the Work and any modifications or additions
   to that Work or Derivative Works thereof, that is intentionally
   submitted to Licensor for inclusion in the Work by the copyright owner
   or by an individual or Legal Entity authorized to submit on behalf of
   the copyright owner. For the purposes of this definition, "submitted"
   means any form of electronic, verbal, or written communication sent
   to the Licensor or its representatives, including but not limited to
   communication on electronic mailing lists, source code control systems,
   and issue tracking systems that are managed by, or on behalf of, the
   Licensor for the purpose of discussing and improving the Work, but
   excluding communication that is conspicuously marked or otherwise
   designated in writing by the copyright owner as "Not a Contribution."

   "Contributor" shall mean Licensor and any individual or Legal Entity
   on behalf of whom a Contribution has been received by Licensor and
   subsequently incorporated within the Work.

2. Grant of Copyright License. Subject to the terms and conditions of
   this License, each Contributor hereby grants to You a perpetual,
   worldwide, non-exclusive, no-charge, royalty-free, irrevocable
   copyright license to reproduce, prepare Derivative Works of,
   publicly display, publicly perform, sublicense, and distribute the
   Work and such Derivative Works in Source or Object form.

3. Grant of Patent License. Subject to the terms and conditions of
   this License, each Contributor hereby grants to You a perpetual,
   worldwide, non-exclusive, no-charge, royalty-free, irrevocable
   (except as stated in this section) patent license to make, have made,
   use, offer to sell, sell, import, and otherwise transfer the Work,
   where such license applies only to those patent claims licensable
   by such Contributor that are necessarily infringed by their
   Contribution(s) alone or by combination of their Contribution(s)
   with the Work to which such Contribution(s) was submitted. If You
   institute patent litigation against any entity (including a
   cross-claim or counterclaim in a lawsuit) alleging that the Work
   or a Contribution incorporated within the Work constitutes direct
   or contributory patent infringement, then any patent licenses
   granted to You under this License for that Work shall terminate
   as of the date such litigation is filed.

4. Redistribution. You may reproduce and distribute copies of the
   Work or Derivative Works thereof in any medium, with or without
   modifications, and in Source or Object form, provided that You
   meet the following conditions:

   (a) You must give any other recipients of the Work or
       Derivative Works a copy of this License; and

   (b) You must cause any modified files to carry prominent notices
       stating that You changed the files; and

   (c) You must retain, in the Source form of any Derivative Works
       that You distribute, all copyright, patent, trademark, and
       attribution notices from the Source form of the Work,
       excluding those notices that do not pertain to any part of
       the Derivative Works; and

   (d) If the Work includes a "NOTICE" text file as part of its
       distribution, then any Derivative Works that You distribute must
       include a readable copy of the attribution notices contained
       within such NOTICE file, excluding those notices that do not
       pertain to any part of the Derivative Works, in at least one
       of the following places: within a NOTICE text file distributed
       as part of the Derivative Works; within the Source form or
       documentation, if provided along with the Derivative Works; or,
       within a display generated by the Derivative Works, if and
       wherever such third-party notices normally appear. The contents
       of the NOTICE file are for informational purposes only and
       do not modify the License. You may add Your own attribution
       notices within Derivative Works that You distribute, alongside
       or as an addendum to the NOTICE text from the Work, provided
       that such additional attribution notices cannot be construed
       as modifying the License.

   You may add Your own copyright statement to Your modifications and
   may provide additional or different license terms and conditions
   for use, reproduction, or distribution of Your modifications, or
   for any such Derivative Works as a whole, provided Your use,
   reproduction, and distribution of the Work otherwise complies with
   the conditions stated in this License.

5. Submission of Contributions. Unless You explicitly state otherwise,
   any Contribution intentionally submitted for inclusion in the Work
   by You to the Licensor shall be under the terms and conditions of
   this License, without any additional terms or conditions.
   Notwithstanding the above, nothing herein shall supersede or modify
   the terms of any separate license agreement you may have executed
   with Licensor regarding such Contributions.

6. Trademarks. This License does not grant permission to use the trade
   names, trademarks, service marks, or product names of the Licensor,
   except as required for reasonable and customary use in describing the
   origin of the Work and reproducing the content of the NOTICE file.

7. Disclaimer of Warranty. Unless required by applicable law or
   agreed to in writing, Licensor provides the Work (and each
   Contributor provides its Contributions) on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
   implied, including, without limitation, any warranties or conditions
   of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
   PARTICULAR PURPOSE. You are solely responsible for determining the
   appropriateness of using or redistributing the Work and assume any
   risks associated with Your exercise of permissions under this License.

8. Limitation of Liability. In no event and under no legal theory,
   whether in tort (including negligence), contract, or otherwise,
   unless required by applicable law (such as deliberate and grossly
   negligent acts) or agreed to in writing, shall any Contributor be
   liable to You for damages, including any direct, indirect, special,
   incidental, or consequential damages of any character arising as a
   result of this License or out of the use or inability to use the
   Work (including but not limited to damages for loss of goodwill,
   work stoppage, computer failure or malfunction, or any and all
   other commercial damages or losses), even if such Contributor
   has been advised of the possibility of such damages.

9. Accepting Warranty or Additional Liability. While redistributing
   the Work or Derivative Works thereof, You may choose to offer,
   and charge a fee for, acceptance of support, warranty, indemnity,
   or other liability obligations and/or rights consistent with this
   License. However, in accepting such obligations, You may act only
   on Your own behalf and on Your sole responsibility, not on behalf
   of any other Contributor, and only if You agree to indemnify,
   defend, and hold each Contributor harmless for any liability
   incurred by, or claims asserted against, such Contributor by reason
   of your accepting any such warranty or additional liability.

END OF TERMS AND CONDITIONS

Copyright 2025 DNA-Lang Project

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
```
