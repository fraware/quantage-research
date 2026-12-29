# Frozen transfer inventory

Internal curation after method freeze d5a16c7d, 27 December 2026. Data only, no execution of upstream programs. The curator had project context. No external custody, random selection, concealed correction labels or training exclusion. Results support individual audits only.

GitHub code search with a cap of 100 results per query. Search order is recorded as one-based query and result ranks in the returned lists. Current rankings might differ.

1. `depolarizing_error AerSimulator QuantumCircuit measure extension:py size:<3000`
2. `depolarizing_error AerSimulator "qc.h" "qc.cx" measure extension:py size:<6000`
3. `depolarizing_error AerSimulator "QuantumCircuit(2" "add_all_qubit_quantum_error" measure extension:py`
4. `depolarizing_error AerSimulator "QuantumCircuit(2" "add_all_qubit_quantum_error" measure extension:ipynb size:<20000`
5. `depolarizing_error AerSimulator "QuantumCircuit(2" "add_all_qubit_quantum_error" measure extension:ipynb size:20000..100000`

Selection was purposive after inspecting search results and code. I sought short examples with an instantiated small circuit, explicit depolarizing channel, simulator and final measurement in one file or single notebook cell. I retained varied call styles including classes, partial measurement, dynamic parameters and transpilation. I included an inline channel instruction. I preferred complete Python files below 7000 characters and self-contained contiguous notebook sections. The two notebook sources use Python code cells only. A08 includes both widths in the paired comparison. I omitted its installation command. I used the PacktPublishing source for a notebook duplicated under an identical Git commit at ashishpatel26. I excluded repositories already in the three Phase XI source inventories, explicit mutation and fix pairs, and examples with unresolved license or third-party provenance. One example per repository. This is a convenience sample. I did not consult predictor output or execute the predictor during curation.

Each original file and root license was fetched at the recorded commit and checked against its Git blob identifier. For notebook inputs, concatenate the selected cell's source strings verbatim, then take the line slice listed below. Cell indices are zero-based and lines one-based inclusive. Hashes refer to UTF-8 bytes after decoding the example JSON string.

