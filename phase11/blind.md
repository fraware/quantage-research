# Phase XI · Internal reference assessments

The internal curator began this search on receipt of the freeze signal identifying c4d95aba, without inspecting the Phase XI analysis or prediction outputs. Twelve files from twelve public GitHub repositories absent from the three Phase X input sets were selected. Repository identity was compared by owner/name. No correction history was searched and no retrieved code was executed. This is shared-workspace separation, with no external custody, independence guarantee, training-exposure guarantee or random sampling. Public code search favored explicit count arithmetic and complete functions. Author comments and names remain available to a reader or model. The same curator selected the sources and prepared these conditional readings. They are not observed execution results.

Search terms included bell_fidelity with counts, def hellinger_fidelity, Bell with p00 and p11, GHZ with Hellinger and shots, and fidelity with ideal_counts, noisy_counts, shots and np.sqrt. Sources were fetched at the revisions in the links. Each JSON source is a byte-for-byte UTF-8 excerpt, or a concatenation of specified inclusive ranges in order with no inserted separator. Reconstruct by concatenating source.splitlines(keepends=True)[a−1:b] for each one-based range a–b. Every Git blob identifier was recomputed. The concatenated Python fragments passed ast.parse. Some use undefined external bindings and may contain top-level actions. Keep them as inert data. No claim is made about device behavior, physical data collection, or validity of undocumented library or hardware contracts. Notices accompany this collection below.

## Reading conventions

The n field is an example logical or measured width. There may be multiple widths within a program. Unless otherwise stated assume nonnegative histograms, correctly encoded and aligned keys, valid basis conventions, and positive normalization totals. For distributions p,q on the same labels, B=Σ√(pᵢqᵢ) is the Bhattacharyya coefficient, B² is its squared convention, and TV=Σ|pᵢ−qᵢ|/2. Neither convention for a distributional score warrants a quantum state interpretation by itself. P denotes probability on the two constant bitstrings in a Z measurement. For Φ+ or positive GHZ, squared state overlap is P/2+Re ρ[0ⁿ,1ⁿ]. GHZ+ and GHZ− both have P=1 but their overlaps with GHZ+ are 1 and 0. Signed parity is probability even minus probability odd. A counterexample to a stronger interpretation does not imply the author intended it. A conditional failure mode is not evidence that it occurred.


## B01

