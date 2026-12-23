"""Synthetic custody checks, independent of any historical replay."""
import unittest

from phase3.custody import ARMS, ROLES, freeze, score


class Intake(unittest.TestCase):
    def setUp(self):
        self.m = dict(roles={r: "id_" + r for r in ROLES},
                      cases={i: i * 64 for i in "abcd"}, protocol="e" * 64)
        self.sha = freeze(self.m)
        self.truth = [dict(case=i, package=i*64, actor="id_judge", truth=t)
                      for i, t in zip("abc", ["correct", "incorrect", "ambiguous"])]
        self.rows = [dict(case=i, package=i*64, actor="id_" + arm, arm=arm,
                          decision="clear", repair=None, human_ms=10, cpu_ms=2)
                     for arm in ARMS for i in "abcd"]
        self.posts = []

    def result(self):
        return score(self.m, self.sha, self.truth, self.rows, self.posts)

    def test_repairs(self):
        for i, t in enumerate(("incorrect", "correct")):
            row = self.rows[i+4]
            row.update(decision="flag", repair=str(i)*64)
            self.posts.append(dict(case=row["case"], package=row["package"], actor="id_judge",
                                   arm="assisted", repair=row["repair"], truth=t))
        report = self.result()
        self.assertEqual(report["paired_reviews"], 4)
        base, aid = (report["arms"][arm] for arm in ARMS)
        self.assertEqual((base["missed_issues"], base["preserved_correct"]), (1, 1))
        for key in ("repair_regressions", "corrected", "false_alarms", "detected_issues",
                    "ambiguous", "missing_truth"):
            self.assertEqual(aid[key], 1)
        self.assertEqual(aid["preserved_correct"], 0)
        self.assertEqual((aid["human_ms_observed"], aid["cpu_ms_observed"]), (40, 8))
        self.posts[0]["repair"] = "9"*64
        with self.assertRaises(ValueError):
            self.result()

    def test_missing_and_abstained(self):
        self.rows[0].update(decision="flag", repair="f"*64)
        self.rows[1].update(decision="abstain", cpu_ms=None)
        self.rows = self.rows[:3]
        report = self.result()
        self.assertEqual((report["n"], report["paired_reviews"], len(report["ledger"])), (4, 0, 8))
        base, aid = (report["arms"][arm] for arm in ARMS)
        self.assertEqual((base["missing_post"], base["abstained"], base["missed_issues"]), (1, 1, 0))
        self.assertEqual((base["cpu_ms_missing"], base["cpu_ms_observed"]), (2, 4))
        self.assertEqual((aid["missing_reviews"], aid["human_ms_missing"]), (4, 4))

    def test_identity_and_commitment(self):
        self.m["protocol"] = "0"*64
        with self.assertRaises(ValueError):
            self.result()
        self.m["roles"]["candidate"] = "id_judge"
        with self.assertRaises(ValueError):
            freeze(self.m)

    def test_invalid_records(self):
        for update in (dict(actor="id_judge"), dict(arm="extra"), dict(package="f"*64),
                       dict(case="new"), dict(human_ms=True), dict(cpu_ms=-1),
                       dict(repair="f"*64), dict(decision="unknown")):
            with self.subTest(update=update), self.assertRaises(ValueError):
                score(self.m, self.sha, self.truth, [dict(self.rows[0], **update)], [])
        with self.assertRaises(ValueError):
            self.result_with_duplicate()

    def result_with_duplicate(self):
        self.rows.append(self.rows[0])
        return self.result()
