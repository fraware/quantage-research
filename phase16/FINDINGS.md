# Distinguishing a local repair from a scientific repair

## H05, before inspection

The [builder](https://github.com/zdh369/TopoNeuroQuantumClassicalHybrid/blob/81b5a8be98a578d0fcd9aa67933d087590c40a62/example_time_dilation.py#L37-L58) explicitly promises entanglement. Consider the premeasurement register with n ≥ 2. Each fresh plus target is invariant under X, even with coherent control. H then sends it to zero. The initial plus on site zero survives and every other site ends at zero. Three linked alerts describe the same error.

The [sealed insertion](H05-sealed.patch) applies H on wire 1 before the loop. The first CX and H produce (00 + 01 + 10 − 11)/2 on sites 0 and 1 in ket shorthand. Every remaining target still resets to zero. This meets the frozen nonproduct predicate. At width three the one-site purities move from (1,1,1) to (½,½,1). The insertion presumes width ≥ 2. Never apply it to a one-wire instance.

## H05, after inspection

The [register edit](H05-register.patch) replaces CX by CZ in the loop. On each branch the fresh target becomes plus or minus. H copies the control bit into that target. Induction yields positive GHZ at every width ≥ 2. [Fanout.lean](../formal/Fanout.lean) checks the conditional amplitude recurrence for the original and register edit. The interpretation of the gates and source mapping is external. [Qiskit replay](native.py) reconstructs all three circuits for widths 2–12. Both patches are alternatives against the pinned source. Neither defines the intended degree of entanglement, validates downstream timing or establishes author acceptance. The default CLI path is different.

## H06, review only

The [experiment](https://github.com/qubitpage/QuBIOS/blob/776d7f9fdcc027997f99d9ad345d6f400629361b/hardware/colab/exp9.py#L1-L22) prompted a separate check. Let p be total probability on the two constant words, r the absolute global X parity and c twice the absolute real part of endpoint coherence. The larger fidelity with GHZ plus or minus is (p+c)/2. Each complementary pair contributes at most its diagonal mass to parity by positivity of its two-by-two principal minor. Hence

    max(0,r+p−1) ≤ c ≤ min(p,r+1−p).

Every point is attainable for n ≥ 2. Allocate equal diagonal halves of mass p to the endpoint block and mass 1−p to one other complementary block. Use off-diagonals c/2 and (r−c)/2, respectively. Both blocks are positive and total parity is r.

The proxy (p+r)/2 scores a product of plus states at 1/2 + 2^(−n). Across any bipartition a balanced cat has largest squared Schmidt coefficient 1/2. Convexity bounds biseparable fidelity by 1/2. With c ≤ p and r ≤ c+1−p this bounds the proxy by 3/4 for biseparable states, attained by two independent balanced cats on disjoint nonempty groups. A one-site cat means plus. The old threshold of 1/2 is unsafe.

Use p+(r−1)/2 as a conservative lower bound. For fixed independent ideal Z and X shots [witness.py](witness.py) subtracts sqrt(2(1/Nz+1/Nx)) and clips at zero. Each signed estimator has sum of squared sample ranges 1/Nz+1/Nx. Hoeffding plus a union over two signs bounds undercoverage by 2 exp(−4). Certify only above 1/2. The replay checks 3,362 interval endpoints and illustrative histograms. No measurement noise correction is assumed. See [Tóth and Gühne](https://arxiv.org/abs/quant-ph/0405165) for prior two-setting witnesses. No novelty claim.