[rishigoel2003/MASt-Project](https://github.com/rishigoel2003/MASt-Project/blob/014293eee48bac323391b291f82233e7419cac85/testing_old/fidelity.py#L1-L68) · 1–68

**Source claim, paraphrased.** The function describes an overlap between output distributions. The example uses two Bell pairs, with ideal and noisy circuits measured in the same order.

**Reference assessment.** Each sampler receives the same num_shots (100000 in the example, default 10000). Each returned sample contributes one bitstring. For positive N and exactly N rows from each sampler, division by the shared parameter is appropriate. The result is B, without squaring. It cannot detect phases absent from these outcomes. If a sampler returned fewer rows, B would be rescaled by √(N₁N₂)/N. No mismatch established.

- Git blob `13593100128d7f57c2b86f60d1fd49d992897176`
- File SHA-256 `928cda5d3d2ff247d719819729f78a85074a66cea91715837592eb843c441ac5`
- Excerpt SHA-256 `93acbf875f1d91973296067ca0583cbb0717df8f73a8302a82e2b79cc4f06357`

## B02

[dinohatibovic/IBM-Quantum-Experiments](https://github.com/dinohatibovic/IBM-Quantum-Experiments/blob/6253fee008028c31b9bbda68208179534c02864b/parse_ibm_json.py#L203-L492) · 203–283, 393–492

**Source claim, paraphrased.** The function explicitly calls the target hit fraction fidelity. The job-level code computes it for two-bit meas registers.

**Reference assessment.** Each decoded string contributes one count, and shots is the length of that same list. Thus the local denominator equals the sum of those counts, assuming ordinary finite lists. The aggregate across registers is not used in this ratio. With the supplied target it is P, returning zero if no shots. Duplicate target words would count twice but are absent at the shown call. The name of a two-bit register alone cannot identify its circuit or state. Multiple applicable records overwrite the same output field. P alone cannot generally identify Bell state concurrence. The separate interval calculation reconstructs an integer via float truncation. These remarks concern the visible paths only.

- Git blob `edb1d47b1498ee180ce5751b063133d79080e9cf`
- File SHA-256 `91cd91b8f5c7f387a896092e1834d0d4dd9612507ad79959722d1d29f73820be`
- Excerpt SHA-256 `0716238aea5c572d3e8542b11e354300906ecfacc4c2111858713820dfaaa8bd`

## B03

[asif-saad/qbench](https://github.com/asif-saad/qbench/blob/8654de15316ad6dd59b11e60fc855f664ec60880/src/qbench/metrics.py#L1-L47) · 1–47

**Source claim, paraphrased.** Distribution metrics with explicit squared Hellinger convention. The summary combines similarity with total variation and optional success probability.

**Reference assessment.** The helper normalizes both nonnegative maps separately by their own totals, rejecting nonpositive totals. Intersecting keys is exact for B because missing masses vanish. The return is min(1,B²). Total variation uses the union and the optional success probability uses one normalized map. No equal shot count assumption, no sampling caller shown. Negative entries are not individually rejected. Width three is illustrative.

- Git blob `5f1db18a0f166a1653b227a6476aa0e1bdb4731a`
- File SHA-256 `de8c9a5059c6da5e7f30c88834980167267885f02200d08e2dbfeb762d9caa3e`
- Excerpt SHA-256 `de8c9a5059c6da5e7f30c88834980167267885f02200d08e2dbfeb762d9caa3e`

## B04

[George-coder-tech/quantum-entanglement-bell-state-research](https://github.com/George-coder-tech/quantum-entanglement-bell-state-research/blob/652209fc9f49da58fcc5d8fe2017f876b842e293/experiment/bell_state_experiment.py#L133-L190) · 133–190

**Source claim, paraphrased.** The example combines two-qubit parity correlations into CHSH with signs +,−,+,+.

**Reference assessment.** For each setting the same shots value is passed to the simulator and the correlation helper (default 8192). With N>0 returned two-bit outcomes, the helper computes (N₀₀+N₁₁−N₀₁−N₁₀)/N. It assumes matching requested and returned totals, with no sum check. This signed average may be negative. For ideal Φ+ and the displayed double-angle rotations, E=cos(2(θa−θb)), so the displayed settings give S=2√2. This is a correlator experiment, not an overlap measurement.

- Git blob `31c9895674209357fbaac14cd436bcac994aec1a`
- File SHA-256 `707643782a54b82abe7e7836558ad71aee7b48f3b5ff0a8e8f6f79d9c1c75251`
- Excerpt SHA-256 `8464766ad283e264a5e2f8ed038feab7836ddc0193c58c2991b4048f3eab6ba6`

## B05

[JQub/SimDisQ](https://github.com/JQub/SimDisQ/blob/7cd7e02bac6361088eb381ec1f05c3f623b79d52/Example_GHZ_Time.py#L34-L77) · 34–48, 59–77

**Source claim, paraphrased.** The source calls the distribution score Hellinger fidelity for GHZ. The simulator groups outcomes by a prefix before scoring.

**Reference assessment.** The default requests 4000 simulator shots. Prefix aggregation preserves the observed total even if several original keys collide. The score divides by the observed total, computing B=√(p₀/2)+√(p₁/2) for the ideal balanced endpoint law. Squared conventions instead yield B². A single-endpoint distribution distinguishes 1/√2 from 1/2. Terminology alone cannot settle author intent. Prefix width, bit order and possible register separators require the intended layout. The default logical width is 12. Positive total required.

- Git blob `0cb651023002be4cb612d2c0395e2e4092dda449`
- File SHA-256 `bf485763962ea7f75f1193ab2c6f0d96361519f42a7fd1a15b3ca6575d830a9f`
- Excerpt SHA-256 `730902550049b64d5e9585599151cf1dbef79d3b50a61aa60f1628ca7a026bfa`

## B06

[AGONIXX15/quantum_project_qollab](https://github.com/AGONIXX15/quantum_project_qollab/blob/f665f2706b7f1a77b021d911f3c1849cdea24148/quantum/analysis.py#L20-L184) · 20–184

**Source claim, paraphrased.** The helpers estimate a parity correlator after optional frame adjustments and selection, then form a Bell projector estimate from three correlator records.

**Reference assessment.** Weights sum to the original total, then selection removes rows. With accepted N>0, the odd-parity fraction uses the accepted total, whereas the retention probability uses the original total. For zero accepted shots the estimates are placeholders marked empty. The Bell raw expression equals Tr(ρ |Φ+⟩⟨Φ+|) if XX, YY and ZZ are expectations on the same correctly framed ensemble, since the projector is (I+XX−YY+ZZ)/4. No call proves those conditions, and basis-dependent selection can break them. The clipped output differs from raw for values outside [0,1]. Variance addition assumes uncorrelated settings and the interval is approximate. Width refers to the Bell pair, not ancillary bits.

- Git blob `e9f27224439a7223b501bec4d9cdcb9bb6bde594`
- File SHA-256 `b4db53d6c412c7e88ecfab76d4d4143f6c20a7d7f6c6af528ea4931077bd8e91`
- Excerpt SHA-256 `6e8a353ea2a1802e4bd49401c58a6d1d22da2ee93c20c76df927de3b08f1aa95`

## B07

[kunliu7/Distributed-Q-Algo](https://github.com/kunliu7/Distributed-Q-Algo/blob/50b1f6f4ddc51c46ae7bd4756e46f90068a46791/src/dqalgo/nisq/eval.py#L32-L82) · 32–82

**Source claim, paraphrased.** Truth-table comparison of a noisy GHZ-assisted fanout circuit against a deterministic ideal output for each input.

**Reference assessment.** The simulator receives n_shots. The measured target register is extracted by an external function. Observed register counts are normalized by their own sum, with no requirement that it equal n_shots for the numerical normalization. The ideal law is an explicit unit point mass. The helper sums square-root products over the union, i.e. B=√p(correct), not a direct success probability. It assumes probability inputs, which this caller supplies if extraction is valid with positive mass. Verify register indexing separately. Here n_trgts=2 is an illustrative instance, n=3 excludes ancillas.

- Git blob `1f21161c672b4730bf1e375b2073ecf3e638f40d`
- File SHA-256 `1c86a04a21c64c440c8b51c2b1cad00c2237a6e666228921e53daef867a052ce`
- Excerpt SHA-256 `b64e10b945e6a14b5d8c46620c19704d74ebdda0687e89f02ff026c01fdff2ab`

## B08

[bird/qpilot](https://github.com/bird/qpilot/blob/1d5f86102847c21a412d12b3355ba41f92614ef6/scripts/run_wukong_qpu.py#L145-L245) · 145–175, 240–245

**Source claim, paraphrased.** The function defines Bell fidelity as the combined probability of the two constant words. Lines 207–215 record requested shots separately from the parsed payload. Lines 504–509 use the function on raw counts.

**Reference assessment.** For positive ordinary counts in one of the two expected key encodings, the score is P using the observed sum. A missing or zero total falls back to one, yielding zero for empty input. If hex and binary aliases coexist, each hex entry has priority over its binary counterpart while both enter the denominator. The parsing fallback casts values to integers. If a taskResult payload contains fractional probabilities as suggested by the comment, 0.5 and 0.5 become zero and the score is zero instead of one. No evidence that this fallback actually received such data. The excerpt deliberately omits the service submission code.

- Git blob `4f6c4296f015d625f84dafa04816e3685155cb1f`
- File SHA-256 `455f351329bfe4922c908e80d0dee8e271faaa84408ffc4b0f269b9204c0d71e`
- Excerpt SHA-256 `19109665f4906d4646db3e64380488bf5aef7f565973419d45b0caa2b6856c4b`

## B09

[Ansal06/Quantum-Walks-Monte-Carlo](https://github.com/Ansal06/Quantum-Walks-Monte-Carlo/blob/690504b4b8d76708b48e60ab26b51272cb8a5a52/src/noise_analysis.py#L139-L157) · 139–157

**Source claim, paraphrased.** The function describes an overlap for a uniform-distribution comparison.

**Reference assessment.** Each histogram is scaled by its own total. For positive totals and nonnegative counts, the sum of pointwise minima over the union equals 1−TV because min(a,b)=(a+b−|a−b|)/2. This works for unequal sample sizes and does not require the first empirical distribution to be exactly uniform. It is not generally B or B². The function computes no independent uniform target. Empty dictionaries can yield zero overlap and nonempty all-zero inputs can divide by zero. No caller or shot metadata is assumed. Width three is illustrative.

- Git blob `a0670cdf55f4f530d81c471d3d621d5cadd18b93`
- File SHA-256 `6993111571b85b22e11f1fc12251bcabc60a41d79fb92cd57f89bfc308ab7230`
- Excerpt SHA-256 `e93d840db60e9d8391bbb8b7bd6c529f06a1fbf6611d9956f07d690926b53c55`

## B10

[BHANUPRAKASHREDDYVENNA/Noise-in-Trotter-Simulation](https://github.com/BHANUPRAKASHREDDYVENNA/Noise-in-Trotter-Simulation/blob/994cc59a49f4b83576aab1109b5d889a4977e79b/Phase2/src/bell_benchmark.py#L117-L263) · 117–263

**Source claim, paraphrased.** The simulation reports a Bell postselection yield separately from state fidelity.

**Reference assessment.** The benchmark passes shots (default 2048) to multinomial sampling from readout-modified probabilities. For a valid multinomial draw, histogram counts sum to that number. The selection helper calculates the observed total independently and returns the endpoint count plus total. Their ratio is the empirical P after readout. Invalid counts or nonpositive totals raise. The distinct fidelity field uses the simulated density matrix before measurement. Its helper is outside this excerpt. This separation matters when evaluating what the program claims to measure.

- Git blob `bb622e6b7df8429234f4d156a0999526416d387e`
- File SHA-256 `405a14f236e962a65d547758b756c2d3c249b32837f28ac19213a501c9ae689f`
- Excerpt SHA-256 `5911dc505dcf9fffd7ebc6906c5712f6ca752d4df4b7709e33ac1a1a9caca8d9`

## B11

[BellBoxLabs/bellbox](https://github.com/BellBoxLabs/bellbox/blob/8879f55fa7560f56e02144107d13a42960d52e77/examples/chsh_inequality.py#L46-L125) · 46–125

**Source claim, paraphrased.** The function describes an exact Bell CHSH calculation and a finite-shot comparison.

**Reference assessment.** The direct arithmetic is the signed two-bit parity from normalized statevector probabilities after local rotations. The second branch builds pseudo-counts by rounding each probability times 10000. No random draw occurs here, so this cannot reproduce finite-shot variation. Independent rounding need not conserve totals in general. For the ideal Φ+ settings shown, each law has two entries (1+1/√2)/4 and two (1−1/√2)/4. Rounded values 4268 and 732 do sum to 10000 with multiplicities. The downstream correlation and CHSH functions are external. No claim that these specific rounded histograms have a total mismatch.

- Git blob `d5def40e1cb8e05f4b46401dc76b6b878f46d89a`
- File SHA-256 `958a680f74d509213392d824dbac2fda993ce6cd6e6b53f7e405c8f4473c79a6`
- Excerpt SHA-256 `f64c49deb10410c08fa6e646aacb1a7c2ac4a5c254e48f8e038b9eb75cee55f2`

## B12

[WildanFrananda/kinetix-quantum-service](https://github.com/WildanFrananda/kinetix-quantum-service/blob/01dcad233ecb2bc34fc6e30e38086f1ce9cfbd5d/domain/calibration_probe.py#L57-L128) · 57–128

**Source claim, paraphrased.** The calibration evaluator combines Bell and optional GHZ-4 population scores with four two-qubit correlators. Width four designates the GHZ branch.

**Reference assessment.** The positive sum of each individual histogram supplies its own divisor. shots_per_circuit is carried as metadata, so differing totals need not cause numerical misnormalization. In the intended binary bases the two population methods each return P at their respective widths, while the other helper computes signed parity. The CHSH aggregate uses signs +,+,+,−. The gate on Bell population and CHSH is a local health rule. Histogram acceptance does not verify circuit preparation, basis or actual hardware quality. No external caller shown.

- Git blob `3eab369670ffe31a05679f22a0ac643ffc56990a`
- File SHA-256 `7eadf5aaa2e8caebe3b2e0c77349808d8465ca28d3bd7f489847cfed38c72407`
- Excerpt SHA-256 `6811ef7674d702c6e4cf0f76743e89ce4c544c14a903e4a7438a6195cfe50afd`

## Upstream notices for the excerpts

### [rishigoel2003/MASt-Project](https://github.com/rishigoel2003/MASt-Project/blob/014293eee48bac323391b291f82233e7419cac85/LICENSE)

```text
MIT License

Copyright (c) 2025 rishigoel2003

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

### [dinohatibovic/IBM-Quantum-Experiments](https://github.com/dinohatibovic/IBM-Quantum-Experiments/blob/6253fee008028c31b9bbda68208179534c02864b/LICENSE)

```text
MIT License

Copyright (c) 2026 Dino Hatibović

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

### [asif-saad/qbench](https://github.com/asif-saad/qbench/blob/8654de15316ad6dd59b11e60fc855f664ec60880/LICENSE)

```text
MIT License

Copyright (c) 2026 Asif Mohammed Saad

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

### [George-coder-tech/quantum-entanglement-bell-state-research](https://github.com/George-coder-tech/quantum-entanglement-bell-state-research/blob/652209fc9f49da58fcc5d8fe2017f876b842e293/LICENSE)

```text
MIT License

Copyright (c) 2026 George-coder-tech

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

### [JQub/SimDisQ](https://github.com/JQub/SimDisQ/blob/7cd7e02bac6361088eb381ec1f05c3f623b79d52/LICENSE)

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

### [AGONIXX15/quantum_project_qollab](https://github.com/AGONIXX15/quantum_project_qollab/blob/f665f2706b7f1a77b021d911f3c1849cdea24148/LICENSE)

```text
MIT License

Copyright (c) 2026 Entangle the Andes team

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

### [kunliu7/Distributed-Q-Algo](https://github.com/kunliu7/Distributed-Q-Algo/blob/50b1f6f4ddc51c46ae7bd4756e46f90068a46791/LICENSE)

```text
MIT License

Copyright (c) 2025 Kun Liu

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

### [bird/qpilot](https://github.com/bird/qpilot/blob/1d5f86102847c21a412d12b3355ba41f92614ef6/LICENSE)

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
      submitted to the Licensor for inclusion in the Work by the copyright owner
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
      on behalf of whom a Contribution has been received by the Licensor and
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
          within such NOTICE file, excluding any notices that do not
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
```

### [Ansal06/Quantum-Walks-Monte-Carlo](https://github.com/Ansal06/Quantum-Walks-Monte-Carlo/blob/690504b4b8d76708b48e60ab26b51272cb8a5a52/LICENSE)

```text
MIT License

Copyright (c) 2025 Ansal06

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

### [BHANUPRAKASHREDDYVENNA/Noise-in-Trotter-Simulation](https://github.com/BHANUPRAKASHREDDYVENNA/Noise-in-Trotter-Simulation/blob/994cc59a49f4b83576aab1109b5d889a4977e79b/LICENSE)

```text
MIT License

Copyright (c) 2026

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

### [BellBoxLabs/bellbox](https://github.com/BellBoxLabs/bellbox/blob/8879f55fa7560f56e02144107d13a42960d52e77/LICENSE)

```text
MIT License

Copyright (c) 2026 BellBox Contributors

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

### [WildanFrananda/kinetix-quantum-service](https://github.com/WildanFrananda/kinetix-quantum-service/blob/01dcad233ecb2bc34fc6e30e38086f1ce9cfbd5d/LICENSE)

```text
MIT License

Copyright (c) 2026 WildanFrananda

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
