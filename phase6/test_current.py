from fractions import Fraction
import unittest

from phase6.current import exact, examples, source, spatial


class AFM(unittest.TestCase):
    def test_geometry(self):
        both = spatial(positive_only=False)
        quadrant = spatial(positive_only=True)
        self.assertEqual(len(both), 132)
        self.assertFalse(any(i == j for i, j in both))
        self.assertTrue(quadrant.items() <= both.items())
        self.assertIn((6, 0), quadrant)
        self.assertNotIn((0, 6), quadrant)
        self.assertEqual(both[6, 0], 4)
        self.assertEqual(both[0, 6], 4)

    def test_scores(self):
        expected = {"one_site": [0, 0, Fraction(1, 12)], "uniform": [0, 0, 1],
                    "opposite_corners": [2, 1, Fraction(1, 2)]}
        self.assertEqual({name: exact(c) for name, c in examples()}, expected)

    def test_pin(self):
        with self.assertRaises(ValueError):
            source({10: {"cell_type": "code", "source": ["pass"]}})
