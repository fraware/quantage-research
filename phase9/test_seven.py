"""Finite audits of the written R(7,b) classification."""
from itertools import combinations, combinations_with_replacement, product
import unittest

from phase7.five import witness, replay


def sizes(h):
    p = 1 << h
    b = (p-30)//7
    y = p//8-3
    m = b-y
    i = 3 if h % 3 == 1 else 4
    z = (p//4-3-2*i-(i+2)*m)//2
    return b,y,m,i,z


def split(edges, mask):
    yes = {e for e in edges if e[0] in mask and e[1] in mask}
    return yes, edges-yes


def links(rows, cols):
    return {tuple(sorted(e)) for e in product(rows,cols)}


def cone(hub, rows, cols, private):
    return links({hub},{hub}|rows|cols|private) | links(rows,cols)


class Seven(unittest.TestCase):
    def test_depths(self):
        for h in range(7,4097):
            p = 1 << h
            b,y,m,i,z = sizes(h)
            d,M,J = p//4,p//8,p//32
            q = y-z
            t = M-(i+1)*(m+1)
            self.assertTrue(m>=1 and 0<=t<=z<=y)
            self.assertEqual((p-28)//7,b+int(h%3==0))
            self.assertEqual(10+4*y,p//2-2)
            self.assertEqual(3+2*i+(i+2)*m+2*z,d-int(i==4))
            self.assertLessEqual(2*(z-t+1)+i+m+t,M)
            if i==4:
                self.assertLessEqual(6*(m+1),M)
                self.assertLessEqual(max(3*(q+1)+4+m+z,4*(q+1)),d)
            else:
                self.assertLessEqual(4*(m+1),M)
                self.assertEqual(3*(q+2)+2*m+3+z,d)
                r = q+2-J
                self.assertTrue(0<=r and 4<=J<=3+z)
                self.assertEqual(m+r,J-1)
                self.assertEqual(3*r+2*m+3+z-J,M)
            if h%3==0:
                for x in range(1,8):
                    for target in (p//2-1,p//2):
                        k,rem = divmod(target-x*(x+1)//2,x)
                        if rem==0 and 0<=k<=b+1:
                            self.assertIn(x,(5,6))
                            self.assertEqual(target,p//2-1)

    def test_small(self):
        for h in range(6,11):
            b = ((1<<h)-30)//7
            args = (3,1),(7,b),h
            self.assertEqual(replay(*args,witness(*args)),h)

    def test_labelled(self):
        for h in range(7,15):
            b,y,m,i,z = sizes(h)
            a = set(range(3,7))
            Y,L = set(range(7,7+y)),set(range(7+y,7+b))
            Z,A = set(range(7,7+z)),set(range(3,3+i))
            E = set(combinations_with_replacement(range(7),2)) | links(range(7),Y|L)
            _,no = split(E,a|Y)
            left,right = split(no,{1,2}|A|L|Z)
            t = (1<<(h-3))-(i+1)*(m+1)
            T = set(range(7,7+t))
            self.assertEqual(split(left,{1}|A|L|T),
                             (cone(1,A,L,T),cone(2,{1},Z-T,A|L|T)))
            if i==4:
                self.assertEqual(right,cone(0,{1,2},Y-Z,A|L|Z))
            else:
                J = 1<<(h-5)
                e = (a-A).pop()
                cols = {e}|set(sorted(Y-Z)[:J-2])
                leaves = set(sorted(A|Z)[:J])
                yes,no = split(right,{0,1,2}|cols|leaves)
                self.assertEqual(yes,cone(0,{1,2},cols,leaves))
                self.assertEqual(no,links({0,1,2},Y-Z-cols)|links({0,e},L)|
                                 links({0},(A|Z)-leaves))
