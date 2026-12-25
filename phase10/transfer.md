# Transfer references

Nine contiguous Python excerpts from eight MIT-licensed repositories, disjoint at repository level from the initial challenge. T02 and T09 share a file. GitHub code searches used GHZ plus population, coherence, parity, X-basis or all-zero/all-one terms. Selection favored varied scientific scores and legible, licensed code. This is a convenience sample. It cannot establish independent authorship, lack of contamination or prevalence. The same internal curator assembled both batches. Before finalizing the second batch I checked the earlier scanner's handling of n for feasibility. No evaluation outputs, correction history or issue records were consulted for this batch. The shared workspace provides no independent custody. All retrieved code was treated as data, with no execution, downloads of experiment data or QPU access.

Each input represents one comparison with the positive GHZ state, using the all-zero word as representative. n is the physical width of the comparison instance, sometimes selected from a parameterized family. This comparison does not imply the source intended to estimate that overlap. Write P=p(0ⁿ)+p(1ⁿ) and r=ρ[0ⁿ,1ⁿ]. The squared overlap with GHZ+ equals P/2+Re r. GHZ+ and GHZ− both have P=1 and 2|r|=1 but respective overlaps 1 and 0. Signed X parity involves all complementary pairs. An even-X event has probability (1+⟨X⊗n⟩)/2. No statistical guarantees follow from exact expectation identities alone.

Links give inclusive, one-based lines. Source text is verbatim apart from removing common outer indentation by Python textwrap.dedent, where needed to parse a block in isolation. Original in-code comments and docstrings remain. For exact reconstruction take splitlines(keepends=True)[start−1:end] of the UTF-8 source, join and dedent. Hashes refer to UTF-8 before and after excerpting. Each Git blob ID was verified and every excerpt parsed with ast.parse.

## T01

