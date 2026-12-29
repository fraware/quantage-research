# Phase XV · Can the analyzer choose the right state to test?

28 December 2026 · P15-01 · base 40245502b1f26332c649a0e3950e5fd1494895be

**No prospective scientific contradiction was confirmed.** The most consequential manual finding changes the ideal expectation of a specified three-qubit observable from four to zero. The frozen engine missed it. The follow-up checker recovered it after review and then produced a false alarm in another program. Scientific progress here is strongest on diagnosis, optimal testing and calibration. Autonomous discovery remains unestablished.

## Three distinct tests

| Registration | Freeze and seal | Result |
|---|---|---|
| [D primary](protocol.md) | 9d48297a → 9ec4e6df | 2/10 files with reconstructed laws, D01 and D07. Both agree with manual analysis. No angle probe or explicit contradiction. Both XIV baselines silent. |
| [E secondary](followup.md) | 2e9eaf41 → 5d2cdfea | 0/10 files with a recovered angle response. Original XV also abstained throughout. E06 had a syntax error known at assembly. It remains unchanged in the denominator. The batch wrapper maps parse errors to abstentions. |
| [F exploratory](contracts.md) | b8f3bb4e → 04933028 | 8 traces in 7/12 files. 27 compatible links, 2 review links, 2 conflict links. Both conflicts concern F01 line 11 and are false at the intended stage. Five files have no trace. |

[Primary predictions](predictions.json) · [secondary](second.json) · [exploratory](third.json). Distinct tasks and changing selection criteria preclude pooling, direct accuracy comparisons or superiority claims. Compatible links include irrelevant associations across functions. They are raw outputs, not certifications. F contains no clear positive by manual review, so it cannot estimate sensitivity. D05–06 share lineage. E09–10 appear closely related. Distinct repositories do not establish independent tasks.

All three collections were internal. A separate curator selected public sources after the respective freezes, then assessed each cohort after its predictions were sealed, blind to the predictions. The curator saw code during selection. The same team selected and adjudicated sources. The integrator independently re-fetched all 32 sources and notices at their pinned revisions. No third-party program was executed, no expert or external custodian was enrolled, and no experimental outcomes are attributed to authors. [D](../../phase15/REVIEW.md) · [E](../../phase15/SECOND_REVIEW.md) · [F](../../phase15/THIRD_REVIEW.md).

## Diagnosis and proposed repair

E09 places H and P on site 1. Its repeated CX(0,1) leaves both target wires outside the intended fanout. Ideal computational outcomes are 000 and 010 in equal proportions, against 000 and 111 for the intended phase cat. The phase convention is a common normalization on both ket terms. Squared overlap is 1/4. The specified Mermin observable has ideal expectation zero instead of four. E10 is a correct related control. In E08 the described entangling layer permutes an already uniform superposition. Subsequent local rotations preserve separability. This refutes the entanglement wording, not the broader multiple-output objective.

[Repair enumeration](../../phase15/repair.json) under a fixed H, P, CX, CX skeleton found four minimum repairs changing two calls. One uses CX(1,0) followed by CX(1,2). An ideal local test with feed-forward has 1/4 false acceptance for the faulty circuit at perfect target acceptance, against 1/2 for the best fixed Cartesian product basis. The [derivation](../../phase15/METHOD.md) extends to n≥2 and matches the unrestricted one-sided optimum. This concerns two known states. No upstream change or hardware implementation.

Post-review refitting gives six D laws, including all four Z-invisible D10 rotations. E09 and E10 are separated by a preparation checker developed with their answers known. In F01 the Bell state exists before encoding and is absent after decoding. The checker used the wrong checkpoint. A later [comment-delimited diagnostic](../../phase15/stage.json) retracts both alerts and preserves E09. It remains a heuristic. F03 computes even support, which leaves general Bell overlap unidentified.

## Calibration

[Joint readout](../../phase15/PHYSICAL.md) supplies a one-reference design with explicit leakage assumptions and a separate 256-input procedure that projects onto the vacuum event. Both allow within-shot dependence. The first design has an exact population separation in maximum-coordinate distance in the stated regime. At a=.80 and b=.10, drift ≥.01676 permits identical observations under the scalar envelopes. At zero drift the [integer Bernstein design](../../phase15/design.json) uses 26,994 science and 11,699 reference shots versus 44,230 total by the specified Hoeffding rule. These are sufficient budgets under fixed independent sampling. The integer optimum applies to the bound only. No measured joint calibration or drift certificate was available. Phase XIV pulse incompatibilities remain. No QPU, paid calls or C23.

## Verification and next decision

Python 3.12. Run the following in the repository root in separate numeric and Qiskit environments using the [workflow](../../.github/workflows/phase11.yml). The numeric environment installs Pulser 1.9.0 and QuTiP 5.3.1, the native reconstruction uses Qiskit 2.2.3 and Aer 0.17.2. CI records resolved packages. No random seeds enter the new replay. The scripts use static analysis, deterministic grids, exact rationals, linear programming and dense state vectors.

    bash phase15/replay.sh /tmp/phase15-check
    python -m phase15.native
    python scripts/check.py

The replay compares frozen hashes and JSON outputs, exercises positive and negative controls and checks margins independently by linear programming. Native reconstruction checks extracted traces, shifted Fourier grids, proposed Pauli witnesses, gate rewiring and state purities. It cannot certify extraction. [Lean](../../formal/JointReadout.lean) checks three scaled algebraic reductions. Statistical coverage, the source-to-trace relation and physical reachability remain outside Lean.

Next bind each scientific statement to a register and execution checkpoint before comparing states. Use the [24-case custody protocol](../../phase15/CUSTODY.md) only after an independent party accepts custody, commits the references and enrolls qualified investigators. This is a prospective protocol. There are no human timing, cost, repair or superiority results. All three cohorts are spent.
