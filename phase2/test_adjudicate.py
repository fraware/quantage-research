"""Boundary and failure tests for the frozen decisions, using hand-built logs."""
import unittest
from unittest.mock import patch

from phase2.adjudicate import judge


def fixture(hits=76):
    return {"tail": [{"10101000": 1}] * hits + [{"11000000": 1}] * (2000 - hits),
            "uniform1": [{"0" * 10: 1}],
            "uniform2": [{"1" * 10: 2, "0" * 10: 0}]}


class Decisions(unittest.TestCase):
    def test_exact_tail_acceptance_interval(self):
        for hits in (0, 36, 37, 76, 116, 117, 2000):
            with self.subTest(hits=hits):
                self.assertEqual(judge(fixture(hits)), {
                    "tail": "pass" if 37 <= hits <= 116 else "fail",
                    "uniform1": "pass", "uniform2": "pass"})

    def test_each_call_must_be_valid(self):
        for row in (None, {}, {"0" * 10: True}, {"0" * 10: 1.0}, {"0" * 10: 2},
                    {"0" * 10: 1, "x" * 10: 0}, {"0" * 9: 1}, {0: 1},
                    {"0" * 10: 2, "1" * 10: -1}):
            self.assertEqual(judge(dict(fixture(), uniform1=[row]))["uniform1"], "fail")
        data = fixture()
        data["tail"][:2] = [{"10101000": 2}, {}]
        self.assertEqual(judge(data)["tail"], "fail")

    def test_exception_is_local(self):
        self.assertEqual(judge(dict(fixture(), uniform2={"error": "IndexError"})),
                         {"tail": "pass", "uniform1": "pass", "uniform2": "fail"})

    def test_manifest_and_contract(self):
        for data in ({}, dict(fixture(), extra=[]), dict(fixture(), tail=[]),
                     dict(fixture(), uniform2={"error": ""}), dict(fixture(), uniform1=None)):
            with self.assertRaises(ValueError):
                judge(data)
        with patch("phase2.adjudicate.CONTRACT_SHA256", "0" * 64):
            with self.assertRaises(ValueError):
                judge(fixture())
