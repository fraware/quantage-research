"""Public-shape checks, independent of notebook outputs and execution."""
import unittest
from phase8.blind import code_features, formula, scan


class Transfer(unittest.TestCase):
    def test_fragment(self):
        for tex,src in [(r"h=2.5","H=2.5"), (r"\frac{C_6}{R^{6}}","a=C/r**6"),
                        (r"\sigma^x","sigmax()"),(r"|0101\rangle","k='0101'"),
                        (r"\sum_i a_i","sum(x)"),(r"\langle xy\rangle-\langle x\rangle\langle y\rangle","xy-x*y")]:
            self.assertTrue(formula(tex) & code_features(src),tex)

    def test_candidate_only(self):
        docs = [dict(cell_type="markdown",source=["$h=2.5$"]),
                dict(cell_type="code",source=["h = 2\nraise Exception()"]),
                dict(cell_type="code",source=["%time foo()"])]
        r = scan(docs)
        self.assertEqual(len(r["links"]),1)
        self.assertNotEqual(r["links"][0]["equation"],r["links"][0]["code"])
        self.assertEqual(r["decision"],"abstain")
        self.assertEqual(r["skipped"],[2])

    def test_outputs_hidden(self):
        r = scan([dict(cell_type="code",source=["pass"],outputs=[{"text":"h=3"}]),
                  dict(cell_type="markdown",source=["$h=3$"])])
        self.assertFalse(r["links"])
        self.assertFalse(r["features"]["code"])
