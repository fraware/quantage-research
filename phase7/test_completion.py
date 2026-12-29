"""Small labelled replay and exact checks of the closure arithmetic."""
from itertools import product
import unittest
from phase5.twins import triangular as T
from phase6.check import child, count
from phase7.completion import cone, terminal
from phase7.dummy import optimal_test


class Endgame(unittest.TestCase):
    def test_bad_prefix(self):
        r,w = (3,1),(9,21)
        left,right = [child(r,w,(6,15),s) for s in (True,False)]
        for node,q,values in ((left,(6,7),[63,48]),(right,(0,12,3,6),[60,63])):
            self.assertEqual([count(*child(*node,q,s)) for s in (True,False)],values)
        self.assertFalse({31,32} & {T(x)+x*y for x in range(7) for y in range(8)})

    def test_padding(self):
        for d in range(4,180):
            p = 1 << d
            for a,x,y in [(3,2,p//4-2),(4,3,(p//2-6)//3)]:
                b = (p-T(a))//a
                self.assertTrue(0 <= y <= b)
                self.assertLessEqual(T(x)+x*y,p//2)
                self.assertTrue(cone(a,b-y+1,y,d-1))
        self.assertIsNone(terminal((3,1),(5,48),8))

    def test_small_cones(self):
        for r,s,t in product(range(1,5),range(1,5),range(4)):
            dummy = r+s+t-1
            edges = {(0,i) for i in range(1,dummy+1)}
            edges.update(product(range(1,r),range(r,r+s-1)))
            d = (r*s+t-1).bit_length()
            if cone(r,s,t,d):
                self.assertIsNotNone(optimal_test(frozenset(edges),dummy))
