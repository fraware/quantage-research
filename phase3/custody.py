"""Descriptive paired intake for future expert evaluation. No identity authentication."""
from hashlib import sha256
import json
import re


ARMS = ("baseline", "assisted")
ROLES = ("custodian", "contract", "candidate", "reference", "judge", *ARMS)
TRUTHS = ("correct", "incorrect", "ambiguous")


def _fields(row, keys):
    if type(row) is not dict or set(row) != set(keys):
        raise ValueError(f"expected exactly {keys}")


def _identifier(value):
    if type(value) is not str or not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,95}", value):
        raise ValueError("use canonical lowercase ASCII identifiers")
    return value


def _digest(value):
    if type(value) is not str or not re.fullmatch(r"[a-f0-9]{64}", value):
        raise ValueError("invalid SHA-256")
    return value


def freeze(manifest):
    """Return a commitment to the roster, protocol hash and case package hashes."""
    _fields(manifest, ("roles", "cases", "protocol"))
    _digest(manifest["protocol"])
    roles = manifest["roles"]
    _fields(roles, ROLES)
    if len({_identifier(person) for person in roles.values()}) != len(ROLES):
        raise ValueError("roles must have disjoint identity IDs")
    cases = manifest["cases"]
    if type(cases) is not dict or not cases:
        raise ValueError("expected nonempty frozen cases")
    for case, package in cases.items():
        _identifier(case)
        _digest(package)
    if len(set(cases.values())) != len(cases):
        raise ValueError("duplicate case package")
    return sha256(json.dumps(manifest, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def _index(rows, manifest, mode):
    """Validate independent feeds. Missing rows remain absent until the outer join."""
    if type(rows) is not list:
        raise ValueError("expected row list")
    result = {}
    fields = {
        "truth": ("truth",),
        "review": ("arm", "decision", "repair", "human_ms", "cpu_ms"),
        "post": ("arm", "repair", "truth"),
    }
    for row in rows:
        _fields(row, ("case", "package", "actor", *fields[mode]))
        case = _identifier(row["case"])
        if case not in manifest["cases"] or _digest(row["package"]) != manifest["cases"][case]:
            raise ValueError("case or package mismatch")
        arm = row.get("arm")
        if mode != "truth" and arm not in ARMS:
            raise ValueError("unknown arm")
        role = arm if mode == "review" else "judge"
        if row["actor"] != manifest["roles"][role]:
            raise ValueError("unauthorized actor ID")
        key = (case, arm)
        if key in result:
            raise ValueError("duplicate observation")
        if mode != "review" and row["truth"] not in TRUTHS:
            raise ValueError("invalid truth")
        if mode == "post" or row.get("repair") is not None:
            _digest(row["repair"])
        if mode == "review":
            if row["decision"] not in ("flag", "clear", "abstain"):
                raise ValueError("invalid decision")
            if row["repair"] is not None and row["decision"] != "flag":
                raise ValueError("only flagged cases can submit repairs")
            for name in ("human_ms", "cpu_ms"):
                value = row[name]
                if value is not None and (type(value) is not int or value < 0):
                    raise ValueError("expected nonnegative integer milliseconds or null")
        result[key] = row
    return result


def _totals(n):
    return dict(n=n, reviewed=0, missing_reviews=0, abstained=0, clear=0, flagged=0,
                correct=0, incorrect=0, ambiguous=0, missing_truth=0,
                false_alarms=0, missed_issues=0, detected_issues=0,
                repairs=0, missing_post=0, ambiguous_post=0, repair_regressions=0,
                corrected=0, preserved_correct=0, remaining_incorrect=0,
                human_ms_observed=0, human_ms_missing=0, cpu_ms_observed=0, cpu_ms_missing=0)


def score(manifest, expected_sha256, truths, reviews, posts):
    """Aggregate observed decisions and adjudicated transitions over all frozen IDs."""
    if freeze(manifest) != _digest(expected_sha256):
        raise ValueError("frozen manifest changed")
    before = _index(truths, manifest, "truth")
    decisions = _index(reviews, manifest, "review")
    after = _index(posts, manifest, "post")
    for key, row in after.items():
        if key not in decisions or row["repair"] != decisions[key]["repair"]:
            raise ValueError("unmatched repair adjudication")
    n = len(manifest["cases"])
    totals = {arm: _totals(n) for arm in ARMS}
    ledger = []
    paired = 0
    for case in sorted(manifest["cases"]):
        truth = before.get((case, None), {}).get("truth")
        paired += all((case, arm) in decisions for arm in ARMS)
        for arm, t in totals.items():
            key = (case, arm)
            row = decisions.get(key, {})
            decision = row.get("decision")
            t[truth or "missing_truth"] += 1
            for name in ("human_ms", "cpu_ms"):
                if row.get(name) is None:
                    t[name + "_missing"] += 1
                else:
                    t[name + "_observed"] += row[name]
            final = None
            if decision is None:
                t["missing_reviews"] += 1
            else:
                t["reviewed"] += 1
                t[{"clear": "clear", "flag": "flagged", "abstain": "abstained"}[decision]] += 1
                t["false_alarms"] += truth == "correct" and decision == "flag"
                t["missed_issues"] += truth == "incorrect" and decision == "clear"
                t["detected_issues"] += truth == "incorrect" and decision == "flag"
                if row["repair"] is not None:
                    t["repairs"] += 1
                    final = after.get(key, {}).get("truth")
                    t["missing_post"] += final is None
                    t["ambiguous_post"] += final == "ambiguous"
                elif decision == "clear":
                    final = truth
                t["preserved_correct"] += truth == final == "correct"
                t["repair_regressions"] += truth == "correct" and final == "incorrect"
                t["corrected"] += truth == "incorrect" and final == "correct"
                t["remaining_incorrect"] += truth == final == "incorrect"
            ledger.append(dict(case=case, arm=arm, truth=truth, decision=decision, final=final,
                               repair=row.get("repair"), human_ms=row.get("human_ms"),
                               cpu_ms=row.get("cpu_ms")))
    return dict(manifest_sha256=expected_sha256, n=n, paired_reviews=paired,
                arms=totals, ledger=ledger)
