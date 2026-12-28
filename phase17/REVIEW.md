# Cohort I · manual reference review

I read the selected texts only after the prediction seal c1ad249be75625e19afc9dca2603710a38d04a17. I had no access to the predictions during this review and did not open histories or execute third-party source. I also automated selection. This is an internal review with visibility into the study design. The object of analysis is the archived file. Imported implementations, package versions and other repository files remain outside this reference.

## Eligibility

Eight queries returned 480 ranked hits including repeats. Exhaustion yielded nine GHZ and six Bell positions with distinct owners. No backfill. The lexical screen missed several exclusions. Omit I06 due to possible vendoring under an environment examples path, I07 conservatively due to the surrounding commitment application and I12 and I15 due to communication protocols. Keep the 15 positions in the sealed denominator. The [manifest](SOURCES.md) preserves the 11 retained texts' original identifiers, pinned source and MIT notices. I10's notice names only the year. I14 reads a backend URL from the environment, with no supplied credential. No backend was contacted.

## Algebra and scope

For a fresh register, H on site zero gives equal amplitudes for the two values of that bit. A chain of CX gates with each next fresh target initialized at zero copies that value on each branch. The final state has real positive equal amplitudes at the two constant words. At width two this is Φ+. Direct Z readout preserves those probabilities. This argument assumes integer width at least two for entanglement, ideal gates and the stated wire maps. Equal populations do not imply coherence.

| ID | Relevant lines | Reference finding |
|---|---|---|
| I01 | 1–3, 20–23, 48–61, 81–83, 103–109 | Invalid as a Python file. Embedded GHZ gate list is correct. The measure method is classical. No quantum readout precedes the request for counts. Keep as an unsupported workflow. |
| I02 | 21–30, 56–85 | Correct measured GHZ for positive widths with the one-site limit plus. Separate folding defect below. |
| I03 | 5–10, 19–20, 33–50 | Correct three-site state. The measurement circuit receives the preparation in front, with identity wire map. The statevector and counts concern distinct stages. |
| I04 | 4–6, 31–40, 47–64 | Correct GHZ throughout the stated width loop. The estimator of the two constant-word probabilities matches its label. Its agreement with the separate device analysis depends on the imported model. |
| I05 | 4–27 | Correct three-site preparation with explicit wire map. The two translation routes to an external runtime need independent equivalence tests. |
| I08 | 11–15, 90–113 | Correct GHZ for each of five widths. Repeating CZ an odd number of times preserves its ideal action. Statistical caveat below. |
| I09 | 7–41 | Both builders agree before measurement, one returns an unmeasured circuit. Caching returns a mutable object, making reuse dependent on caller edits. No such edit occurs here. |
| I10 | 17–36, 52–109, 116–133 | Correct H-stage ket in the stated wire order. Separate fresh preparations support exact state inspection and sampling. The sampled register agrees with the named readout. |
| I11 | 9–18 | Correct Bell preparation. The support assertion is valid in the ideal simulator. A constant-zero device would also satisfy that assertion. |
| I13 | 12–31, 45–50 | Correct Bell preparation, identity measurement mapping and forwarded counts under the ideal simulator assumption. No claim about fixed empirical frequencies. |
| I14 | 10–15, 20–42, 58–59 | Correct Bell preparation on the named register. Simulated and physical execution depend on the environment. No quantitative hardware law is stated. |

## Separate review findings

**I02.** The repetition routine at lines 70–77 claims k copies. Each iteration composes the current circuit with itself. Starting from one copy this yields 2^(k−1) for positive k, hence four at k = 3. For a one-layer, two-wire circuit with zero rotation angles the ideal operator is CX. Its cube flips the target on control one, its fourth power is identity. The actual layered path starts from zeros and uses only diagonal rotations and CX. Under ideal evolution it always measures all zeros. That path conceals the operator discrepancy. Repeating a fixed base circuit k times would repair the literal count. Unitary-preserving noise amplification for general circuits is a separate requirement. The GHZ generator is not called by this folding path. This manual finding earns no prospective GHZ repair credit.

**I08.** The three extrapolation coefficients sum to one and annihilate the first and second powers of 1, 3 and 5. Their squared norm is 334/64. It describes variance inflation relative to one unweighted estimate only for independent equal-variance inputs, or under a matching covariance identity. With independent Bernoulli shots and success rates pᵢ the variance is the sum of wᵢ² pᵢ(1−pᵢ)/8000. Equal shot counts do not enforce equal variances. Common sampler seeds warrant a covariance check. No assertion about actual correlations follows from these lines alone.

**Conclusion.** I found no false GHZ or Bell preparation in the retained builders. Incomplete paths and imported components prevent a blanket workflow certificate. An apparent absence of target defects leaves sensitivity to such defects unestimated.
