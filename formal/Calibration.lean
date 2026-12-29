import Std

/-! Exact common-scale calibration inequalities and a finite population
    tail guarantee. No independence, concentration or device premise is
    silently inferred. Units are specified in phase16/CALIBRATION.md. -/
namespace QuantAge.Calibration

-- Science means have denominator m times the scale of a row response.
def mean (m p c b : Int) := p*c + (m-p)*b
def upper (m P b d : Int) := (m-P)*b + P*d
def lower (P Q a d : Int) := (Q-P)*a - P*d

theorem nullBound (m p P c r b l d : Int)
    (hp : p ≤ P) (hP : P ≤ m) (pos : 0 ≤ P)
    (leak : l ≤ b) (ordered : b ≤ c) (drift : c-r ≤ d) :
    mean m p c l - P*r ≤ upper m P b d := by
  have h1 := Int.mul_le_mul_of_nonneg_left leak (show 0 ≤ m-p by omega)
  have h2 := Int.mul_le_mul_of_nonneg_left hp (show 0 ≤ c-b by omega)
  have h3 := Int.mul_le_mul_of_nonneg_left drift pos
  unfold mean upper
  grind

theorem altBound (m p P Q c r a l d : Int)
    (hm : p ≤ m) (hp : Q ≤ p) (hQ : P ≤ Q) (pos : 0 ≤ P)
    (hl : 0 ≤ l) (ha : 0 ≤ a) (floor : a ≤ c) (drift : r-c ≤ d) :
    lower P Q a d ≤ mean m p c l - P*r := by
  have h1 := Int.mul_nonneg (show 0 ≤ m-p by omega) hl
  have h2 := Int.mul_le_mul_of_nonneg_left hp (show 0 ≤ c by omega)
  have h3 := Int.mul_le_mul_of_nonneg_left floor (show 0 ≤ Q-P by omega)
  have h4 := Int.mul_le_mul_of_nonneg_left drift pos
  unfold mean lower
  grind

-- Uniform atoms, with multiplicities encoded by repetitions.
def energy (mu : Int) (xs : List Int) : Int :=
  (xs.map fun x => (x-mu)^2).sum

def failures (u l : Int) (alt : Bool) (xs : List Int) : Nat :=
  (xs.filter fun x => if alt then decide (2*x < u+l) else decide (u+l ≤ 2*x)).length

private theorem sqNonneg (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have := Int.mul_nonneg hn hn
    grind

theorem tail (mu u l : Int) (alt : Bool) (xs : List Int)
    (gap : u < l) (side : if alt then l ≤ mu else mu ≤ u) :
    (failures u l alt xs : Int) * (l-u)^2 ≤ 4 * energy mu xs := by
  induction xs with
  | nil => simp [energy, failures]
  | cons x xs ih =>
    have sq : 0 ≤ (x-mu)^2 := by
      have := sqNonneg (x-mu)
      grind
    have right (h : l-u ≤ 2*(x-mu)) : (l-u)^2 ≤ 4*(x-mu)^2 := by
      have := Int.mul_nonneg (show 0 ≤ 2*(x-mu)-(l-u) by omega)
        (show 0 ≤ 2*(x-mu)+(l-u) by omega)
      grind
    have left (h : l-u ≤ 2*(mu-x)) : (l-u)^2 ≤ 4*(x-mu)^2 := by
      have := Int.mul_nonneg (show 0 ≤ 2*(mu-x)-(l-u) by omega)
        (show 0 ≤ 2*(mu-x)+(l-u) by omega)
      grind
    unfold failures energy at *
    cases alt <;> simp [List.filter] at * <;> split <;> (try simp) <;> grind

theorem fivePercent (mu u l : Int) (alt : Bool) (xs : List Int)
    (gap : u < l) (side : if alt then l ≤ mu else mu ≤ u)
    (budget : 80 * energy mu xs < (xs.length : Int) * (l-u)^2) :
    20 * failures u l alt xs < xs.length := by
  have h := tail mu u l alt xs gap side
  apply Classical.byContradiction
  intro hn
  have count : (xs.length : Int) ≤ 20 * (failures u l alt xs : Int) := by omega
  have sq : 0 ≤ (l-u)^2 := by
    have := sqNonneg (l-u)
    grind
  have := Int.mul_le_mul_of_nonneg_right count sq
  grind

#print axioms nullBound
#print axioms altBound
#print axioms tail
#print axioms fivePercent
end QuantAge.Calibration
