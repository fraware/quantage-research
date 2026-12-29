"""Check the symbolic rules against actual residual transitions and small trees."""
import unittest
from phase6.check import child, count
from phase7.five import witness, replay
from phase8.growth import mass, six, step


class Growth(unittest.TestCase):
    def test_six(self):
        for h in range(5,11):
            b = six(h)
            args = (3,1),(6,b),h
            self.assertEqual(replay(*args,witness(*args)),h)
            if h%2 == 0:
                self.assertFalse({mass(x,y) for x in range(7) for y in range(b+2)}
                                 & {2**(h-1)-1,2**(h-1)})

    def test_cut_shapes(self):
        for a in (1,3,7,32,80,113,256):
            for b in (0,1,6,47,318,700):
                h = 0
                while mass(a,b)+3*a*h > 1 << h:
                    h += 1
                kind,q,children = step(a,b,h)
                if kind == "leaf":
                    continue
                args = (3,1),(a,b),q
                positive,negative = [child(*args,t) for t in (True,False)]
                self.assertEqual(count(*positive)+count(*negative),mass(a,b))
                self.assertLessEqual(max(count(*positive),count(*negative)),1 << (h-1))
                if kind == "clique":
                    self.assertEqual([mass(*c) for c in children],
                                     [count(*positive),count(*negative)])
                else:
                    self.assertEqual(count(*negative),a*(b-q[1]))

    def test_insufficient_reserve(self):
        with self.assertRaises(ValueError):
            step(6,7,6)
