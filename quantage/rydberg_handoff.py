"""Audit captured native callback outputs against a supplied Rydberg contract.

This module never imports or executes candidate Python. A separate, trusted and
isolated worker must produce the callback trace. Matching self-reported outputs
does not authenticate that worker or establish native Pasqal acceptance.
"""

from __future__ import annotations

from decimal import Decimal
from fractions import Fraction
import re

from .rydberg_contract import (
    InvalidData,
    UnresolvedContract,
    decode_json,
    estimate_from_counts,
    keys,
    load_contract,
    sha256,
)
from .rydberg_verify import verify

SCHEMA = "p2-native-handoff/1"
COUNT_CONVENTION = "1=rydberg;left-to-right=register-qubit-ids"
CALLBACK_ENTRYPOINT = "compute_observable"
TOLERANCE = Fraction(1, 10**12)
_MAX_DECIMAL_DIGITS = 64
_MAX_DECIMAL_EXPONENT = 128
_SHA256_HEX = re.compile(r"[0-9a-f]{64}\Z")


def _bounded_reported_value(value: object) -> Fraction:
    """Bound exact-rational allocation before converting untrusted decimals.

    The JSON parser already bounds integer token length. Decimal exponents
    need a separate limit because a short token can encode a huge power of
    ten. The limits retain ample precision for the frozen 1e-12 tolerance.
    """
    if type(value) is int:
        return Fraction(value)
    if type(value) is not Decimal or not value.is_finite():
        raise InvalidData("callback value is not a finite JSON number")
    parts = value.as_tuple()
    if len(parts.digits) > _MAX_DECIMAL_DIGITS or abs(parts.exponent) > _MAX_DECIMAL_EXPONENT:
        raise UnresolvedContract("callback decimal exceeds exact arithmetic resource limits")
    return Fraction(value)


def required_probe_counts(site_order: tuple[str, ...]) -> tuple[dict[str, int], ...]:
    """Enumerate all pure outcomes plus an asymmetric two-outcome mixture.

    At most 17 probes are used for the supported one-to-four-site profile.
    A passing probe suite only establishes agreement on these inputs.
    """
    count = len(site_order)
    if not 1 <= count <= 4 or len(set(site_order)) != count:
        raise InvalidData("probe register must have one to four unique site IDs")
    basis = tuple(
        {format(value, f"0{count}b"): 1}
        for value in range(1 << count)
    )
    if count == 1:
        mixed = {"0": 3, "1": 1}
    else:
        mixed = {"1" * (count - 1) + "0": 3, "1" + "0" * (count - 2) + "1": 1}
    return basis + (mixed,)


def audit_callback_trace(
    source: bytes,
    contract: bytes,
    declaration: bytes,
    sequence: bytes,
    observable: bytes,
    callback_source: bytes,
    trace: bytes,
) -> dict:
    """Compare reported native callback values against independent exact counts.

    All seven inputs are bound by SHA-256. The underlying SDK verifier must
    accept the supplied contract and sequence before callback probes are scored.
    Untrusted callback code is never imported or evaluated in this process.

    A trace can be fabricated by its producer: its hashes and numeric values are
    evidence bindings, not cryptographic attestation or external validation.
    """
    inputs = {
        "source": source, "contract": contract, "declaration": declaration,
        "sequence": sequence, "observable": observable,
        "callback_source": callback_source, "trace": trace,
    }
    hashes = {name: sha256(value) for name, value in inputs.items()}
    report = {
        "schema_version": SCHEMA,
        "status": "UNRESOLVED",
        "verifier_verdict": None,
        "native_acceptance": "NOT_EVALUATED",
        "inputs_sha256": hashes,
        "site_order": None,
        "probes_checked": 0,
        "probe_results": [],
        "reason": None,
        "scope": "captured callback evidence; supplied contract; no native toolkit verdict",
    }
    base = verify(source, contract, declaration, sequence, observable)
    report["verifier_verdict"] = base["verdict"]
    if base["verdict"] != "ACCEPT_WITHIN_SCOPE":
        report["reason"] = "the underlying supplied-contract verifier did not accept the artifact"
        return report

    try:
        if not callback_source or len(callback_source) > 256 * 1024:
            raise InvalidData("callback source is empty or over 256 KiB")
        evidence = keys(
            decode_json(trace),
            (
                "schema_version", "sequence_sha256", "callback_sha256",
                "entrypoint", "site_order", "bitstring_convention", "probes",
            ),
            "native_trace",
        )
        if evidence["schema_version"] != SCHEMA:
            raise UnresolvedContract("unknown callback-trace schema")
        if evidence["entrypoint"] != CALLBACK_ENTRYPOINT:
            raise UnresolvedContract("unsupported native callback entrypoint")
        if evidence["bitstring_convention"] != COUNT_CONVENTION:
            raise UnresolvedContract("unverified native bitstring convention")
        for field in ("sequence_sha256", "callback_sha256"):
            value = evidence[field]
            if not isinstance(value, str) or not _SHA256_HEX.fullmatch(value):
                raise InvalidData(f"invalid {field} digest")
        if evidence["sequence_sha256"] != hashes["sequence"]:
            raise InvalidData("captured sequence digest differs from the verified artifact")
        if evidence["callback_sha256"] != hashes["callback_source"]:
            raise InvalidData("captured callback digest differs from the supplied source")

        effective = base["effective_sequence"]
        if effective is None:
            raise InvalidData("accepted artifact has no effective register")
        site_order = tuple(row[0] for row in effective["sites"])
        report["site_order"] = list(site_order)
        supplied_order = evidence["site_order"]
        if (
            not isinstance(supplied_order, list)
            or any(not isinstance(item, str) for item in supplied_order)
            or tuple(supplied_order) != site_order
        ):
            raise InvalidData("native trace does not match effective Pulser site order")

        expected = required_probe_counts(site_order)
        probes = evidence["probes"]
        if not isinstance(probes, list) or len(probes) != len(expected):
            raise InvalidData("native trace lacks the exhaustive basis and mixed probes")
        reference = load_contract(contract, source)
        mismatches = 0
        for index, (probe, expected_counts) in enumerate(zip(probes, expected)):
            probe = keys(probe, ("counts", "reported"), f"probe[{index}]")
            counts = probe["counts"]
            if (
                not isinstance(counts, dict)
                or len(counts) != len(expected_counts)
                or any(type(v) is not int for v in counts.values())
                or counts != expected_counts
            ):
                raise InvalidData(f"probe[{index}] differs from the frozen count challenge")
            observed = _bounded_reported_value(probe["reported"])
            expected_value = estimate_from_counts(reference.observable, site_order, counts)
            difference = abs(expected_value - observed)
            matched = difference <= TOLERANCE
            mismatches += not matched
            report["probe_results"].append({
                "index": index,
                "counts": counts,
                "expected": str(expected_value),
                "reported": str(observed),
                "absolute_error": float(difference),
                "match": matched,
            })
        report["probes_checked"] = len(expected)
        report["status"] = "MATCHED_PROBES" if not mismatches else "MISMATCHED_PROBES"
        if mismatches:
            report["reason"] = f"{mismatches} of {len(expected)} callback probes disagree"
    except (InvalidData, UnresolvedContract, TypeError, ValueError, OverflowError) as error:
        report["status"] = "UNRESOLVED"
        report["probe_results"] = []
        report["probes_checked"] = 0
        report["reason"] = f"{type(error).__name__}: {error}"
    return report
