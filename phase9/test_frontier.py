"""Finite integer certificates for the width proof in FRONTIER.md."""
import json
from math import isqrt
from pathlib import Path
import unittest
from phase9.frontier import advance, report


def weight(n, denominator):
    """Upper rounded multiple of 1/N of the periodic linear function."""
    while n < denominator:
        n *= 2
    while n >= 2*denominator:
        denominator *= 2
    knots = (199,107,200,115,0,0,0,0,199)
    j,r = divmod(8*(n-denominator),denominator)
    top = N*((denominator-r)*knots[j]+r*knots[j+1])
    return (top+1000*denominator-1)//(1000*denominator)



N = 100000


class Frontier(unittest.TestCase):
    def test_grid(self):
        for i in range(99800,2*N+1):
            # Lower round d and X directly to a grid point.
            root = isqrt(4*N**4+i*i*N*N)
            d = root//(2*i)
            x = (root-2*N*N+N*i)//(2*i)
            y = N-x
            lhs = (d-weight(i,N))*N+x*weight(i*x*x,N**3)+y*weight(i*y*y,N**3)
            self.assertLessEqual(lhs,986*N*N//1000,i)

    def test_base(self):
        rows = report()
        self.assertEqual(rows,json.loads(Path("runs/20261223-phase-ix/frontier.json").read_text()))
        self.assertEqual(rows[-1]["max_deficit"],10)
        # Reconstruct a witness for each needed boundary independently.
        prev = [-1,0]
        for h in range(1,21):
            half = 1 << (h-1)
            cur = advance(prev,h)
            for a,b in enumerate(cur):
                if b < 0:
                    continue
                self.assertLessEqual(a*(a+1)//2+a*b,2*half)
                if a<len(prev) and prev[a]>=max(0,b-half//a):
                    continue
                self.assertTrue(any(prev[j]>=b+a-j and prev[a-j]>=b
                                    for j in range(1,min(a,len(prev))) if a-j<len(prev)))
            prev = cur
