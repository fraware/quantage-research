import Std
namespace QuantAge.Fanout

-- Fresh target in plus, then CX (false) or CZ (true), then H.
-- Before normalization by two the two input branches have signs
-- (1,1) under CX and (1,(-1)^control) under CZ.
def sign (x : Bool) : Int := if x then -1 else 1

def step (cz control result : Bool) : Int :=
  1 + sign (cz && control) * sign result

theorem localStep (cz control result : Bool) :
    step cz control result = if result = (cz && control) then 2 else 0 := by
  cases cz <;> cases control <;> cases result <;> decide

-- Chain amplitude conditional on its first output bit, before dividing
-- by 2^length. The common initial amplitude is omitted.
def scale : Nat → Int
  | 0 => 1
  | n+1 => 2 * scale n

def amp (cz control : Bool) : List Bool → Int
  | [] => 1
  | x :: xs => step cz control x * amp cz x xs

theorem chain (cz control : Bool) (xs : List Bool) :
    amp cz control xs =
      if xs = List.replicate xs.length (cz && control) then scale xs.length else 0 := by
  induction xs generalizing control with
  | nil => simp [amp, scale]
  | cons x xs ih =>
    rw [amp, localStep, ih]
    by_cases h : x = (cz && control)
    · subst x
      have hh : (cz && (cz && control)) = (cz && control) := by
        cases cz <;> cases control <;> decide
      rw [hh]
      simp only [List.length_cons, List.replicate_succ, List.cons.injEq, true_and,
        if_true, scale]
      split <;> grind
    · simp [List.replicate_succ, h]

-- Scaled two-setting GHZ certificate. p is extreme-word mass, c is
-- twice real cat coherence in absolute value, r absolute X parity.
theorem witness (m p c r : Int) (leakage : r ≤ c + (m-p))
    (passes : 2*m < 2*p + r) : m < p+c := by
  omega

theorem oldCap (m p c r : Int) (leakage : r ≤ c + (m-p))
    (fidelity : p+c ≤ m) (diagonal : c ≤ p) : 2*(p+r) ≤ 3*m := by
  omega

#print axioms localStep
#print axioms chain
#print axioms witness
#print axioms oldCap
end QuantAge.Fanout
