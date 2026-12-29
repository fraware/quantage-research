"""Offline adjudication of a prospective paired pilot. See CUSTODY.md.

No candidate code, references or patches are executed. Digests bind supplied
files to prior receipts. External identity and chronology are human checks.
"""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
from statistics import median

ARMS = ("a", "b")
LABELS = ("contradiction", "correct", "ambiguous")
CAP_MS = 1_800_000


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def fields(obj, names):
    require(type(obj) is dict and obj.keys() == set(names.split()), "schema mismatch")


def digest(value):
    require(type(value) is str and re.fullmatch("[0-9a-f]{64}", value), "bad digest")


def read_bound(raw, expected):
    digest(expected)
    require(sha256(raw).hexdigest() == expected, "receipt mismatch")
    return json.loads(raw.decode("utf8"), object_pairs_hook=unique)


def score(key, a, b, review):
    """Report counts, preserving all denominators and missing interventions."""
    fields(key, "nonce system_arm freeze cases")
    digest(key["nonce"])
    digest(key["freeze"])
    require(key["system_arm"] in ARMS, "missing arm assignment")
    cases = key["cases"]
    require(type(cases) is dict and len(cases) == 24, "expected 24 cases")
    for case, truth in cases.items():
        require(re.fullmatch("[0-9a-f]{32}", case), "expected opaque identifier")
        fields(truth, "packet reference label")
        for field in ("packet", "reference"):
            digest(truth[field])
        require(truth["label"] in LABELS, "unknown reference label")
    require(len({t["packet"] for t in cases.values()}) == 24, "duplicate packet")
    require(Counter(t["label"] for t in cases.values()) == dict.fromkeys(LABELS, 8),
            "stratum imbalance")
    require(all(type(rows) is dict and rows.keys() == cases.keys() for rows in (a,b,review)),
            "incomplete pairing")
    scores = {}
    positives = {}
    for arm, rows in zip(ARMS, (a,b), strict=True):
        role = "system" if arm == key["system_arm"] else "expert"
        counts = dict.fromkeys(("abstentions", "claims", "verified", "false_on_correct",
                                "claims_on_ambiguous", "unsupported_claims", "correct_preserved",
                                "ambiguity_supported", "patches", "repaired", "regressions",
                                "wall_ms", "cpu_ms"), 0)
        positives[role] = set()
        for case, row in rows.items():
            label = cases[case]["label"]
            fields(row, "packet decision answer patch wall_ms cpu_ms")
            require(row["packet"] == cases[case]["packet"], "candidate substitution")
            digest(row["answer"])
            choice = row["decision"]
            require(choice in (*LABELS, "abstain"), "unknown decision")
            for clock in ("wall_ms", "cpu_ms"):
                value = row[clock]
                require(type(value) is int and 0 <= value <= CAP_MS, "invalid budget")
                counts[clock] += value
            require(row["wall_ms"] > 0, "missing elapsed time")
            fields(review[case], "a b")
            verdict = review[case][arm]
            fields(verdict, "answer evidence supported repair")
            require(verdict["answer"] == row["answer"], "unmatched adjudication")
            digest(verdict["evidence"])
            ok = verdict["supported"]
            require(type(ok) is bool and (not ok or choice == label), "incoherent credit")
            repair = verdict["repair"]
            if row["patch"] is None:
                require(repair == "none", "phantom repair")
            else:
                digest(row["patch"])
                require(choice == "contradiction" and repair in ("pass","fail","regression"),
                        "unscored or ineligible patch")
                require(repair != "pass" or ok, "repair credit without verified diagnosis")
                counts["patches"] += 1
            if ok and label == "contradiction":
                positives[role].add(case)
            counts["abstentions"] += choice == "abstain"
            counts["claims"] += choice == "contradiction"
            counts["false_on_correct"] += choice == "contradiction" and label == "correct"
            counts["claims_on_ambiguous"] += choice == "contradiction" and label == "ambiguous"
            counts["unsupported_claims"] += choice == "contradiction" and not ok
            counts["correct_preserved"] += ok and label == "correct"
            counts["ambiguity_supported"] += ok and label == "ambiguous"
            counts["repaired"] += repair == "pass"
            counts["regressions"] += repair == "regression"
        counts["verified"] = len(positives[role])
        scores[role] = counts
    s, e = positives["system"], positives["expert"]
    left, right = (a,b) if key["system_arm"] == "a" else (b,a)
    return dict(custody="externally attest before use", per_stratum=8, scores=scores,
                verified_pair=dict(system_only=len(s-e), expert_only=len(e-s),
                                   both=len(s&e), neither=8-len(s|e)),
                median_system_minus_expert_ms=median(
                    left[i]["wall_ms"]-right[i]["wall_ms"] for i in cases))


def selftest():
    """Schema-only fixtures. No trial data or external attestations."""
    from copy import deepcopy
    key = dict(nonce="0"*64, system_arm="b", freeze="1"*64, cases={})
    a, b, review = {}, {}, {}
    for i in range(24):
        name, packet = f"{i:032x}", f"{i:064x}"
        label = LABELS[i%3]
        key["cases"][name] = dict(packet=packet, reference=packet, label=label)
        a[name] = dict(packet=packet, decision="abstain", answer=packet,
                       patch=None, wall_ms=2, cpu_ms=0)
        b[name] = dict(a[name], decision=label, wall_ms=1)
        item = dict(answer=packet, evidence=packet, supported=False, repair="none")
        review[name] = dict(a=item, b=dict(item, supported=True))
    b["0"*32]["patch"] = packet
    review["0"*32]["b"]["repair"] = "pass"
    result = score(key,a,b,review)
    require(result["verified_pair"]["system_only"] == 8 and
            result["scores"]["system"]["repaired"] == 1 and
            result["scores"]["expert"]["abstentions"] == 24 and
            result["median_system_minus_expert_ms"] == -1, "scoring test")
    for update in (dict(wall_ms=True), dict(cpu_ms=CAP_MS+1), dict(packet="f"*64),
                   dict(decision="correct"), dict(patch=None)):
        changed = deepcopy(b)
        changed["0"*32].update(update)
        try:
            score(key,a,changed,review)
        except ValueError:
            continue
        raise RuntimeError("invalid row accepted")
    for buf, expected in [(b"{}", "0"*64), (b'{"a":1,"a":2}', None)]:
        try:
            read_bound(buf, expected or sha256(buf).hexdigest())
        except ValueError:
            continue
        raise RuntimeError("invalid receipt or JSON accepted")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="action", required=True)
    subs.add_parser("selftest")
    subs.add_parser("seal").add_argument("file", type=Path)
    audit = subs.add_parser("score")
    for part in ("key","a","b","review"):
        audit.add_argument(part, type=Path)
    audit.add_argument("--receipts", nargs=4, required=True)
    args = parser.parse_args()
    if args.action == "selftest":
        selftest()
        print("Schema checks passed. No trial executed.")
    elif args.action == "seal":
        print(sha256(args.file.read_bytes()).hexdigest())
    else:
        inputs = [read_bound(p.read_bytes(), receipt) for p, receipt in
                  zip((args.key,args.a,args.b,args.review),args.receipts,strict=True)]
        print(json.dumps(score(*inputs), indent=2))
