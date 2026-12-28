import Std
namespace QuantAge.Corner

-- Each Bernoulli trial has a equally weighted success labels out of d.
-- Extend a count histogram by a trial using the two possible increments.
def weights (n a d : Nat) : List Nat :=
  (List.range n).foldl (fun (xs : List Nat) _ =>
    List.zipWith (· + ·) ((xs.map (· * (d-a))) ++ [0]) (0 :: xs.map (· * a))) [1]

def reject (x y : Nat) : Bool := decide (2000*38*x ≥ 970*92*y + 375*92*38)

theorem monotone (x y z w : Nat) (hx : x ≤ z) (hy : w ≤ y)
    (h : reject x y = true) : reject z w = true := by
  simp [reject] at *
  omega

def badMass (i : Nat) (alt : Bool) : Nat :=
  let lo := 800 + 2*i
  let hi := lo+2
  let a := if alt then 841588*lo else 532689*hi + 467311*100
  let b := if alt then hi else lo
  let science := (weights 92 a 1000000000).zipIdx
  let ref := (weights 38 b 1000).zipIdx
  (ref.map fun y => y.1 *
    ((science.filter fun x => reject x.2 y.2 != alt).map Prod.fst).sum).sum

def total : Nat := 1000000000^92 * 1000^38

def check : Bool :=
  (List.range 100).all fun i =>
    decide (20 * badMass i false < total) && decide (20 * badMass i true < total)

-- Compiled finite arithmetic, tracked separately from kernel-only proofs.
theorem allCorners : check = true := by native_decide

#print axioms monotone
#print axioms allCorners
end QuantAge.Corner
