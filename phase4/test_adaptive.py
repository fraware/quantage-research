import unittest
from phase4.adaptive import compare, designs, verify


class Search(unittest.TestCase):
    def test_all_ordered_pairs(self):
        for n in range(1, 7):
            for a in designs(n)[0]:
                for b in designs(n)[0]:
                    result = compare(n, lambda x: int(x & a == a),
                                     lambda x: int(x & b == b), 2*(1 << n), promised=True)
                    self.assertEqual(result["status"], "conditional" if a == b else "different")
                    if a == b:
                        self.assertEqual(result["evidence"], a)
                    self.assertLessEqual(result["calls"], 2*(1 << n))

    def test_outside_and_budget(self):
        self.assertEqual(verify(3, [(7, 0, 0)], promised=True)[0], "inconsistent")
        self.assertEqual(verify(3, [(7, 0, 0)])[0], "inconclusive")
        for b in range(18):
            calls = []
            def value(x):
                calls.append(x)
                return 1
            r = compare(3, value, value, b)
            self.assertEqual(len(calls), r["calls"])
            self.assertLessEqual(len(calls), b)
            self.assertEqual(r["status"], "equal" if b >= 16 else "inconclusive")
        with self.assertRaises(ValueError):
            verify(3, [(0, 1, 1)]*2)

    def test_adapts(self):
        branches = set()
        for s in designs(6)[0]:
            def value(x):
                return int(x & s == s)
            branches.add(compare(6, value, value, 4)["trace"][1][0])
        self.assertGreater(len(branches), 1)
