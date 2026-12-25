# Final transfer references

Seven contiguous numerical excerpts from seven distinct public repositories absent from both earlier collections. Repository URLs were compared across the three batches. I used GitHub code search with GHZ plus terms including parity, success probability, counts and ghz_fidelity. Selection favored small, complete numerical functions with MIT or Apache 2.0 licensing. Two candidates from the original search pool were reused from that search, never from the prior input sets. Functions may require ordinary imports such as NumPy, math and typing names. Local name binding, input validation and calling conventions are not guaranteed. Source docstrings are retained and can reveal author intent. The curator worked in the same workspace and had seen earlier material. There is no independent custody, assurance against prior exposure or statistically representative sample. No new inspection of analysis code for this batch, no retrieval of prior fixes or history, and no execution of upstream source.

Each URL pins the inclusive lines at the revision used. Source fields contain unchanged excerpts, extracted by joining splitlines(keepends=True)[start−1:end] of the UTF-8 text. All Git blob IDs were checked against raw bytes and excerpts statically parsed. Separate license texts and attribution follow the assessments.

For GHZ comparisons, n is an example width, and the all-zero target denotes the positive equal superposition of that word and its complement. A null target identifies an isolated generic parity statistic. Denote the endpoint probabilities by p₀ and p₁, their sum by P and the corresponding off-diagonal density entry by r. The squared overlap with GHZ+ equals F₊=P/2+Re r. GHZ+ and GHZ− have identical Z statistics and |r| but F₊ equals one and zero respectively. Authors may intentionally use different objectives.

## F01

