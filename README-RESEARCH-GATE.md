# Read-only research-gate campaign

This campaign implements the first read-only part of [upstream issue #2](https://github.com/karimelhoudaigui/quantage-research/issues/2). It assumes that the project-scoped Codex roles from PR #3 have been merged. It does not run new LLM benchmarks, modify research results, or exercise quantum hardware.

Run from a clean checkout after installing Codex CLI and configuring your own account credentials. The repository currently has `external_spend_eur: 0`. Before any API-billed run, obtain explicit authorization and update that value in a separate reviewed policy change. Configure billing limits externally; this launcher cannot enforce a hard upper bound on provider charges.

After authorization:

```bash
QUANTAGE_CONFIRM_PAID_RUN=yes bash scripts/run_read_only_gate.sh
```

`QUANTAGE_MODEL` may select a model available in the configured Codex account. Absent that variable, Codex's selected model is inherited.

The run creates `.research-harness/output/<timestamp>-<sha>-<pid>/` with a metadata file, full event stream, stderr, an exit status and the final report. All output is Git-ignored and created with restrictive local permissions. Review it for secrets and sensitive material before sharing it. Read-only sandboxing prevents filesystem edits by the agent but is **not** a confidentiality boundary; sensitive or prospective held-out answers should not be present in its workspace. Separate agent contexts do not constitute an independent human scientific referee.

The outcome of this gate is a ranked, evidence-grounded first implementation PR, not a claim that an agent workflow or quantum experiment succeeded.
