import Std
namespace QuantAge.Profiles

-- Pullback of a degree-two response to mean scale s and signed contrast t.
def response (a b c d e f s t : Int) :=
  a + b*s + c*t + d*s*s + e*s*t + f*t*t

theorem six (a b c d e f : Int) :
    let g := response a b c d e f
    90*g 1 0 - 30*(g 3 2 + g 3 (-2)) + 4*g 5 2
      + 6*g 5 4 + 8*g 5 (-4) = 48*a := by
  dsimp [response]
  omega

theorem seven (a b c d e f : Int) :
    let g := response a b c d e f
    90*g 1 0 - 30*(g 3 2 + g 3 (-2)) + 2*(g 5 2 + g 5 (-2))
      + 7*(g 5 4 + g 5 (-4)) = 48*a := by
  dsimp [response]
  omega

-- At s in [1,5], 2*T₂((s-3)/2) = (s-3)^2 - 2 is in [-2,2].
-- z is that bounded value. The real-variable range check is on paper.
def variationTerm (w : Int) := if w < 0 then -w else w

def dual : List (Int × Int) → Int
  | [] => 0
  | (w,z) :: tail => w*z + dual tail

def variation : List (Int × Int) → Int
  | [] => 0
  | (w,_) :: tail => variationTerm w + variation tail

theorem lower (xs : List (Int × Int)) (bounded : ∀ p ∈ xs, -2 ≤ p.2 ∧ p.2 ≤ 2) :
    dual xs ≤ 2*variation xs := by
  induction xs with
  | nil => simp [dual, variation]
  | cons p tail ih =>
    obtain ⟨w,z⟩ := p
    have hz : -2 ≤ z ∧ z ≤ 2 := bounded (w,z) (by simp)
    have ht := ih (fun p hp => bounded p (by simp [hp]))
    rw [dual, variation, variationTerm]
    split
    · have h := Int.mul_nonneg (show 0 ≤ -w by omega) (show 0 ≤ z+2 by omega)
      grind
    · have h := Int.mul_nonneg (show 0 ≤ w by omega) (show 0 ≤ 2-z by omega)
      grind

theorem optimal (xs : List (Int × Int)) (m : Int)
    (bounded : ∀ p ∈ xs, -2 ≤ p.2 ∧ p.2 ≤ 2) (exactness : dual xs = 7*m) :
    7*m ≤ 2*variation xs := by
  rw [← exactness]
  exact lower xs bounded

#print axioms six
#print axioms seven
#print axioms optimal
end QuantAge.Profiles
