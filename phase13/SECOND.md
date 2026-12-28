# Secondary transfer inventory

Internal curation after method freeze bd81baf4, 27 December 2026. Data only, no execution of upstream programs. The curator had project context. No external custody, random selection, concealed correction labels or training exclusion. Results support individual audits only.

GitHub code search with a cap of 100 results per query. Search order is recorded as one-based query and result ranks in the returned lists. Current rankings might differ.

1. `AerSimulator "add_all_qubit_quantum_error" measure extension:py size:<5100`
2. `AerSimulator "add_all_qubit_quantum_error" measure extension:py size:5100..8500`

The [secondary protocol](TRANSFER.md) governs this exploratory collection. I excluded the repositories in the Phase XI inventories and every repository returned in the five A searches, including those absent from the final A inputs. The inventory is a purposive sample of source code. I excluded security or password applications, synthetic bug datasets and ambiguous license scope. I sought complete short programs or modules with a root MIT license, under 7,000 decoded characters. The literal token screen sought `AerSimulator(`, `QuantumCircuit(`, `.measure`, `.run(` and `.add_all_qubit_quantum_error(`. I inspected the circuit, measurement and execution lines to identify terminal records. I kept one example per repository in result order. Earlier auxiliary measurements were admissible if a terminal measurement was also present. I did not select for gate or noise dimensionality, loop structure or diagnostic output. No predictors or upstream scripts were run by the curator. The rule was decided while examining search results, not preregistered. The inputs include helpers, classes and parameterized circuits. Their presence does not establish a successful or reachable execution.

Each input is the full unedited file at the indicated commit. UTF-8 bytes after JSON decoding were checked against the Git blob identifier for both program and root license. The table records the source SHA-256.

