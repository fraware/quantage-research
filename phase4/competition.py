"""Bind matched caps to the external protocol digest and retain failed trials."""
from hashlib import sha256
import json

from phase3.custody import score


def commitment(protocol, caps):
    """Protocol bytes must include frozen system identities and accounting rules."""
    if type(protocol) is not bytes or not protocol:
        raise ValueError("missing protocol")
    if type(caps) is not dict or set(caps) != {"human_ms", "cpu_ms", "calls"} or any(
            type(x) is not int or x < 0 for x in caps.values()):
        raise ValueError("expected three nonnegative integer caps")
    body = dict(protocol_sha256=sha256(protocol).hexdigest(), per_case=caps)
    return sha256(json.dumps(body, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def evaluate(manifest, digest, protocol, caps, truths, reviews, posts):
    """Return descriptive results plus disqualifiers. No authenticity inference."""
    if commitment(protocol, caps) != manifest["protocol"]:
        raise ValueError("budget or protocol changed")
    stripped = [{k: v for k, v in row.items() if k != "calls"} for row in reviews]
    result = score(manifest, digest, truths, stripped, posts)
    failures = []
    calls = {}
    for row in reviews:
        key = (row["case"], row["arm"])
        calls[key] = row.get("calls")
        for field, cap in caps.items():
            value = row.get(field)
            if type(value) is not int or not 0 <= value <= cap:
                failures.append([*key, field])
    for row in result["ledger"]:
        key = (row["case"], row["arm"])
        row["calls"] = calls.get(key)
        for field in ("truth", "decision"):
            if row[field] is None:
                failures.append([*key, field])
        if row["repair"] and row["final"] is None:
            failures.append([*key, "post"])
    result["violations"] = sorted(failures)
    result["complete_within_caps"] = not failures
    return result
