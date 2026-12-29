# Phase XII source inventory

Internal curation after method freeze `fe2b757a`, 27 December 2026. Data only. No upstream code executed.

[QASMBench](https://github.com/pnnl/QASMBench/tree/357b942396d5c2b7cbc1c229c585a6ef5ccaebac) was selected for its small original circuits under a permissive license. The other repositories surveyed at search level were Qiskit/qiskit and openqasm/openqasm. GitHub code search query `qelib1.inc measure extension:qasm`, restricted to pnnl/QASMBench, limit 60. Take the first 16 returned paths matching `^small/[^/]+/.*_n[2-7]\.qasm$`. Keep every circuit with strictly terminal measurements, including unsupported gate families. No predictor was run by the curator. The rule was recorded during curation, after seeing the search results. The table fixes the actual order in case search ranking changes.

Each source string is a whole unmodified file. Hash UTF-8 bytes after JSON decoding, preserving source line endings. All candidate blobs and both notices were checked against Git object IDs at commit `357b942396d5c2b7cbc1c229c585a6ef5ccaebac`. Rejected rows are listed for provenance and are outside the transfer denominator.

| Rank | ID | Source | SHA-256 |
|---:|---|---|---|
| 1 | interleaved | [qec_sm_n5.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/qec_sm_n5/qec_sm_n5.qasm) | `dcf8d069188a5cf96a04aaaed23ff6f78e3663523c429609676e066a90332598` |
| 2 | interleaved | [shor_n5.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/shor_n5/shor_n5.qasm) | `e4dace5c3769f934e9c94786e9e12e5b2106960792a0812816cce36bc3b1a615` |
| 3 | Q01 | [qrng_n4.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/qrng_n4/qrng_n4.qasm) | `627d604f685cebe71f4d079cea6a9266a8d6a136279b6199b32cbc010079a184` |
| 4 | interleaved | [inverseqft_n4.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/inverseqft_n4/inverseqft_n4.qasm) | `2b950bb566ea547918adcea27b13defb3ad31fb10bf3b4ccb25d51e91b5527b1` |
| 5 | Q02 | [lpn_n5.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/lpn_n5/lpn_n5.qasm) | `4216e9b4fdf9f22e6ae4f92a67aac8c634209093db4e3f0290f5413165b4de87` |
| 6 | Q03 | [deutsch_n2.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/deutsch_n2/deutsch_n2.qasm) | `56a7b3389495fb497df1a331abb7d4f64ac57d397aaa1c1169d0ac33a10889cd` |
| 7 | Q04 | [iswap_n2.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/iswap_n2/iswap_n2.qasm) | `0c6d4dffaeb32c5758511cb51d5f89bcb6c97f3f60c1f5e3cbbeabb53c53ed50` |
| 8 | Q05 | [cat_state_n4.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/cat_state_n4/cat_state_n4.qasm) | `caa882935bb73087db2edbee2aa77133965bdda3aec9687166f9e96b9a2ef8ff` |
| 9 | Q06 | [qft_n4.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/qft_n4/qft_n4.qasm) | `62c6c8c7ddd95ac2b5367420b9925dbf82d6fb45725f089f01619a639621ad60` |
| 10 | Q07 | [grover_n2.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/grover_n2/grover_n2.qasm) | `afd134759fa0eefb9f84a88d3e9f156cd54e83b10177d02c33bb6f519c08b813` |
| 11 | Q08 | [hs4_n4.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/hs4_n4/hs4_n4.qasm) | `f362ca9ffd7f045f517dfe4d67350794ac998f4eb427586a804eed9379340f63` |
| 12 | Q09 | [wstate_n3.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/wstate_n3/wstate_n3.qasm) | `9077432a88fea0f3da2c3b24558333c1a329261b20836ba82b253418d8c7b0dd` |
| 13 | interleaved | [ipea_n2.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/ipea_n2/ipea_n2.qasm) | `78a11d6fadec00a0a119d9e40641124a40fd8b4eebacfb36e81ed525775e4ee8` |
| 14 | interleaved | [qaoa_n3.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/qaoa_n3/qaoa_n3.qasm) | `4dc17a12b187cc3cf02962cf023a36de4cc48ed3923343ab9ef84e3daf89f5c7` |
| 15 | Q10 | [adder_n4.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/adder_n4/adder_n4.qasm) | `30f0be9eb50d37ab2de7c87676e32ff7c66bc67eff32dfeafa0cf69951d92438` |
| 16 | Q11 | [toffoli_n3.qasm](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/small/toffoli_n3/toffoli_n3.qasm) | `3cd72f83491b25a3c7c94fa826f85fe13f1af28079268b2c34e144299380968f` |

Ordered [examples.json](examples.json) SHA-256 `0a8dd90a5dfa616f8afb35e6333f41bf928b65bc875a4e22ab71cd7b14241de8`. Sampling from one public benchmark introduces dependence and training exposure risk. No repository-level generalization or historical error claim follows. The source files provide circuits. Noise assumptions are imposed by the Phase XII protocol.

## [LICENSE](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/LICENSE)

SHA-256 `3ba843379e9d16d4cc80e971f530c20053afbbb8da94de3c5e945d3212d91cd3`

```text
QASMBench Benchmark Suite:
A low-level OpenQASM benchmark suite for NISQ evaluation and simulation.

06/04/2020 by Ang Li from High-Performance-Computing Group,
ACMD, PCSD, Pacific Northwest National Laboratory (PNNL),
Richland, WA, 99354, USA.


Copyright © 2020, Battelle Memorial Institute

1.Battelle Memorial Institute (hereinafter Battelle) hereby grants permission 
to any person or entity lawfully obtaining a copy of this software and associated
documentation files (hereinafter “the Software”) to redistribute and use the 
Software in source and binary forms, with or without modification.  Such person 
or entity may use, copy, modify, merge, publish, distribute, sublicense, and/or 
sell copies of the Software, and may permit others to do so, subject to the 
following conditions:

- Redistributions of source code must retain the above copyright notice, this list 
of conditions and the following disclaimers. 

- Redistributions in binary form must reproduce the above copyright notice, this list 
of conditions and the following disclaimer in the documentation and/or other materials 
provided with the distribution. 

- Other than as used herein, neither the name Battelle Memorial Institute or Battelle 
may be used in any form whatsoever without the express written consent of Battelle.  

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY 
EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES 
OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT 
SHALL BATTELLE OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, 
EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF 
SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION)
HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, 
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS 
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

```

## [NOTICE](https://github.com/pnnl/QASMBench/blob/357b942396d5c2b7cbc1c229c585a6ef5ccaebac/NOTICE)

SHA-256 `ea24d219a4d59c01a8b3a27a4d92ed3ffcdcccbc8aae7096e54bd4721cd1be7b`

```text
This material was prepared as an account of work sponsored by an agency of the United 
States Government. Neither the United States Government nor the United States Department
of Energy, nor Battelle, nor any of their employees, nor any jurisdiction or organization
that has cooperated in the development of these materials, makes any warranty, express or
implied, or assumes any legal liability or responsibility for the accuracy, completeness,
or usefulness or any information, apparatus, product, software, or process disclosed, or 
represents that its use would not infringe privately owned rights.

Reference herein to any specific commercial product, process, or service by trade name, 
trademark, manufacturer, or otherwise does not necessarily constitute or imply its 
endorsement, recommendation, or favoring by the United States Government or any agency 
thereof, or Battelle Memorial Institute. The views and opinions of authors expressed 
herein do not necessarily state or reflect those of the United States Government or 
any agency thereof.



                    PACIFIC NORTHWEST NATIONAL LABORATORY
                         operated by BATTELLE for the
                      UNITED STATES DEPARTMENT OF ENERGY
                       under Contract DE-AC05-76RL01830

```
