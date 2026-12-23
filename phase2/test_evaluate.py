"""Regression assertions on frozen traces, not prospective test cases."""
import json
from pathlib import Path
import unittest

from phase2.evaluate import evaluate, transitions, wires

RAW = Path(__file__).resolve().parents[1] / "runs/20261223-phase-ii-history/raw"


class HistoryTests(unittest.TestCase):
    def test_archive(self):
        historical = json.loads((RAW / "report.json").read_bytes())
        historical.pop("scoring")
        current = json.loads(json.dumps(evaluate(RAW)))
        self.assertEqual(current, historical)
        self.assertEqual(current["wire_changes"], {"corrected": 4, "preserved": 4})
        self.assertEqual(current["sampling_changes"], {"corrected": 2, "preserved": 1})
        self.assertEqual(current["wires"]["before"]["witness"], "001")

    def test_abstain_on_incomplete_data(self):
        trace = json.loads((RAW / "wires.json").read_bytes())
        del trace["after"]["111"]
        with self.assertRaises(ValueError):
            wires(trace)
        with self.assertRaises(ValueError):
            transitions({"case": True}, {})

    def test_regression_accounting(self):
        self.assertEqual(transitions({"a": True, "b": False}, {"a": False, "b": False}),
                         {"regressed": 1, "unresolved": 1})
