"""Frozen native-callback handoff probes on public Rydberg development fixtures.

The callback functions below are trusted test functions, not imported
agent-authored Python. No quantum hardware, model inference, or hidden data.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

from quantage.rydberg_handoff import (
    COUNT_CONVENTION,
    SCHEMA,
    audit_callback_trace,
    required_probe_counts,
)
from quantage.rydberg_sdk import inspect_sequence


ROOT = (
    Path(__file__).resolve().parents[1]
    / "runs" / "20261130-p2-ryd-02-prototype" / "development" / "cases"
)
CALLBACK_SOURCE = b"trusted-in-test: compute_observable(counts); not imported or executed from bytes"


def inputs(name: str) -> tuple[bytes, ...]:
    directory = ROOT / name
    return tuple(
        (directory / filename).read_bytes()
        for filename in (
            "source.json", "contract.json", "declaration.json",
            "sequence.raw", "observable.json",
        )
    )


def pair_mean(counts: dict[str, int], order: tuple[str, ...], first: str, second: str) -> float:
    """Independent, elementary test callback for a selected named site pair."""
    i, j = order.index(first), order.index(second)
    total = sum(counts.values())
    return sum(
        mass for bits, mass in counts.items()
        if bits[i] == "1" and bits[j] == "1"
    ) / total


def capture_trace(
    sequence: bytes, *,
    target_pair: tuple[str, str] = ("zeta", "mid"),
    order_override: tuple[str, ...] | None = None,
    omit_last: bool = False,
) -> bytes:
    """Construct self-reported test evidence; this is NOT an attested native run."""
    effective = inspect_sequence(sequence)
    order = tuple(site[0] for site in effective.sites)
    probes = [
        {"counts": counts, "reported": pair_mean(counts, order, *target_pair)}
        for counts in required_probe_counts(order)
    ]
    if omit_last:
        probes.pop()
    return json.dumps({
        "schema_version": SCHEMA,
        "sequence_sha256": hashlib.sha256(sequence).hexdigest(),
        "callback_sha256": hashlib.sha256(CALLBACK_SOURCE).hexdigest(),
        "entrypoint": "compute_observable",
        "site_order": list(order_override or order),
        "bitstring_convention": COUNT_CONVENTION,
        "probes": probes,
    }, sort_keys=True).encode("utf-8")


class NativeHandoffWitnessTests(unittest.TestCase):
    def test_complete_challenge_is_small_and_asymmetric(self):
        order = ("zeta", "alpha", "mid")
        probes = required_probe_counts(order)
        self.assertEqual(len(probes), 9)  # all 2^3 pure bitstrings plus one mixture
        self.assertIn({"110": 3, "101": 1}, probes)
        self.assertEqual(len(required_probe_counts(("one",))), 3)
        self.assertEqual(len(required_probe_counts(("a", "b", "c", "d"))), 17)

    def test_valid_asymmetric_native_handoff_is_consistent_on_probes(self):
        source, contract, declaration, sequence, observable = inputs("asymmetric-pair")
        result = audit_callback_trace(
            source, contract, declaration, sequence, observable,
            CALLBACK_SOURCE, capture_trace(sequence),
        )
        self.assertEqual(result["verifier_verdict"], "ACCEPT_WITHIN_SCOPE")
        self.assertEqual(result["status"], "MATCHED_PROBES", result["reason"])
        self.assertEqual(result["probes_checked"], 9)
        self.assertTrue(all(item["match"] for item in result["probe_results"]))
        self.assertEqual(result["native_acceptance"], "NOT_EVALUATED")
        self.assertEqual(result["inputs_sha256"]["sequence"], hashlib.sha256(sequence).hexdigest())

    def test_register_permutation_preserves_named_observable(self):
        source, contract, declaration, sequence, observable = inputs("register-permutation")
        result = audit_callback_trace(
            source, contract, declaration, sequence, observable,
            CALLBACK_SOURCE, capture_trace(sequence),
        )
        self.assertEqual(result["verifier_verdict"], "ACCEPT_WITHIN_SCOPE")
        self.assertEqual(result["status"], "MATCHED_PROBES", result["reason"])
        self.assertEqual(result["probes_checked"], 9)

    def test_wrong_pair_is_detected_even_when_symmetric_probes_pass(self):
        source, contract, declaration, sequence, observable = inputs("asymmetric-pair")
        result = audit_callback_trace(
            source, contract, declaration, sequence, observable,
            CALLBACK_SOURCE, capture_trace(sequence, target_pair=("zeta", "alpha")),
        )
        self.assertEqual(result["status"], "MISMATCHED_PROBES", result["reason"])
        self.assertEqual(result["verifier_verdict"], "ACCEPT_WITHIN_SCOPE")
        mismatches = [row for row in result["probe_results"] if not row["match"]]
        self.assertGreater(len(mismatches), 0)
        self.assertEqual(result["probe_results"][0]["match"], True)  # all zeroes
        self.assertEqual(result["probe_results"][7]["match"], True)  # all ones

    def test_native_trace_rejects_rebinding_and_incomplete_challenge(self):
        source, contract, declaration, sequence, observable = inputs("asymmetric-pair")
        valid = json.loads(capture_trace(sequence))
        for field, update in (
            ("sequence_sha256", "0" * 64),
            ("callback_sha256", "0" * 64),
            ("site_order", list(reversed(valid["site_order"]))),
            ("probes", valid["probes"][:-1]),
            ("bitstring_convention", "0=rydberg"),
        ):
            with self.subTest(field=field):
                tampered = {**valid, field: update}
                result = audit_callback_trace(
                    source, contract, declaration, sequence, observable,
                    CALLBACK_SOURCE, json.dumps(tampered).encode("utf-8"),
                )
                self.assertEqual(result["status"], "UNRESOLVED", result)
                self.assertEqual(result["probes_checked"], 0)

    def test_invalid_frozen_sequence_is_not_scored_as_native_evidence(self):
        source, contract, declaration, sequence, observable = inputs("historical-clock-rounding")
        result = audit_callback_trace(
            source, contract, declaration, sequence, observable,
            CALLBACK_SOURCE, b"{}",
        )
        self.assertEqual(result["verifier_verdict"], "REJECT")
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertEqual(result["probes_checked"], 0)

    def test_invalid_float_literal_cannot_override_a_probe(self):
        source, contract, declaration, sequence, observable = inputs("asymmetric-pair")
        malicious = capture_trace(sequence).replace(b'"reported": 0.0', b'"reported": NaN', 1)
        result = audit_callback_trace(
            source, contract, declaration, sequence, observable,
            CALLBACK_SOURCE, malicious,
        )
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertEqual(result["probes_checked"], 0)

    def test_decimal_exponents_fail_closed_before_fraction_conversion(self):
        source, contract, declaration, sequence, observable = inputs("asymmetric-pair")
        valid = capture_trace(sequence)
        marker = b'"reported": 0.0'
        self.assertIn(marker, valid)
        for token in (b"1e129", b"1e-129", b"0e1000000", b"1e-1000000", b"1e1000000"):
            with self.subTest(token=token):
                trace = valid.replace(marker, b'"reported": ' + token, 1)
                result = audit_callback_trace(
                    source, contract, declaration, sequence, observable,
                    CALLBACK_SOURCE, trace,
                )
                self.assertEqual(result["status"], "UNRESOLVED", result)
                self.assertEqual(result["probes_checked"], 0)
                self.assertEqual(result["probe_results"], [])
                self.assertIn("resource limits", result["reason"])

    def test_decimal_tolerance_remains_exact(self):
        source, contract, declaration, sequence, observable = inputs("asymmetric-pair")
        valid = capture_trace(sequence)
        marker = b'"reported": 0.0'
        self.assertIn(marker, valid)
        for token, status in (
            (b"1e-128", "MATCHED_PROBES"),
            (b"1e-12", "MATCHED_PROBES"),
            (b"1.000000000001e-12", "MISMATCHED_PROBES"),
            (b"1e128", "MISMATCHED_PROBES"),
        ):
            with self.subTest(token=token):
                result = audit_callback_trace(
                    source, contract, declaration, sequence, observable,
                    CALLBACK_SOURCE, valid.replace(marker, b'"reported": ' + token, 1),
                )
                self.assertEqual(result["status"], status, result)
                self.assertEqual(result["probes_checked"], 9)


if __name__ == "__main__":
    unittest.main()
