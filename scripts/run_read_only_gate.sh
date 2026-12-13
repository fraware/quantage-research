#!/usr/bin/env bash
# Run the review-only Codex campaign with explicit administrative spending consent.
# The spending gate below is not a hard API billing limit: configure provider limits separately.
set -euo pipefail
umask 077

fail() { printf 'error: %s\n' "$*" >&2; exit 2; }
command -v git >/dev/null 2>&1 || fail 'git is required'
command -v python3 >/dev/null 2>&1 || fail 'python3 is required'
command -v codex >/dev/null 2>&1 || fail 'Codex CLI is required'

root="$(git rev-parse --show-toplevel 2>/dev/null)" || fail 'not a Git worktree'
[[ -f "$root/AGENTS.md" && -f "$root/research/state.md" ]] || fail 'not the QuantAge research checkout'
[[ -f "$root/campaigns/00-read-only-gate.md" ]] || fail 'missing campaign prompt'
[[ -z "$(git -C "$root" status --porcelain)" ]] || fail 'commit or stash changes before running the gate'

# Policies must be explicitly changed and approved before running billed agents.
# QUANTAGE_CONFIRM_PAID_RUN is an extra acknowledgement, not a billing ceiling.
python3 - "$root/config/policy.json" <<'PY' || fail 'external spending is not authorized by the repository policy'
import json
import sys

with open(sys.argv[1], encoding='utf-8') as file:
    policy = json.load(file)
amount = policy.get('external_spend_eur', 0)
if type(amount) not in (int, float) or not 0 < amount < float('inf'):
    raise SystemExit(1)
PY
[[ "${QUANTAGE_CONFIRM_PAID_RUN:-}" == 'yes' ]] || fail 'set QUANTAGE_CONFIRM_PAID_RUN=yes after approving the actual API budget'

# A campaign that names unavailable specialists would spend tokens on a false setup.
for role_file in \
    .codex/config.toml \
    .codex/agents/prior-art.toml \
    .codex/agents/physics.toml \
    .codex/agents/formal.toml \
    .codex/agents/evaluation.toml; do
    [[ -f "$root/$role_file" ]] || fail "missing Codex agent configuration: $role_file"
done

stamp="$(date -u +%Y%m%dT%H%M%SZ)"
base="$(git -C "$root" rev-parse --short=12 HEAD)"
out="$root/.research-harness/output/${stamp}-${base}-$$"
mkdir -p "$out"
{
    printf 'base_commit=%s\n' "$(git -C "$root" rev-parse HEAD)"
    printf 'codex_version=%s\n' "$(codex --version)"
    printf 'sandbox=read-only\n'
    printf 'campaign=campaigns/00-read-only-gate.md\n'
    printf 'model=%s\n' "${QUANTAGE_MODEL:-inherited-from-codex}"
} > "$out/metadata.txt"

args=(exec --sandbox read-only --json --output-last-message "$out/report.md")
if [[ -n "${QUANTAGE_MODEL:-}" ]]; then
    args+=(--model "$QUANTAGE_MODEL")
fi
args+=(-)
set +e
(cd "$root" && codex "${args[@]}" < campaigns/00-read-only-gate.md) \
    > "$out/events.jsonl" 2> "$out/stderr.log"
code=$?
set -e
printf '%s\n' "$code" > "$out/exit-code.txt"
if [[ "$code" -ne 0 ]]; then
    printf 'codex_error\n' > "$out/run-status.txt"
    printf 'Codex failed (exit %d); see %s\n' "$code" "$out" >&2
    exit "$code"
fi
if [[ ! -s "$out/report.md" ]]; then
    printf 'missing_final_report\n' > "$out/run-status.txt"
    fail "Codex produced no final report; see $out"
fi
printf 'complete\n' > "$out/run-status.txt"
printf 'Report: %s/report.md\n' "$out"
printf 'This report is agent-generated and still needs scientific review.\n'