| ID | Query / rank | Source | Location | SHA-256 of input |
|---|---|---|---|---|
| A01 | 1 / 9 | [rakytap/sequential-quantum-gate-decomposer](https://github.com/rakytap/sequential-quantum-gate-decomposer/blob/9285d5752c24c65cc8f39df791f7617a1cfd8f79/benchmarks/density_matrix/spec-quiskit.py) | complete file | `0b954d75e98c5120741b53988fe678a89240b65b29fc88236955f91b40542787` |
| A02 | 1 / 11 | [Slygriyrsk/quantum-communication-simulator](https://github.com/Slygriyrsk/quantum-communication-simulator/blob/edd7dc62e797d4a36875b6db761a05dc59852cb6/python/quantum_sim.py) | complete file | `2b624483973841826fec20208a8a7fb26154813b98ce0c83a972ab094a67ed8c` |
| A03 | 2 / 1 | [georgizhlv/QENS](https://github.com/georgizhlv/QENS/blob/94d29eb9df6c261a72490933e5203f8bc261540f/qens/quantum/noise.py) | complete file | `f535dc2ae3ced33ca24086fe07d3ede78a5ad89b851f73c4c60dcc4ceb24821e` |
| A04 | 2 / 45 | [devendrakhatri981-byte/QuantumBridge-noise-predictor](https://github.com/devendrakhatri981-byte/QuantumBridge-noise-predictor/blob/b69c084f9f66305e45c30895c95b52c244209790/entry032_control_target_derivation.py) | complete file | `46492970914c674bfd443853ef7e9ce4474e281c1befb4b5902e806c5377f3bb` |
| A05 | 3 / 29 | [maiconburn/recoverability-criticality](https://github.com/maiconburn/recoverability-criticality/blob/bc88f934e78a68f326b6014e849db8cf39195a1f/prelab/ibm_pipeline.py) | complete file | `ac0e26e52512444387dd3353b9294aa6ee6bca6c6c3167b7e750e68ca8c4379a` |
| A06 | 3 / 75 | [mamuncseru/hilbertbench](https://github.com/mamuncseru/hilbertbench/blob/0cdb65d4ea8163928fa32b60c6886c535495ee5b/experiments/related_work/demo_mitiq.py) | complete file | `d8ad4cf1804c29ee2056e136efb9831fe83a784fbe361f94eafc7fa1f04a5270` |
| A07 | 4 / 25 | [PacktPublishing/Quantum-Machine-Learning-in-Practice](https://github.com/PacktPublishing/Quantum-Machine-Learning-in-Practice/blob/a5b5fb54f2160cf3173ba9791480eb06ce141d91/notebooks/chapter06.ipynb) | cell 6, lines 1–30 | `33c04a1150b37a4c13c07dcc938161e8d845809721dcd20ee1a26626a9da533b` |
| A08 | 5 / 23 | [mjgpinheiro/Physics_models](https://github.com/mjgpinheiro/Physics_models/blob/051a0e1b137637433e1e8431f6d0a6b438c182be/Qubit_isolado_vs_qubit_integrado.ipynb) | cell 1, lines 9–108 | `5cf433ec3ce047c0fc592f7e6c29cec3c0d04903e3746356a68adcaec157a511` |

Ordered file SHA-256 `ae17ff95334df15dfd5418dcbbb03e32372eef3388a3a2b0f72fea1aeb193835`.

## A01 · [original license](https://github.com/rakytap/sequential-quantum-gate-decomposer/blob/9285d5752c24c65cc8f39df791f7617a1cfd8f79/LICENSE)

Original source blob `3df64ea228e345c38802a73b0511b63d0fd9872c`. License blob `c78a52a0a0b5bbf0320c05d91040cd0bed5190ab`.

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

   Copyright Peter Rakyta, Ph.D.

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

## A02 · [original license](https://github.com/Slygriyrsk/quantum-communication-simulator/blob/edd7dc62e797d4a36875b6db761a05dc59852cb6/LICENSE)

Original source blob `54ce6192da8307aa1d979e2be0d8ee9998e54722`. License blob `50705f73a957456807a2df04ab06496cc2c30b53`.

```text
MIT License

Copyright (c) 2025 Saharsh Kumar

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

## A03 · [original license](https://github.com/georgizhlv/QENS/blob/94d29eb9df6c261a72490933e5203f8bc261540f/LICENSE)

Original source blob `2786d2e5ed03422a43b21214dbfd5ac75ab5e933`. License blob `6cba33e083844c7ee97bbc631bba34301aa22aa1`.

```text
MIT License

Copyright (c) 2026 George Zhelev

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

## A04 · [original license](https://github.com/devendrakhatri981-byte/QuantumBridge-noise-predictor/blob/b69c084f9f66305e45c30895c95b52c244209790/LICENSE)

Original source blob `4e78c0007e6e6948d3d6827384da834f59469a14`. License blob `bc2f75a85dfa67085d2f1ac94aeb639a1a2407cd`.

```text
MIT License

Copyright (c) 2026 QuantumBridge Project

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

## A05 · [original license](https://github.com/maiconburn/recoverability-criticality/blob/bc88f934e78a68f326b6014e849db8cf39195a1f/LICENSE)

Original source blob `03cc7f528f2577065932f16de41ff1d2a92ce8ee`. License blob `fccdd1ff110917bba591486c30afe5f6ed23f7ed`.

```text
MIT License

Copyright (c) 2026 Maicon Esteves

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

## A06 · [original license](https://github.com/mamuncseru/hilbertbench/blob/0cdb65d4ea8163928fa32b60c6886c535495ee5b/LICENSE)

Original source blob `47c4d1a3a1f321c0a02463672443f2ee8af66a2c`. License blob `54da38596ba10de1da6c7a3a1c6d394262551a7e`.

```text
MIT License

Copyright (c) 2026 Md. Abdullah Al Mamun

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

## A07 · [original license](https://github.com/PacktPublishing/Quantum-Machine-Learning-in-Practice/blob/a5b5fb54f2160cf3173ba9791480eb06ce141d91/LICENSE)

Original source blob `f8b74072fd7d867e248224c51295a9402c9b2e9e`. License blob `ac65e5ba165c236b24e30f0fa1badb5fdf9b370a`.

```text
MIT License

Copyright (c) 2026 Packt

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

## A08 · [original license](https://github.com/mjgpinheiro/Physics_models/blob/051a0e1b137637433e1e8431f6d0a6b438c182be/LICENSE)

Original source blob `b1b20cecac946df6c8059994b6563f5a4c07aabd`. License blob `354d671b3692bee23f7ea6b2fbf88b952bd242fa`.

```text
MIT License

Copyright (c) 2023 Mario J. Pinheiro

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
