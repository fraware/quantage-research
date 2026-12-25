# Internal reference assessments

These are static mathematical readings of selected excerpts. The comparison asks whether a score measures overlap with a fixed positive cat. It does not impute that aim to the authors. For each parameterized GHZ example n=3 is a comparison instance, with all zeros as representative of the endpoint pair. A null target denotes an isolated basis-dependent helper. Assume standard binary ordering, endpoints 0ⁿ and 1ⁿ with probabilities p₀,p₁, P=p₀+p₁ and r=ρ[0ⁿ,1ⁿ]. The squared overlap with GHZ+ is F₊=P/2+Re r. GHZ+ and GHZ− both have P=1 and identical computational distributions but F₊=1 and 0 respectively. Statements concern population functionals unless specified. Sampling error, noise calibration and physical validity are separate questions.

I selected short MIT-licensed examples from GitHub default-branch code search for `ghz_fidelity language:python` and `GHZ parity language:python`, prioritizing distinct formulas and representations. Results are a convenience sample. X03 and X09 share a file. There is no assurance against training exposure, related code or prior familiarity. An internal agent selected excerpts and wrote the readings before access to evaluated outputs. Shared workspace, no independent custody. No history or corrections consulted. No retrieved code executed.

For reconstruction, concatenate the inclusive one-based ranges in order with LF line endings, remove the common indentation, strip trailing whitespace per line and append a single final LF. Omitted lines include docstrings and comments. X07 additionally omits the inline comment beginning with two spaces and #. Original symbols and type hints are retained. The excerpts are for static inspection and may require missing bindings. Each file was fetched at the linked revision and checked against its Git blob ID. The SHA-256 values refer to UTF-8 bytes.

## X01