| ID | Query / rank | Source | Location | SHA-256 of input |
|---|---|---|---|---|
| B01 | 1 / 15 | [JitheshMithra/QECops](https://github.com/JitheshMithra/QECops/blob/999a9906c5fef652a73a3cced5e51fad5a58d330/src/validation.py) | complete file | `0de2ea15eb486c62e5ee65e6f137e4725de1134cba4e204fd8e577ae558da4cd` |
| B02 | 1 / 52 | [shanjeev-b-u/qec-code-comparison-depolarizing-noise](https://github.com/shanjeev-b-u/qec-code-comparison-depolarizing-noise/blob/dfc4152caa8c344d84914fd299a0a6f4018fb5f2/aer_bitflip_check%20%281%29.py) | complete file | `ea92f41b82e8873a20528e7e9fea7565782ffbd6d2483500eed88564976c31f5` |
| B03 | 2 / 11 | [vikramsankhala/qubits-to-systems](https://github.com/vikramsankhala/qubits-to-systems/blob/20d3b2a21f89d8d36dd6fdc48f15f6b3cb75c8ec/q2s/noise.py) | complete file | `d0563f111347e6994ddfb17857581747a9832cff8e39848b371f31db08e2306c` |
| B04 | 2 / 23 | [Raghul2808/EntroQ](https://github.com/Raghul2808/EntroQ/blob/988a40694a7aeeacaaf7cec5bd438e0176428d57/backend/core/circuit.py) | complete file | `3e1b0373fcca4b6f35fe26e8f35d28854075777e970c08fd1131c01e153e91c8` |
| B05 | 2 / 39 | [Keremdesuu/Quantum-Random-Number-Generator-QRNG-](https://github.com/Keremdesuu/Quantum-Random-Number-Generator-QRNG-/blob/0f63c7e54fb37036a29a6b57bc0936e8357dacc4/QRNG_vs.py) | complete file | `da7a5e0837e84bbba3d279d1152a40706e2a57f2d331baa3f17baa96907e385c` |
| B06 | 2 / 42 | [Ninjacornix/quantum-noise-simulator](https://github.com/Ninjacornix/quantum-noise-simulator/blob/b77b0aefbd46ac7af2b3d61093a3aa4656824e0b/utils/qft.py) | complete file | `b1568ed78ff84cf8554b9ac1eb3c2e2ec5bab99053db0fff50e88de15009aed2` |
| B07 | 2 / 53 | [happyc0der/quantum-experiments](https://github.com/happyc0der/quantum-experiments/blob/41d6ddfe1fcd27a2f26a34443c0ede9412287584/experiments/04_noise.py) | complete file | `6fb5ed8c24a1a495129969e95426ed74aa3c9bea6314180942628774268bfb70` |
| B08 | 2 / 65 | [qrclab-ui/thelab](https://github.com/qrclab-ui/thelab/blob/b398269b9b3b974cb6a305522f7edc539d3ea55d/qrc_sim/simulator.py) | complete file | `ae93bb4dbf7ecd223bf8b6596b7723bef963caa1b95254ea996ff13a600b7b22` |

Ordered file SHA-256 `d332dd46224bd77b1e14013fcf6effcc29db01554548d807328c0bae9d43895e`.

## B01 · [original license](https://github.com/JitheshMithra/QECops/blob/999a9906c5fef652a73a3cced5e51fad5a58d330/LICENSE)

Original source blob `894023fda02f5717fa86ee857528ab3fb4e365c3`. License blob `dc247fb7b5f5748c1acc379e1344cf70e6398db8`.

```text
MIT License

Copyright (c) 2025 JitheshMithra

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

## B02 · [original license](https://github.com/shanjeev-b-u/qec-code-comparison-depolarizing-noise/blob/dfc4152caa8c344d84914fd299a0a6f4018fb5f2/LICENSE)

Original source blob `616ae8c4237dfb65e68ecb7ad062a1aefa21a965`. License blob `70de4db25b9f20bbb75b6bae43ce18508dd53d6c`.

```text
MIT License

Copyright (c) 2026 SHANJEEV B U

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

## B03 · [original license](https://github.com/vikramsankhala/qubits-to-systems/blob/20d3b2a21f89d8d36dd6fdc48f15f6b3cb75c8ec/LICENSE)

Original source blob `1ce53637834fc2cfcd031ae746687e69f54f2311`. License blob `671b61edd9de5d00295a51273902782866597d20`.

```text
MIT License

Copyright (c) 2026 Vikram Singh Sankhala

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

## B04 · [original license](https://github.com/Raghul2808/EntroQ/blob/988a40694a7aeeacaaf7cec5bd438e0176428d57/LICENSE)

Original source blob `ab21f85764197868cbc2a2e1debbee42c9ae21b2`. License blob `f0143983958d574fcabe6a1f0dfad5539144f0d2`.

```text
MIT License

Copyright (c) 2026 Somnath Shaw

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

## B05 · [original license](https://github.com/Keremdesuu/Quantum-Random-Number-Generator-QRNG-/blob/0f63c7e54fb37036a29a6b57bc0936e8357dacc4/LICENSE)

Original source blob `ae646232b4b6f2c795d67381820836e463faad7a`. License blob `5ccfee42cac05226b8298dd7585cd1b0434c695c`.

```text
MIT License

Copyright (c) 2025 Keremdesuu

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

## B06 · [original license](https://github.com/Ninjacornix/quantum-noise-simulator/blob/b77b0aefbd46ac7af2b3d61093a3aa4656824e0b/LICENSE)

Original source blob `10188848a25ed848af99e0cd16cdc87562b0ddee`. License blob `2ed084e832d0d8ba6e6072b931c14fc967bf159c`.

```text
MIT License

Copyright (c) 2025 Milan Vrankić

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

## B07 · [original license](https://github.com/happyc0der/quantum-experiments/blob/41d6ddfe1fcd27a2f26a34443c0ede9412287584/LICENSE)

Original source blob `c70c7bc8a6712bf759aad4de2ba21ec2ba2b4dd6`. License blob `dc0f8afbd8843010de1461c627b5d67606da488e`.

```text
MIT License

Copyright (c) 2026 happyc0der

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

## B08 · [original license](https://github.com/qrclab-ui/thelab/blob/b398269b9b3b974cb6a305522f7edc539d3ea55d/LICENSE)

Original source blob `0d8f65fc1c9353dc90b78823dda29817f2a63b0e`. License blob `ba6e5ea746061c7e9b93f641c70e6460c67b9ac4`.

```text
MIT License

Copyright (c) 2026 qrclab-ui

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
