import Std
namespace QuantAge.Certificate

-- Recompute every child rather than trusting a producer's pruning decisions.
def every (test : Nat → Bool) : List Nat → Bool
  | [] => true
  | x :: xs => test x && every test xs

theorem member_true (test : Nat → Bool) (xs : List Nat) (ok : every test xs = true)
    (x : Nat) (mem : x ∈ xs) : test x = true := by
  induction xs with
  | nil => cases mem
  | cons y ys ih =>
    change (test y && every test ys) = true at ok
    cases e : test y with
    | false => rw [e] at ok; cases ok
    | true =>
      rw [e] at ok
      cases mem with
      | head => exact e
      | tail _ m => exact ih ok m

def exclude (domain : List Nat) : Nat → (List Nat → Bool) → Bool
  | 0, accepts => !(accepts [])
  | k+1, accepts => every (fun x => exclude domain k (fun xs => accepts (x :: xs))) domain

theorem sound (domain : List Nat) (xs : List Nat) (accepts : List Nat → Bool)
    (legal : ∀ x ∈ xs, x ∈ domain)
    (check : exclude domain xs.length accepts = true) : accepts xs = false := by
  induction xs generalizing accepts with
  | nil =>
    change (!(accepts [])) = true at check
    cases e : accepts [] with
    | false => rfl
    | true => rw [e] at check; cases check
  | cons x xs ih =>
    apply ih (fun ys => accepts (x :: ys)) (fun y m => legal y (List.mem_cons_of_mem _ m))
    exact member_true (fun z => exclude domain xs.length (fun ys => accepts (z :: ys)))
      domain check x (legal x List.mem_cons_self)

-- Rows are zero masks. Binary signatures are computed without floating point.
def signature (target : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => (if x &&& target == 0 then 0 else 1) + 2 * signature target xs

def distinct : List Nat → Bool
  | [] => true
  | x :: xs => !(xs.contains x) && distinct xs

def separates (targets rows : List Nat) :=
  distinct (targets.map (fun x => signature x rows))

def rowDomain := [0,1,2,3,4,5,6,7]
def pairs := [1,2,4,3,5,6]

set_option maxRecDepth 8192
set_option maxHeartbeats 4000000
theorem pair_three_optimal :
    separates pairs [1,2,4] = true ∧
    ∀ xs : List Nat, xs.length < 3 → (∀ x ∈ xs, x ∈ rowDomain) →
      separates pairs xs = false := by
  refine ⟨rfl, ?_⟩
  intro xs h legal
  apply sound rowDomain xs _ legal
  have small : xs.length = 0 ∨ xs.length = 1 ∨ xs.length = 2 := by
    cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ h) with
    | inr e => exact Or.inr (Or.inr e)
    | inl lt =>
      cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ lt) with
      | inr e => exact Or.inr (Or.inl e)
      | inl z => exact Or.inl (Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ z))
  rcases small with a | a | a <;> rw [a] <;> rfl

end QuantAge.Certificate
#print axioms QuantAge.Certificate.sound
#print axioms QuantAge.Certificate.pair_three_optimal
