from pathlib import Path
import unittest

from phase5.review import investigate


class Arms(unittest.TestCase):
    def test_alignment(self):
        module = Path("qualification/order_fixture.py").read_bytes()
        sites = ("z", "a")
        same = (module, sites)
        other = (module, sites[::-1])

        def z(x):
            return x & 1

        def a(x):
            return (x >> 1) & 1

        for arm in ("baseline", "assisted"):
            result = investigate(arm, sites, z, a, sources=(same, other))
            self.assertEqual(result["status"], "different")
            self.assertLessEqual(result["calls"], 16)
        for right, source, status in [(z, same, "source_agreement"), (z, other, "binding_conflict"),
                                      (a, (b"", sites), "different")]:
            result = investigate("assisted", sites, z, right, sources=(same, source))
            self.assertEqual(result["status"], status)
