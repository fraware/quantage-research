import unittest
from fractions import Fraction

from phase3.custody import freeze, ROLES, ARMS
from phase4.blocks import design, identify
from phase4.competition import commitment, evaluate


class Checks(unittest.TestCase):
    def test_partition(self):
        for n in range(2, 10):
            for k in range(1, n+1):
                blocks = design(n, k)
                masses = [sum(w for _, w in b) for b in blocks]
                self.assertGreaterEqual((sum(masses)+k)**k, k**k * 2**n)
                if n % k == 0:
                    self.assertEqual(sum(masses), k*(2**(n//k)-1))
                r = Fraction(1, 3*max(masses))
                for support in range(1 << n):
                    means = [Fraction(sum(w for x, w in b if not x & support), m)
                             for b, m in zip(blocks, masses)]
                    noisy = [v+r if v <= Fraction(1, 2) else v-r for v in means]
                    self.assertEqual(identify(n, k, noisy, r), support or None)
                with self.assertRaises(ValueError):
                    identify(n, k, means, Fraction(1, 2*max(masses)))

    def test_matched_caps(self):
        caps = dict(cpu_ms=100, human_ms=200, calls=16)
        case = dict(case="a", package="a"*64)
        manifest = dict(roles={x: x for x in ROLES}, cases={"a": case["package"]},
                        protocol=commitment(b"test", caps))
        digest = freeze(manifest)
        reviews = [dict(case, actor=x, arm=x, decision="clear", repair=None, **caps) for x in ARMS]
        def run():
            return evaluate(manifest, digest, b"test", caps,
                            [dict(case, actor="judge", truth="correct")], reviews, [])
        self.assertTrue(run()["complete_within_caps"])
        reviews[0]["calls"] += 1
        self.assertFalse(run()["complete_within_caps"])
        reviews.pop(0)
        self.assertFalse(run()["complete_within_caps"])
        caps["calls"] += 1
        with self.assertRaises(ValueError):
            run()