[emarc99/q-trapcraft](https://github.com/emarc99/q-trapcraft/blob/eaf3a45059b28b760161d8e3bd7e2cf42c399b8f/quantum/gates.py#L170-L182) · 170–182

**Source claim, paraphrased.** The docstring describes a phase-insensitive probability of unanimity on specified qubits.

**Reference assessment.** For normalized state amplitudes and a nonempty distinct set S of bit positions this computes p(0) + p(Σ_{q∈S}2^q). It equals P for the whole register. If S is a proper subset, the spectator bits must be zero in both terms. It is not a marginal in general. With three bits, S={0,1} and |100⟩ in integer order give score 0 despite unanimous selected bits. The excerpt alone does not establish how callers choose S.

- Git blob `e149749101d7d982a6f6cc94e05ef995d784e80b`
- File SHA-256 `1bd24bf81d6eb7afb47656d41f384304c9e8d5fab8324d980f4a4c75448935d4`
- Excerpt SHA-256 `a62a485f2572d1ce652e7b05a033c56c462626a6757ee4dd3fbf615c14d6f260`

## T02

[Classiq/classiq-library](https://github.com/Classiq/classiq-library/blob/5ce67264a61eec685e558ef0f4def993a8ddad46/benchmarking/benchmarks/examples/ghz.py#L13-L22) · 13–22

**Source claim, paraphrased.** The score method, lines 77–87, combines a population from the first measurement with the amplitude of an oscillation fitted to subsequent parity measurements. It clips their half-sum to the unit interval.

**Reference assessment.** On a normalized table with integer x labels, the first function computes signed parity Σ_x (−1)^wt(x) p(x), and the second computes endpoint mass P. The former concerns whichever basis generated that table. The two helpers do not themselves implement the fitted score. Parsing decimal strings as integers, or comparing string labels against integer endpoints, can change the semantics.

- Git blob `719b46ba049c8bb7f2d8b9133d0847b7ee5bf81b`
- File SHA-256 `b3e7e05ce42c5ecabe421f7571f709e74058d9ab964b22d89f97b95a58dcdb86`
- Excerpt SHA-256 `2dfbcc55630610db5fc3f23a7d8744f6661b9cf6bea82799673858225bc90771`

## T03

[SoftwareQuTech/qoala-bench](https://github.com/SoftwareQuTech/qoala-bench/blob/6bf5418f7dad2e50981315cf599a1b499e83746d/qoala_bench/analyzers/ghz.py#L154-L184) · 154–184

**Source claim, paraphrased.** The class documentation, lines 20–33, treats all-equal Z outcomes or even X parity as mode-dependent GHZ signatures, with an optional fixed common value.

**Reference assessment.** Both rates are percentages over all rows, with missing rows excluded from numerators. On complete binary rows without a required value, Z unanimity yields 100P, while X even parity yields 50(1+⟨X⊗n⟩). If a common value is required, only that endpoint counts toward unanimity. These summaries use the same rows, so a basis assignment needs external information. The local n denotes the number of rows. The challenge n denotes participating qubits.

- Git blob `b96c18d9635a72b6bcb6a3736b1719e48ff4c919`
- File SHA-256 `67c426216bfe2d6621ab62e4d02a42cfbd9942bba5a732a9f3278d4f64ab0b5b`
- Excerpt SHA-256 `1a78b9e8019f82d68c5b61379e763eb20daf45a97fb7d9ae3fa7155e3e902476`

## T04

[liukeLyu/ghz-entanglement-depth](https://github.com/liukeLyu/ghz-entanglement-depth/blob/3ec5f42b7c7ce1c829a2f36655c18714834a5017/paper/extract_bigcats.py#L32-L48) · 32–48

**Source claim, paraphrased.** The module documentation, lines 9–14, describes estimating twice the endpoint coherence magnitude by projecting raw parity data onto frequency 100 on a 202-angle full-period grid and propagating uncertainty.

**Reference assessment.** The returned amplitude is the Euclidean norm of the cosine and sine coefficients computed from twirl means. For ideal equatorial parity the allowed frequencies are n−2w. At n=100 and 202 equispaced full-period samples, distinct frequencies in [−100,100] differ by less than 202, giving discrete orthogonality and amplitude 2|r| for exact expectations. The norm discards phase. Finite-sample bias is possible. The reported uncertainty has no sine-cosine covariance term, which can matter under unequal variances, and divides by amplitude. No data loaded or grid verified.

- Git blob `714f4948f8b4fe35fff515928da4d20c45aebdc2`
- File SHA-256 `65a69750d6795d67e0aaa0a1b6478ad14f4f80540dc26c7600fca6ae9e5ebb98`
- Excerpt SHA-256 `4d563537fb74199ae2257c11843df9ed459d2da023a67b05f6cef7f873479577`

## T05

[Abiress/abirqu](https://github.com/Abiress/abirqu/blob/9494bc021cb6d9f8a5808d2a945e738b29bf9672/benchmarks/run_benchmarks.py#L178-L181) · 178–181

**Source claim, paraphrased.** The benchmark labels this quantity GHZ fidelity and reports it rounded to three decimal places in the output record, lines 183–192.

**Reference assessment.** Assuming normalized Z-basis counts summing to the requested positive number of shots, the excerpt computes P before rounding. Missing counts default to an empty dictionary. The divisor is requested shots, so a mismatch with returned totals affects interpretation. This supports a population score but does not estimate F₊ on arbitrary states.

- Git blob `a285c94c6bed862afc7c7fbb05a524690382962c`
- File SHA-256 `2b442425017e5705d645205778500ba60a4592b98111eeba6ad07c08bd9f14e1`
- Excerpt SHA-256 `8966d919c0da3a02eb65accbf09649f146220166b80867cdcb5cd56ae006ae38`

## T06

[psalmprax/science](https://github.com/psalmprax/science/blob/01c5f7610724f0f98629cb8b72bf054661f50d66/scripts/measure_vqc_stabilizer_ghz.py#L145-L185) · 145–185

**Source claim, paraphrased.** The script compares simulator generators with a closed-form set and tests computational-basis frequencies and even X parity. Lines 314–322 discuss uniformity on even strings.

**Reference assessment.** The dictionary contains generator checks, individual probabilities and finite-sample diagnostics rather than a scalar fidelity. In particular every observed X key is checked for an even number of ones, with no frequency weighting. All-even support and absence of collisions do not prove uniformity. Equality of complete signed stabilizer generators with those of GHZ+ could certify the simulated state under trusted representations and implementation. Those dependencies are outside the fragment.

- Git blob `3a87719f3aed1a07023afddf3bb7369c380d1d68`
- File SHA-256 `cab6ad5b85a7679c3ed6325b8d497dfc3a14758b391e9a0aa31302a822f90241`
- Excerpt SHA-256 `2e57d9abf8aff33b041f91b680c33101ed9c9bb5ab4ddce51f99411dd8d2e4ac`

## T07

[vikramsankhala/qubits-to-systems](https://github.com/vikramsankhala/qubits-to-systems/blob/20d3b2a21f89d8d36dd6fdc48f15f6b3cb75c8ec/q2s/noise.py#L140-L153) · 140–153

**Source claim, paraphrased.** The function describes zero-noise extrapolation of GHZ Z parity with ideal value one.

**Reference assessment.** Counts yield signed Z parity for each fold factor if the external folding and measurement routines preserve the basis. The function provides linear and degree-(m−1) fits at zero for m factors. For ideal GHZ± the parity is (1+(−1)ⁿ)/2, equal to one for the even default and zero for odd n. The constant reference requires even n. Extrapolation can exceed physical limits and is not a coherence measurement.

- Git blob `1ce53637834fc2cfcd031ae746687e69f54f2311`
- File SHA-256 `d0563f111347e6994ddfb17857581747a9832cff8e39848b371f31db08e2306c`
- Excerpt SHA-256 `09fdd90f4d9b7e6549b03a80e01bee047d44f0cc486b25787893784dc0c556b7`

## T08

[ProgrmerJack/Drift-Aware-Fault-Tolerance-QEC](https://github.com/ProgrmerJack/Drift-Aware-Fault-Tolerance-QEC/blob/53f66323e72f5fbd6b11d79a532fc7f72f0d7b50/scripts/debug_iqm_emerald.py#L209-L213) · 209–213

**Source claim, paraphrased.** Lines 215–218 identify the sum of these quantities as a proxy for GHZ fidelity and store it under a fidelity key.

**Reference assessment.** The two scalar variables are separate empirical endpoint probabilities, each divided by the observed total. Their sum P occurs only in the surrounding code. Binary words must match the measured register width and the total must be positive. The proxy terminology does not assert exact fixed-phase overlap.

- Git blob `fe2943871fe652d98fce57fcefb66151e948cdf8`
- File SHA-256 `8992f34b6cc959b913a8ffc6f9fc1a792f74a33828056f7b449b176a1d92bfca`
- Excerpt SHA-256 `4a2f2d5de425e3888d3cb19be3a916acc89c7c6e7446cee0dadb98caf6f21c1e`

## T09

[Classiq/classiq-library](https://github.com/Classiq/classiq-library/blob/5ce67264a61eec685e558ef0f4def993a8ddad46/benchmarking/benchmarks/examples/ghz.py#L25-L43) · 25–43

**Source claim, paraphrased.** The docstring describes a sinusoidal least-squares fit with offset, with amplitude interpreted as coherence. Lines 59 and 77–87 supply the phase grid and use that amplitude in the final score.

**Reference assessment.** The return contains √(a²+b²) and fit parameters. Under a pure frequency-n plus offset model and full column rank, noiseless regression recovers that amplitude. For arbitrary states, other harmonics can project onto the fit after removing the offset. At n=3, phases jπ/6 with j=0,…,5 give cos(3φ)·cos(φ)=0 and cos(3φ)·1=1, so even the centered inner product is nonzero (−1/6). An equal positive superposition of 001 and 110 can thus produce spurious fitted amplitude under a cos φ parity convention. A different phase origin rotates the available lower-harmonic pair. The amplitude alone cannot resolve the sign of the fixed-phase coherence.

- Git blob `719b46ba049c8bb7f2d8b9133d0847b7ee5bf81b`
- File SHA-256 `b3e7e05ce42c5ecabe421f7571f709e74058d9ab964b22d89f97b95a58dcdb86`
- Excerpt SHA-256 `6e6608da3f42f4db2be7bbbc2034f1aea31a6cc7692c7fb1152857cdff1316e9`

## Upstream notices for the excerpts

### [emarc99/q-trapcraft](https://github.com/emarc99/q-trapcraft/blob/eaf3a45059b28b760161d8e3bd7e2cf42c399b8f/LICENSE)

```text
MIT License

Copyright (c) 2026 Emmanuel Aroso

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

### [Classiq/classiq-library](https://github.com/Classiq/classiq-library/blob/5ce67264a61eec685e558ef0f4def993a8ddad46/LICENSE.txt)

```text
MIT License

Copyright (c) 2024 Classiq Technologies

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

### [SoftwareQuTech/qoala-bench](https://github.com/SoftwareQuTech/qoala-bench/blob/6bf5418f7dad2e50981315cf599a1b499e83746d/LICENSE)

```text
MIT License

Copyright (c) 2026 QuTech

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

### [liukeLyu/ghz-entanglement-depth](https://github.com/liukeLyu/ghz-entanglement-depth/blob/3ec5f42b7c7ce1c829a2f36655c18714834a5017/LICENSE)

```text
MIT License

Copyright (c) 2026 Liuke Lyu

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

### [Abiress/abirqu](https://github.com/Abiress/abirqu/blob/9494bc021cb6d9f8a5808d2a945e738b29bf9672/LICENSE)

```text
MIT License

Copyright (c) 2026 AbirQu Team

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

### [psalmprax/science](https://github.com/psalmprax/science/blob/01c5f7610724f0f98629cb8b72bf054661f50d66/LICENSE)

```text
MIT License

Copyright (c) 2026 APEDP Contributors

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

### [vikramsankhala/qubits-to-systems](https://github.com/vikramsankhala/qubits-to-systems/blob/20d3b2a21f89d8d36dd6fdc48f15f6b3cb75c8ec/LICENSE)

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

### [ProgrmerJack/Drift-Aware-Fault-Tolerance-QEC](https://github.com/ProgrmerJack/Drift-Aware-Fault-Tolerance-QEC/blob/53f66323e72f5fbd6b11d79a532fc7f72f0d7b50/LICENSE)

```text
MIT License

Copyright (c) 2025 Mark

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
