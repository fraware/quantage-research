import Std
namespace QuantAge.RandomReadout

/- An asymmetric bit channel in hundredths and a signed estimator in
   ninety-fourths.  'false' denotes the detected or latent zero bit. -/
def channel (x y : Bool) : Int :=
  match x, y with
  | false, false => 99
  | false, true => 1
  | true, false => 5
  | true, true => 95

def score (y : Bool) : Int := if y then -5 else 95

def integrate : List Bool → (List Bool → Int) → Int
  | [], f => f []
  | x :: xs, f =>
    channel x false * integrate xs (fun ys => f (false :: ys)) +
    channel x true * integrate xs (fun ys => f (true :: ys))

def productScore : List Bool → Int
  | [] => 1
  | y :: ys => score y * productScore ys

def indicator : List Bool → Int
  | [] => 1
  | x :: xs => if x then 0 else indicator xs

theorem scalar (xs : List Bool) (a : Int) (f : List Bool → Int) :
    integrate xs (fun ys => a * f ys) = a * integrate xs f := by
  induction xs generalizing f with
  | nil => rfl
  | cons x xs ih =>
    simp only [integrate]
    rw [ih (fun ys => f (false::ys)),ih (fun ys => f (true::ys))]
    rw [Int.mul_add,Int.mul_left_comm (channel x false) a,
        Int.mul_left_comm (channel x true) a]

theorem tensorExact (xs : List Bool) :
    integrate xs productScore = 9400^xs.length * indicator xs := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    simp only [integrate,productScore,List.length_cons,indicator]
    rw [scalar xs (score false) productScore,scalar xs (score true) productScore,
        ih,Int.pow_succ,Int.mul_comm (9400^xs.length) 9400,Int.mul_assoc]
    cases x <;> simp only [score,channel,Bool.false_eq_true,if_false,if_true,Int.mul_zero] <;> omega

/-- Rational mixtures represented by integer multiplicities. Denominators
are equal within a register, including the estimator scaling. -/
def mixture (f : List Bool → Int) : List (Int × List Bool) → Int
  | [] => 0
  | (a,x) :: rest => a * f x + mixture f rest

theorem arbitraryLaw (n : Nat) (law : List (Int × List Bool))
    (ok : ∀ p ∈ law, p.2.length = n) :
    mixture (fun x => integrate x productScore) law =
      9400^n * mixture indicator law := by
  induction law with
  | nil => simp [mixture]
  | cons pair tail ih =>
    obtain ⟨a,x⟩ := pair
    have len : x.length=n := ok (a,x) (by simp)
    have rest := ih (fun p h => ok p (by simp [h]))
    simp only [mixture]
    rw [tensorExact x,len,rest,Int.mul_add,Int.mul_left_comm a]

/- Each history exposes a complete row of nine expected scores, with a
   common latent state and current gain. The phase is sampled uniformly
   after the history. No independence across histories is needed. -/
structure Row where
  target : Int
  atPhase : Fin 9 → Int

def cycleSum (r : Row) : Int :=
  r.atPhase 0 + r.atPhase 1 + r.atPhase 2 + r.atPhase 3 + r.atPhase 4 +
  r.atPhase 5 + r.atPhase 6 + r.atPhase 7 + r.atPhase 8

def residual (r : Row) : Int := cycleSum r - 9*r.target

theorem predictable (rows : List Row) (budget : Int)
    (ok : ∀ r ∈ rows, -9*budget ≤ residual r ∧ residual r ≤ 9*budget) :
    -(rows.length:Int)*(9*budget) ≤ (rows.map residual).sum ∧
    (rows.map residual).sum ≤ (rows.length:Int)*(9*budget) := by
  induction rows with
  | nil => simp
  | cons r rs ih =>
    have step := ok r (by simp)
    have tail := ih (fun s h => ok s (by simp [h]))
    simp only [List.map_cons,List.sum_cons,List.length_cons,Int.natCast_succ,
               Int.neg_mul,Int.add_mul,Int.one_mul] at *
    omega

#print axioms tensorExact
#print axioms arbitraryLaw
#print axioms predictable
end QuantAge.RandomReadout
