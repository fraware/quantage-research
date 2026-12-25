# Paired expert intake

This is a prospective data contract with synthetic tests. No external qualification, first exposure, human savings or independent supervision is established.

Before opening any cases, the custodian freezes a JSON object with three fields.

- `protocol` is the SHA-256 of the protocol including instructions, access, budgets, time accounting, randomization and stopping rules.
- `cases` maps each fixed ID to a unique case package SHA-256, identical for both arms. Include the exact input and candidate and commitments to sealed reference materials. Keep hidden contents separately.
- `roles` maps each of `custodian contract candidate reference judge baseline assisted` to a distinct canonical person ID. The last two are separate expert reviewers. This version supports one person per role.

Use lowercase hex digests and lowercase ASCII IDs. Store `freeze(manifest)` outside the evaluation system before exposure. Custodians must authenticate people, audit independent first exposure and expertise balance, verify actual bytes against commitments and reject duplicate JSON keys before parsing. The code only checks declared IDs and hashes. Use opaque IDs for blind judging. Only the custodian joins arm assignments after decisions are sealed.

Call `score(manifest, external_digest, truths, reviews, posts)` with three lists of dictionaries. Every row includes `case package actor` matching the frozen roster and package. Additional fields by feed are

- Initial judge labels use `truth` in `correct incorrect ambiguous`.
- Expert reviews use `arm` in `baseline assisted`, `decision` in `flag clear abstain`, `repair` (SHA-256 of the submitted replacement or null, permitted only on flag), `human_ms` and `cpu_ms` (nonnegative integers or null). Include allocated setup, investigation, unsuccessful attempts, repair and validation under the same protocol. CPU excludes human time.
- Independent judge labels of submitted replacements use `arm repair truth` after the custodian restores blinded links.

Both arms retain every frozen ID. Missing reviews and times remain missing. Report observed sums with missing counts. A false alarm flags an initially correct candidate. A miss clears an incorrect one. Abstentions, absent reviews and ambiguous truth receive no detection credit. A clear delivers the original. A flag delivers only a submitted replacement with a recorded final label. A regression changes correct to incorrect. Preservation requires a delivered correct output on an initially correct case. Counts can overlap. Use the ledger for paired comparisons and report coverage over N alongside any conditional rates. No significance tests or causal conclusions are supplied.

Run `python -m unittest phase3.test_custody` from the repository root.
