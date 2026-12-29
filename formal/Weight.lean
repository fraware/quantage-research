import Std

/-! Minimum fraction outside the biseparable set consistent with only
    endpoint mass p and absolute parity r. The flag pair denotes n = 2.
    When n ≥ 3 the (0,1) vertex has a biseparable realization.
    The physical reduction to this compressed model is in phase17/SHARP.md. -/
namespace QuantAge.Weight

def upperExcess (m p r : Int) := if 2*m < 2*p+r then 2*p+r-2*m else 0
def lowerExcess (p r : Int) := if 2*p < r then r-2*p else 0

def optimum (pair : Bool) (m p r : Int) :=
  upperExcess m p r + (if pair then lowerExcess p r else 0)

-- The first component has mass m-w. Its signed parity can be negative.
-- The second component has mass w and only probability bounds.
def Split (pair : Bool) (m p r w : Int) : Prop :=
  ∃ a b c d : Int,
    0 ≤ w ∧ w ≤ m ∧ a+c=p ∧ b+d=r ∧
    0 ≤ a ∧ a ≤ m-w ∧ -(m-w) ≤ b ∧ b ≤ m-w ∧
    2*a+b ≤ 2*(m-w) ∧ (pair = true → b ≤ 2*a) ∧
    0 ≤ c ∧ c ≤ w ∧ -w ≤ d ∧ d ≤ w

theorem lower (pair : Bool) (m p r w : Int) (hr : r ≤ m)
    (h : Split pair m p r w) : optimum pair m p r ≤ w := by
  obtain ⟨a,b,c,d,h₁,h₂,h₃,h₄,h₅,h₆,h₇,h₈,h₉,hpair,h₁₀,h₁₁,h₁₂,h₁₃⟩ := h
  by_cases small : pair = true
  · have := hpair small
    simp only [optimum, upperExcess, lowerExcess, small, if_true]
    split <;> split <;> omega
  · have hf : pair = false := by cases pair <;> simp_all
    rw [optimum, hf, if_neg (by decide : (false = true) → False)]
    unfold upperExcess
    split <;> omega

-- Vertices in (p,r) order are (0,0), (1,0), (1/2,1), (0,1), (1,1).
-- Denominator 2m allows an odd parity numerator on the middle vertex.
structure Mix where
  zero : Int
  edge : Int
  half : Int
  other : Int
  ghz : Int

def realizes (v : Mix) (pair : Bool) (m p r w : Int) : Prop :=
  0 ≤ v.zero ∧ 0 ≤ v.edge ∧ 0 ≤ v.half ∧ 0 ≤ v.other ∧ 0 ≤ v.ghz ∧
  v.zero + v.edge + v.half + v.other + v.ghz = 2*m ∧
  2*v.edge + v.half + 2*v.ghz = 4*p ∧
  v.half + v.other + v.ghz = 2*r ∧
  v.ghz + (if pair then v.other else 0) = 2*w

def build (m p r : Int) : Mix :=
  let u := upperExcess m p r
  let l := lowerExcess p r
  let e := 2*p - r - u + l
  ⟨2*(m-r)-e, e, 2*(r-u-l), 2*l, 2*u⟩

theorem achieve (pair : Bool) (m p r : Int)
    (hp : 0 ≤ p) (hpm : p ≤ m) (hr : 0 ≤ r) (hrm : r ≤ m) :
    realizes (build m p r) pair m p r (optimum pair m p r) := by
  let u := upperExcess m p r
  let l := lowerExcess p r
  let e := 2*p-r-u+l
  change 0 ≤ 2*(m-r)-e ∧ 0 ≤ e ∧ 0 ≤ 2*(r-u-l) ∧ 0 ≤ 2*l ∧ 0 ≤ 2*u ∧
    2*(m-r)-e + e + 2*(r-u-l) + 2*l + 2*u = 2*m ∧
    2*e + 2*(r-u-l) + 2*(2*u) = 4*p ∧ 2*(r-u-l) + 2*l + 2*u = 2*r ∧
    2*u + (if pair then 2*l else 0) = 2*(u + if pair then l else 0)
  unfold e u l upperExcess lowerExcess
  split <;> split <;> split <;> omega

#print axioms lower
#print axioms achieve
end QuantAge.Weight
