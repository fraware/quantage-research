import unittest

from qualification.paired import Decision, Truth, score


class AccountingTests(unittest.TestCase):
    def test_exact_boundaries_and_missing(self):
        ids = tuple(map(str, range(200)))
        rows = ([Decision(True, False, Truth.WRONG)] * 18
                + [Decision(True, True, Truth.CORRECT)] * 116
                + [Decision(True, False, Truth.UNKNOWN)] * 3
                + [Decision(False, False, Truth.UNKNOWN)] * 63)
        log = dict(zip(ids, rows, strict=True))
        self.assertTrue(score(ids, log).meets_thresholds)
        for key in ("0", "18", "199"):
            partial = log.copy()
            del partial[key]
            result = score(ids, partial)
            self.assertEqual((result.n, result.missing), (200, 1))
            self.assertFalse(result.meets_thresholds)
        for key in ("0", "18"):
            changed = log.copy()
            changed[key] = Decision(False, False, Truth.UNKNOWN)
            self.assertFalse(score(ids, changed).meets_thresholds)

    def test_fail_closed(self):
        for ids, rows in [((), {}), (("a", "a"), {}), (("a",), {"b": None}),
                          (("a",), {"a": Decision(False, True, Truth.CORRECT)}),
                          (("a",), {"a": Decision(1, False, Truth.WRONG)})]:
            with self.assertRaises(ValueError):
                score(ids, rows)
        self.assertFalse(score(("a",), {}).meets_thresholds)