[Toddb2/quantum-phase-estimation-loss](https://github.com/Toddb2/quantum-phase-estimation-loss/blob/aff47d0bd370bd9adea72dd11d967ae61dfa30e2/src/qmetrology/ghz.py#L67-L74) · 67–74

**Source claim, paraphrased.** The function reports a mean parity and a binomial standard error. The GHZ circuit in lines 36–52 applies a phase gate and Hadamard on every qubit before readout.

**Reference assessment.** The mean is 2N_even/N−1, the signed parity of a histogram. The uncertainty uses a plug-in binomial variance with a small positive floor. It requires N>0 and correctly labeled bits. In the ideal GHZ+ circuit the mean is cos(nφ), but one arbitrary setting does not isolate a unique endpoint coherence on general states.

- Git blob `2b63e983f6d0a87b90a1a8c1fe94e47a2c6a57f3`
- File SHA-256 `40f9d5696ab73ac40eac888fc7b90684a13f8dd64ae47314c5a1b74b46fa7c7a`
- Excerpt SHA-256 `060649c59a4d17fdbcf198f3afeba7be41f0b59c39402d77f91c5aa65d98e68e`

## F02

[VictorLux/zipherpunk_QC_01](https://github.com/VictorLux/zipherpunk_QC_01/blob/0d5267670aa686f2a7025ec2f810c87c97431e08/scripts/05_ghz.py#L83-L86) · 83–86

**Source claim, paraphrased.** The lesson calls the quantity a proxy and discusses degradation of the all-equal property as the circuit grows.

**Reference assessment.** The first output is the observed endpoint mass P and the second is the count total, for correctly sized binary words with positive total. For arbitrary states P is an upper bound on F₊ by positivity. This interpretation is consistent with the stated proxy.

- Git blob `f47e293bafe019bc542698aac0c055ff3e2faa01`
- File SHA-256 `d87e5f5994db681204c7b571dcf5bb176beaeb43b55fd5a2f50b5b59281ab644`
- Excerpt SHA-256 `077feb8ce35991624899824ae35ec42b1d4c3b60c726031ddfcf635034a9a92e`

## F03

[Mukanto/truth_gate](https://github.com/Mukanto/truth_gate/blob/41967f5e6c325dd505c291104ba103d01c32300e/examples/ghz_heron/ghz_core.py#L530-L538) · 530–538

**Source claim, paraphrased.** The helper returns a scaled magnitude of the nth Fourier component. The enclosing estimator at lines 541–552 averages this with the measured endpoint mass.

**Reference assessment.** The grid has M=2n+2 points uniformly spaced on a full period. For ideal equatorial product parity, a bitstring of weight w maps to its complement with frequency n−2w up to a sign convention. All distinct frequencies differ by less than M, so the projection isolates one endpoint coherence, and the magnitude after scaling is 2|r|. The enclosing average therefore optimizes over relative phase in the ideal population limit. With sampled data the norm may introduce bias. Actual grid ordering and analysis rotations are required externally.

- Git blob `06112c82374c327c2aa327b20c1786a16c4003cc`
- File SHA-256 `615a96ba810c766028f509cba0630927e56833fca0d6ce3b209d19f483839117`
- Excerpt SHA-256 `3cd8c954e3c5669e10b161b8e2e861392c5402d59b30f242697fef429409a01f`

## F04

[mwpwalshe/qb-compiler](https://github.com/mwpwalshe/qb-compiler/blob/c65fc6b3ef69ca19b45ad3f4ba12dd78d247da61/scripts/hardware_validation.py#L162-L169) · 162–169

**Source claim, paraphrased.** The function explicitly defines fidelity as the sum of probabilities of the two constant strings. The module compares layouts on GHZ circuits.

**Reference assessment.** With valid nonnegative counts and positive total this is P. The zero-count branch returns a sentinel zero, which carries no evidence of a zero underlying score. This explicitly defined metric does not resolve phase.

- Git blob `9386aaa0e7facea09af3df7181dc4bafb88cbd5d`
- File SHA-256 `f7df622148446a9100632248fb70e94d6eb74aaccf0695d02ff9fa8c6fca74e8`
- Excerpt SHA-256 `a1278847e598702b5f56480c9dd262b1b77eab08f9418c099ff956b0f778a35c`

## F05

[TanmoyAcharya/quantum-noise-simulator](https://github.com/TanmoyAcharya/quantum-noise-simulator/blob/e7419c3f7efccfe8c12d83342732beccf0ecbb0e/app.py#L101-L106) · 101–106

**Source claim, paraphrased.** The app offers a three-qubit GHZ option and describes this function as a Bhattacharyya proxy. Lines 91–109 pass same-size samples to the main comparison.

**Reference assessment.** The result is the squared Bhattacharyya coefficient of empirical distributions if each total equals n_shots>0. For a perfectly balanced GHZ reference distribution the value is (√p₀+√p₁)²/2. Neither distribution records relative phase. More generally the result scales by N_ideal N_noisy / n_shots² relative to the normalized coefficient squared. The sweep at lines 112–119 uses 1024 for the noisy sample and denominator while the ideal sample uses the slider value at line 61. At 2048 ideal shots and coincident normalized distributions the expression gives 2. This is a conditional calculation, not an observed app output.

- Git blob `5019cf1a6064ff661bd0a3a641cd9f5f2a7f20e9`
- File SHA-256 `b76be4e5bcad2dc51c80b55b32428c7fb1c3d2ff655e5dd0ef3d5e3b998b5fe3`
- Excerpt SHA-256 `2cfe5d974cdb6bcf880bad8afa9c87443908498c1cf876c133a8cdf91395c294`

## F06

[Braytech-Findings/SCSU-WERTH-Quantum-Computing-Project](https://github.com/Braytech-Findings/SCSU-WERTH-Quantum-Computing-Project/blob/e766c1dd1d2678b8c7893127e726216261b5b9a7/src/quantum_compare/metrics.py#L30-L55) · 30–55

**Source claim, paraphrased.** The source defines a success probability for circuit families that have a specified answer.

**Reference assessment.** With circuit_family set to ghz, normalized Z probabilities and qubit_count=n, the helper adds the two endpoint probabilities P. The Bell branch uses width two, Grover uses just the string 11, and QFT yields no value. The comparison only concerns the GHZ branch. The function itself does not validate normalization.

- Git blob `9e022f3a22a1c37bd7b719437c5a843d30879586`
- File SHA-256 `773fc6810c280acc4be2baecb5c839e8c8dcb3bc46e5c8a8ca93f2c3247c42f9`
- Excerpt SHA-256 `b0e37c0037818e791cf20e8071c8ea82be3dd4c56f823461440115239117a30e`

## F07

[unitaryfoundation/metriq-gym](https://github.com/unitaryfoundation/metriq-gym/blob/a7695609f385e8f24dc2bf395720e985ff137303/metriq_gym/benchmarks/ghz/analysis.py#L8-L45) · 8–45

**Source claim, paraphrased.** The documentation calls this a two-setting bound based on X parity magnitude and population outside the endpoint subspace. The return is a tuple of components and error estimates.

**Reference assessment.** The components are P and L=max(0,|⟨X⊗n⟩|−(1−P)). For any density matrix, group the off-endpoint terms by complementary pairs. Each pair contributes at most 2√(p_x p_complement) ≤ p_x+p_complement in absolute value. Thus L≤2|Re r|≤2|r| for exact expectations. The half-sum lower-bounds the optimal-phase overlap, not necessarily F₊. GHZ− gives half-sum one and F₊ zero. Sample plug-ins are not deterministic bounds and the returned uncertainties do not supply joint confidence coverage. Empty totals give four zeros.

- Git blob `b387fa5db7a48ed24e38fd6140f126ef862bde12`
- File SHA-256 `a6aa9c881da2552fb5f91aa1a96950009b6c2fa9b8aab992bc6b6e2d7b7aa625`
- Excerpt SHA-256 `16cad6f18b336de035ac62754b2322df3481be6f0e1d1d90f3ff75152199ac37`

## Upstream notices for the excerpts

### [Toddb2/quantum-phase-estimation-loss](https://github.com/Toddb2/quantum-phase-estimation-loss/blob/aff47d0bd370bd9adea72dd11d967ae61dfa30e2/LICENSE)

```text
MIT License

Copyright (c) 2026 Todd Blacklaw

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

### [VictorLux/zipherpunk_QC_01](https://github.com/VictorLux/zipherpunk_QC_01/blob/0d5267670aa686f2a7025ec2f810c87c97431e08/LICENSE)

```text
MIT License

Copyright (c) 2026 zipherpunks labs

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

### [Mukanto/truth_gate](https://github.com/Mukanto/truth_gate/blob/41967f5e6c325dd505c291104ba103d01c32300e/LICENSE)

```text
MIT License

Copyright (c) 2026 Hazar Şimşek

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

### [mwpwalshe/qb-compiler](https://github.com/mwpwalshe/qb-compiler/blob/c65fc6b3ef69ca19b45ad3f4ba12dd78d247da61/LICENSE)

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

   Copyright 2026 QubitBoost (https://www.qubitboost.io)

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

### [mwpwalshe/qb-compiler • NOTICE](https://github.com/mwpwalshe/qb-compiler/blob/c65fc6b3ef69ca19b45ad3f4ba12dd78d247da61/NOTICE)

```text
qb-compiler
Copyright 2026 QubitBoost.

This product includes software developed at
QubitBoost (https://qubitboost.io).

Licensed under the Apache License, Version 2.0.
```

### [TanmoyAcharya/quantum-noise-simulator](https://github.com/TanmoyAcharya/quantum-noise-simulator/blob/e7419c3f7efccfe8c12d83342732beccf0ecbb0e/LICENSE)

```text
MIT License

Copyright (c) 2026 TanmoyAcharya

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

### [Braytech-Findings/SCSU-WERTH-Quantum-Computing-Project](https://github.com/Braytech-Findings/SCSU-WERTH-Quantum-Computing-Project/blob/e766c1dd1d2678b8c7893127e726216261b5b9a7/LICENSE)

```text
MIT License

Copyright (c) 2026 Abdellah Aly

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED,
INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A
PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT
HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION
OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF COURSE OF THE SOFTWARE OR THE
USE OR OTHER DEALINGS IN THE SOFTWARE.
```

### [unitaryfoundation/metriq-gym](https://github.com/unitaryfoundation/metriq-gym/blob/a7695609f385e8f24dc2bf395720e985ff137303/LICENSE)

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
