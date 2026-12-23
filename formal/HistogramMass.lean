import Std
namespace QuantAge.Mass

abbrev Support (n : Nat) := Fin n → Bool
variable {n : Nat}
def active (s : Support n) := ∃ i, s i = true
def joinMask (s t : Support n) : Support n := fun i => s i || t i

-- A shot returns true for a missed conjunction (support touches a zero).
-- Counting a row repeatedly represents its integer multiplicity.
structure Row (n : Nat) where
  miss : Support n → Bool
  unionLaw : ∀ s t, miss (joinMask s t) = (miss s || miss t)

def score (s : Support n) : List (Row n) → Nat
  | [] => 0
  | r :: rs => (if r.miss s then 1 else 0) + score s rs

theorem bounded (s : Support n) (rs : List (Row n)) : score s rs ≤ rs.length := by
  induction rs with
  | nil => exact Nat.le_refl _
  | cons r rs ih =>
    change (if r.miss s then 1 else 0) + score s rs ≤ rs.length + 1
    rw [Nat.add_comm _ (score s rs)]
    apply Nat.add_le_add ih
    cases r.miss s
    · exact Nat.zero_le _
    · exact Nat.le_refl _

theorem invisible (s t : Support n) (rs : List (Row n)) (h : score s rs = 0) :
    score (joinMask s t) rs = score t rs := by
  induction rs with
  | nil => rfl
  | cons r rs ih =>
    change (if r.miss s then 1 else 0) + score s rs = 0 at h
    change (if r.miss (joinMask s t) then 1 else 0) + score (joinMask s t) rs =
      (if r.miss t then 1 else 0) + score t rs
    rw [r.unionLaw]
    cases e : r.miss s with
    | false =>
      rw [e] at h
      rw [ih (Nat.eq_zero_of_add_eq_zero_left h)]
      rfl
    | true =>
      rw [e] at h
      have z : 1 = 0 := Nat.eq_zero_of_add_eq_zero_right h
      exact Nat.noConfusion z

def identifies (rs : List (Row n)) :=
  ∀ s t, active s → active t → score s rs = score t rs → ∀ i, s i = t i

theorem positive (rs : List (Row n)) (hn : 2 ≤ n) (sep : identifies rs)
    (s : Support n) (ha : active s) : 0 < score s rs := by
  obtain ⟨i, hi⟩ := ha
  have other : ∃ j : Fin n, j ≠ i := by
    let a : Fin n := ⟨0, Nat.lt_of_lt_of_le (Nat.zero_lt_succ 1) hn⟩
    let b : Fin n := ⟨1, hn⟩
    by_cases h : a = i
    · exact ⟨b, fun e => Nat.noConfusion (congrArg Fin.val (e.trans h.symm))⟩
    · exact ⟨a, h⟩
  obtain ⟨j, ne⟩ := other
  let t : Support n := fun x => if x = i then false else true
  have ht : active t := ⟨j, if_neg ne⟩
  have hj : joinMask s t i = true := by
    unfold joinMask
    rw [hi]
    rfl
  apply Nat.pos_of_ne_zero
  intro zero
  have eq := sep _ _ ⟨i,hj⟩ ht (invisible s t rs zero) i
  have ti : t i = false := if_pos rfl
  exact Bool.noConfusion (hj.symm.trans (eq.trans ti))

-- Enumerate nonempty supports by positive integers.
def code (n x : Nat) : Support n := fun i => x.testBit i.val

theorem code_inj (x y : Nat) (hx : x < 2^n) (hy : y < 2^n)
    (same : ∀ i, code n x i = code n y i) : x = y := by
  apply Nat.eq_of_testBit_eq
  intro i
  by_cases h : i < n
  · exact same ⟨i,h⟩
  · have le := Nat.pow_le_pow_right Nat.zero_lt_two (Nat.le_of_not_gt h)
    exact (Nat.testBit_lt_two_pow (Nat.lt_of_lt_of_le hx le)).trans
      (Nat.testBit_lt_two_pow (Nat.lt_of_lt_of_le hy le)).symm