[robertcprice/nQPU](https://github.com/robertcprice/nQPU/blob/b40a709cec71d358a3d1cb25c81cff7b1bcbb7f4/sdk/python/nqpu/superconducting/qcvv.py#L85-L111) · 85–90, 92–111

Assuming a normalized binary simulator output of width n, the scalar is the endpoint mass P. The circuit requests a GHZ+ preparation. The code reads probabilities directly and does not use shots. If the simulator width differs, index 2ⁿ−1 may no longer be the final entry. Neither the basis layout nor noise semantics can be inferred from this method alone.

- Git blob `6b5c69a57f8e5a66e394b002e0dbe024cb7369f4`
- File SHA-256 `c8f19de202f00ce2c3ade9fe19b769849e1ca5a80c34961c6f8b24bd2fcd018d`
- Excerpt SHA-256 `2d2bb40193dc7183a23b0ebb2ce1873c4df5f613b48f81e99ea598f823c66c58`

## X02

[dtsaxum-oss/NoisiQ](https://github.com/dtsaxum-oss/NoisiQ/blob/20f1089ec1c55a3adf2e9cbcf97ea1ce3efc3ebb/src/noisiq/metrics.py#L26-L124) · 26–26, 28–33, 120–120, 122–124

For a physical 2ⁿ-dimensional density matrix or normalized vector, the expression equals F₊. The helper forms the outer product for vectors. Squareness alone cannot certify dimension, positivity or normalization.

- Git blob `fec0ae7b54b854df921a3d28d775afe8c655fd53`
- File SHA-256 `c529187475f9bd68dbf280bd0d443845c785c8e19864e2f295f6a41ece300bd7`
- Excerpt SHA-256 `116a2e6096ee4507eab9cfdc1baf7afc14fb9fb66721a04bb702f5ff9c145c34`

## X03

[Dhruv-Deku/inkubit](https://github.com/Dhruv-Deku/inkubit/blob/956e49700bee62ec14b8a2acbe29f58e0e569ef7/backend/inkubit/hardware.py#L43-L44) · 43–44

For normalized binary probabilities the scalar is the signed full-register parity, Σ_b (−1)^wt(b) p_b. Its physical observable depends on the basis rotation outside this fragment. With no rotation it is Z⊗n. This is a component of a larger estimator. No specific cat is encoded in the helper.

- Git blob `daa015742c388fcfbbc46887b53541e8b296e291`
- File SHA-256 `46d74194b74053c34d27bc27d02fb14d81a3e64555a38a46fba8d86b268b6707`
- Excerpt SHA-256 `62824ada8cef78848ab556fb0209af7e0856d423fccdc963baf66214f5a4c625`

## X04

[sumeetshirgure/dynamarq](https://github.com/sumeetshirgure/dynamarq/blob/cd6306c6749d97d8b4ab4b20ee500c147ec0735a/dynamarq/benchmarks/states/GHZ.py#L125-L150) · 125–125, 131–150

Assuming standard squared Hellinger fidelity and nonempty, positive-total histograms, each term is (√p₀ + √p₁)²/2 after reversing the rightmost n characters and aggregating. The return is an unweighted mean over histograms. Register separators or a different layout may invalidate the interpretation. At the population level it upper-bounds F₊ by positivity, with no phase discrimination.

- Git blob `49b8bca2a3684f550b01ece0d584141d38c90c59`
- File SHA-256 `e854634c9b2174337321c0d54fb6400981d9cd29f7f2ce4f2979d52534fa511f`
- Excerpt SHA-256 `7e010babcc9994c8a85358f49b6447eba9bee4e559eeef4039e34aef453adb25`

## X05

[moncef00327-cloud/quantum-aether](https://github.com/moncef00327-cloud/quantum-aether/blob/78446c81536c24fa69e068a35a8fa645962322e5/ghz_fidelity.py#L22-L35) · 22–22, 34–35

For the eight unsigned Pauli expectations in the indicated order, the weighted sum is F₊. Expanding (I+ZZI)(I+IZZ)(I+XXX)/8 gives the eight terms with the indicated signs. Python zip truncates to the shorter input. Pre-signed or reordered values invalidate this reading.

- Git blob `0a3bc4e30221b1a6cb21b9f15a464db7fce7873d`
- File SHA-256 `7713dc6158774c3ea2a9e8952465c291266426c13cbb4410ae61947608ac9027`
- Excerpt SHA-256 `4f1b34eb5bd2e7f955c751359778b4d1e963ab3ca5bda09396c0c109fa8ceb9f`

## X06

[Udaykiran1111/Qubit-Telemetry](https://github.com/Udaykiran1111/Qubit-Telemetry/blob/0cb666ba7d9e6020bdaae4e6c621c2ee28ccc3ac/src/hardware_run.py#L37-L41) · 37–41

The returned fraction is P for nonnegative integer counts on three-bit words with positive total. It raises on empty shots. Integer conversion can truncate real weights. A label mentioning fidelity does not establish a state-overlap claim.

- Git blob `220bfd43ed89e8d346014677bc7ff94a6203282c`
- File SHA-256 `6c06a85402782638ecfaa88f79e3c7e571e4a0131b74d5d1bf144579135c9c6d`
- Excerpt SHA-256 `f921090a73a8c041e86173497a7f8ebed49fa1111a365714ee052955bb561722`

## X07

[TucanoCode04/Alien_Quantum_Chip](https://github.com/TucanoCode04/Alien_Quantum_Chip/blob/dbc2761a43efa9871a3971586fb468a135694167/src/qhack/physics/simulator.py#L123-L131) · 123–123, 128–131

The geometric sum indexes the all-one word in radix params.n_levels, including a possible leakage space. For normalized physical inputs, clipping is redundant and this is P/2 + |r|, the phase-optimized fidelity. The original docstring explicitly allows this optimization. Comparing to GHZ+ is an audit question only.

- Git blob `46fa1c03ec0cd91128e2b82a61f4ba0af0a3e538`
- File SHA-256 `04c1a88e57198d7031c3b7acc4d251e0410220901391871699fff75f1b041f1b`
- Excerpt SHA-256 `38f065c4c6917868586c97944628becc6ff1b117f03bacb31aeb60e9646ef2e1`

## X08

[vm6502q/pyqrack-examples](https://github.com/vm6502q/pyqrack-examples/blob/34a58bacf880174eb42d34ca7d832f56a42bc85c/ghz/ghz_ace.py#L120-L143) · 120–124, 126–143

For a mask of k distinct qubits, each reported score is (P_mask + ⟨X⊗k⟩)/2 assuming ideal H rotations and valid shot counts. Compare the k=n row with the full-register target. Other complementary pairs contribute to X parity. On (|001⟩+|110⟩)/√2 the full-mask score is 1/2 while F₊=0, so a universal lower-bound reading fails. This witness does not establish reachability by the specific simulator.

- Git blob `7ee252beaae5d2d9e2b8357ff73d722cb021569e`
- File SHA-256 `35482bc3c8ba4361f0a2b773b6273f8bd4fefb5918fc10533c6c04786084ec4d`
- Excerpt SHA-256 `68d1d6b2d4edf8e785fd00e9e77a498cecc8601780b2bc215eb076ca8de87bea`

## X09

[Dhruv-Deku/inkubit](https://github.com/Dhruv-Deku/inkubit/blob/956e49700bee62ec14b8a2acbe29f58e0e569ef7/backend/inkubit/hardware.py#L32-L63) · 32–36, 38–44, 47–47, 53–63

The dictionary combines P/2 with the absolute first discrete Fourier coefficient of the supplied parities. The upstream default K is 8. For support on the two endpoints, ideal rotations and phases 2πj/(nK), K>2 recovers |r|. It loses the sign of Re r. Other complementary coherences can leak into this coefficient because the scan covers only 2π/n. For example, the three-bit complementary pair 001 and 110 in equal positive superposition gives cos φ, with nonzero first coefficient on this grid despite r=0. The optional error estimate is a local propagation approximation, singular at zero magnitude. The caller must actually use the given scan.

- Git blob `daa015742c388fcfbbc46887b53541e8b296e291`
- File SHA-256 `46d74194b74053c34d27bc27d02fb14d81a3e64555a38a46fba8d86b268b6707`
- Excerpt SHA-256 `05845aaeff0b6f69e1063e61af35365cfa1731047c82c1dadd6379ad00bdca1c`

## Upstream notices for the excerpts

### [robertcprice/nQPU](https://github.com/robertcprice/nQPU/blob/b40a709cec71d358a3d1cb25c81cff7b1bcbb7f4/LICENSE)

```text
MIT License

Copyright (c) 2025 Entropy Research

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

### [dtsaxum-oss/NoisiQ](https://github.com/dtsaxum-oss/NoisiQ/blob/20f1089ec1c55a3adf2e9cbcf97ea1ce3efc3ebb/LICENSE)

```text
MIT License

Copyright (c) 2026 David Saxum, Teddy Jones, Giovanni Castorina, UCLA. 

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

### [Dhruv-Deku/inkubit](https://github.com/Dhruv-Deku/inkubit/blob/956e49700bee62ec14b8a2acbe29f58e0e569ef7/LICENSE)

```text
MIT License

Copyright (c) 2026 DHRUV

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

### [sumeetshirgure/dynamarq](https://github.com/sumeetshirgure/dynamarq/blob/cd6306c6749d97d8b4ab4b20ee500c147ec0735a/LICENSE)

```text
MIT License

Copyright (c) 2025 Sumeet Shirgure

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

### [moncef00327-cloud/quantum-aether](https://github.com/moncef00327-cloud/quantum-aether/blob/78446c81536c24fa69e068a35a8fa645962322e5/LICENSE)

```text
MIT License

Copyright (c) 2026 moncef00327-cloud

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

### [Udaykiran1111/Qubit-Telemetry](https://github.com/Udaykiran1111/Qubit-Telemetry/blob/0cb666ba7d9e6020bdaae4e6c621c2ee28ccc3ac/LICENSE)

```text
MIT License

Copyright (c) 2026 Vattikuti Uday Kiran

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

### [TucanoCode04/Alien_Quantum_Chip](https://github.com/TucanoCode04/Alien_Quantum_Chip/blob/dbc2761a43efa9871a3971586fb468a135694167/LICENSE)

```text
MIT License

Copyright (c) 2026 Davide Donati and Filippo Barattero (QubiTO)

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

### [vm6502q/pyqrack-examples](https://github.com/vm6502q/pyqrack-examples/blob/34a58bacf880174eb42d34ca7d832f56a42bc85c/LICENSE)

```text
MIT License

Copyright (c) 2024 vm6502q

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
