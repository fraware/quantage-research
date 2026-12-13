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
wall_limit="$(
python3 - "$root/config/policy.json" "${QUANTAGE_MAX_WALL_SECONDS:-}" <<'PY'
import json
import sys

with open(sys.argv[1], encoding='utf-8') as file:
    policy = json.load(file)
amount = policy.get('external_spend_eur', 0)
if type(amount) not in (int, float) or not 0 < amount < float('inf'):
    raise SystemExit(1)
if policy.get('qpu_submission_enabled') is not False:
    raise SystemExit(1)
maximum = policy.get('seconds_per_cycle')
if type(maximum) is not int or not 1 <= maximum <= 7200:
    raise SystemExit(1)
requested = sys.argv[2]
if requested:
    if not requested.isascii() or not requested.isdecimal():
        raise SystemExit(1)
    maximum = min(maximum, int(requested))
    if maximum < 1:
        raise SystemExit(1)
print(maximum)
PY
)" || fail 'spending, QPU policy, or wall-time limit does not authorize this run'
[[ "${QUANTAGE_CONFIRM_PAID_RUN:-}" == 'yes' ]] || fail 'set QUANTAGE_CONFIRM_PAID_RUN=yes after approving the actual API budget'
[[ -n "${QUANTAGE_MODEL:-}" ]] || fail 'set QUANTAGE_MODEL explicitly to record the inference model used'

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
    printf 'wall_limit_seconds=%s\n' "$wall_limit"
    printf 'campaign=campaigns/00-read-only-gate.md\n'
    printf 'model=%s\n' "$QUANTAGE_MODEL"
} > "$out/metadata.txt"

args=(exec --strict-config --sandbox read-only --json --output-last-message "$out/report.md"
    --model "$QUANTAGE_MODEL" -)
set +e
(cd "$root" && python3 -B -m scripts.limit_agent_runtime \
    "$wall_limit" "$out/events.jsonl" "$out/stderr.log" \
    "$root/campaigns/00-read-only-gate.md" -- codex "${args[@]}")
code=$?
set -e
printf '%s\n' "$code" > "$out/exit-code.txt"
if [[ "$code" -ne 0 ]]; then
    if [[ "$code" -eq 124 ]]; then
        printf 'timeout\n' > "$out/run-status.txt"
    else
        printf 'codex_error\n' > "$out/run-status.txt"
    fi
    printf 'Codex failed or timed out (exit %d); see %s\n' "$code" "$out" >&2
    exit "$code"
fi
if [[ ! -s "$out/report.md" ]]; then
    printf 'missing_final_report\n' > "$out/run-status.txt"
    fail "Codex produced no final report; see $out"
fi
printf 'complete\n' > "$out/run-status.txt"
printf 'Report: %s/report.md\n' "$out"
printf 'This report is agent-generated and still needs scientific review.\n'