theorem code_active (x : Nat) (hx : x+1 < 2^n) : active (code n (x+1)) := by
  have bit := Nat.testBit_log2 (Nat.succ_ne_zero x)
  have lt : (x+1).log2 < n := by
    apply Nat.lt_of_not_ge
    intro ge
    have none := Nat.testBit_lt_two_pow
      (Nat.lt_of_lt_of_le hx (Nat.pow_le_pow_right Nat.zero_lt_two ge))
    exact Bool.noConfusion (bit.symm.trans none)
  exact ⟨⟨_,lt⟩, bit⟩

private theorem remove_one {α : Type} (x : α) (xs : List α) (hx : x ∈ xs) :
    ∃ ys : List α, ys.length + 1 = xs.length ∧ ∀ y ∈ xs, y ≠ x → y ∈ ys := by
  induction xs with
  | nil => cases hx
  | cons a rest ih =>
    cases hx with
    | head =>
      refine ⟨rest, rfl, ?_⟩
      intro y mem ne
      cases mem with
      | head => exact False.elim (ne rfl)
      | tail _ h => exact h
    | tail _ h =>
      obtain ⟨ys, len, keep⟩ := ih h
      refine ⟨a :: ys, congrArg Nat.succ len, ?_⟩
      intro y mem ne
      cases mem with
      | head => exact List.mem_cons_self
      | tail _ m => exact List.mem_cons_of_mem _ (keep _ m ne)

private theorem capacity (k : Nat) (f : Nat → Nat) (xs : List Nat)
    (inj : ∀ i j, i < k → j < k → f i = f j → i = j)
    (mem : ∀ i, i < k → f i ∈ xs) : k ≤ xs.length := by
  induction k generalizing xs with
  | zero => exact Nat.zero_le _
  | succ k ih =>
    obtain ⟨ys, len, keep⟩ := remove_one _ _ (mem k (Nat.lt_succ_self _))
    rw [← len]
    apply Nat.succ_le_succ
    apply ih ys (fun i j a b => inj i j (Nat.lt_succ_of_lt a) (Nat.lt_succ_of_lt b))
    intro i hi
    have h := Nat.lt_succ_of_lt hi
    exact keep _ (mem i h) (fun eq => Nat.ne_of_lt hi (inj i k h (Nat.lt_succ_self _) eq))

theorem mass_lower (rs : List (Row n)) (hn : 2 ≤ n) (sep : identifies rs) :
    2^n - 1 ≤ rs.length := by
  let f := fun x => score (code n (x+1)) rs
  have next (x : Nat) (h : x < 2^n - 1) : x+1 < 2^n :=
    Nat.lt_of_lt_of_le (Nat.succ_lt_succ h) (Nat.le_of_eq (Nat.sub_add_cancel (Nat.two_pow_pos n)))
  have size := capacity (2^n - 1) (fun x => f x - 1) (List.range rs.length)
  rw [List.length_range] at size
  apply size
  · intro i j hi hj eq
    have a := code_active i (next i hi)
    have b := code_active j (next j hj)
    have e : f i = f j :=
      (Nat.sub_add_cancel (positive rs hn sep _ a)).symm.trans
        ((congrArg Nat.succ eq).trans (Nat.sub_add_cancel (positive rs hn sep _ b)))
    exact Nat.succ.inj (code_inj _ _ (next i hi) (next j hj) (sep _ _ a b e))
  · intro i hi
    have pos : 0 < f i := positive rs hn sep _ (code_active i (next i hi))
    exact List.mem_range.mpr (Nat.lt_of_lt_of_le
      (Nat.sub_lt pos (Nat.zero_lt_succ 0)) (bounded _ rs))

end QuantAge.Mass
#print axioms QuantAge.Mass.code_inj
#print axioms QuantAge.Mass.code_active
#print axioms QuantAge.Mass.bounded
#print axioms QuantAge.Mass.invisible
#print axioms QuantAge.Mass.positive
#print axioms QuantAge.Mass.mass_lower
