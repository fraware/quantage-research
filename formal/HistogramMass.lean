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
  emptyLaw : ∀ s, (∀ i, s i = false) → miss s = false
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

private theorem splitSupport (s : Support n) (k : Nat) (lt : k ≤ n) :
    active s ∨ ∀ i : Fin n, i.val < k → s i = false := by
  induction k with
  | zero => exact Or.inr (fun _ h => False.elim (Nat.not_lt_zero _ h))
  | succ k ih =>
    cases ih (Nat.le_of_succ_le lt) with
    | inl a => exact Or.inl a
    | inr none =>
      let j : Fin n := ⟨k, lt⟩
      cases h : s j with
      | true => exact Or.inl ⟨j,h⟩
      | false =>
        right
        intro i hi
        cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with
        | inl l => exact none i l
        | inr eq => exact (congrArg s (show i = j from Fin.ext eq)).trans h

private theorem emptyScore (s : Support n) (empty : ∀ i, s i = false)
    (rs : List (Row n)) : score s rs = 0 := by
  induction rs with
  | nil => rfl
  | cons r rs ih =>
    change (if r.miss s then 1 else 0) + score s rs = 0
    rw [r.emptyLaw s empty, ih]
    rfl

theorem extended (rs : List (Row n)) (hn : 2 ≤ n) (sep : identifies rs)
    (s t : Support n) (eq : score s rs = score t rs) (i : Fin n) : s i = t i := by
  cases splitSupport s n (Nat.le_refl _) with
  | inl a =>
    cases splitSupport t n (Nat.le_refl _) with
    | inl b => exact sep s t a b eq i
    | inr z =>
      exact False.elim (Nat.ne_of_gt (positive rs hn sep s a)
        (eq.trans (emptyScore t (fun j => z j j.isLt) rs)))
  | inr z =>
    cases splitSupport t n (Nat.le_refl _) with
    | inl b =>
      exact False.elim (Nat.ne_of_gt (positive rs hn sep t b)
        (eq.symm.trans (emptyScore s (fun j => z j j.isLt) rs)))
    | inr w => exact (z i i.isLt).trans (w i i.isLt).symm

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

-- Consume one response slot per prefix, preserving all unused slots.
private theorem consume (k : Nat) (bound : k ≤ n) (f : Support n → Nat)
    (xs : List Nat) (mem : ∀ s, f s ∈ xs)
    (inj : ∀ s t, f s = f t → ∀ i : Fin n, i.val < k → s i = t i) :
    ∃ ys : List Nat, ys.length + 2^k = xs.length ∧
      ∀ y ∈ xs, (∀ s, y ≠ f s) → y ∈ ys := by
  induction k generalizing f xs with
  | zero =>
    let z : Support n := fun _ => false
    obtain ⟨ys,len,keep⟩ := remove_one _ _ (mem z)
    exact ⟨ys,len,fun y h ne => keep y h (ne z)⟩
  | succ k ih =>
    let setBit (b : Bool) (s : Support n) : Support n :=
      fun i => if i.val = k then b else s i
    let g (b : Bool) (s : Support n) := f (setBit b s)
    have sub (b : Bool) (s t : Support n) (e : g b s = g b t)
        (i : Fin n) (l : i.val < k) : s i = t i := by
      have h := inj (setBit b s) (setBit b t) e i (Nat.lt_succ_of_lt l)
      unfold setBit at h
      rw [if_neg (Nat.ne_of_lt l), if_neg (Nat.ne_of_lt l)] at h
      exact h
    obtain ⟨mid, len, keep⟩ := ih (Nat.le_of_succ_le bound) (g false) xs
      (fun s => mem (setBit false s)) (sub false)
    have avail (s : Support n) : g true s ∈ mid := by
      apply keep _ (mem (setBit true s))
      intro t e
      have h := inj (setBit true s) (setBit false t) e ⟨k,bound⟩ (Nat.lt_succ_self _)
      change (if k = k then true else s ⟨k,bound⟩) =
        (if k = k then false else t ⟨k,bound⟩) at h
      rw [if_pos rfl, if_pos rfl] at h
      exact Bool.noConfusion h
    obtain ⟨ys, len', keep'⟩ := ih (Nat.le_of_succ_le bound) (g true) mid avail (sub true)
    refine ⟨ys, ?_, ?_⟩
    · change ys.length + (0 + 2^k + 2^k) = xs.length
      rw [Nat.zero_add, ← Nat.add_assoc, len', len]
    · intro y h ne
      exact keep' y (keep y h (fun s => ne (setBit false s))) (fun s => ne (setBit true s))

private def slots : Nat → List Nat
  | 0 => [0]
  | k+1 => (k+1) :: slots k

private theorem containsSlot (k x : Nat) (h : x ≤ k) : x ∈ slots k := by
  induction k with
  | zero =>
    have e := Nat.eq_zero_of_le_zero h
    cases e
    exact List.mem_cons_self
  | succ k ih =>
    cases Nat.lt_or_eq_of_le h with
    | inl lt => exact List.mem_cons_of_mem _ (ih (Nat.le_of_lt_succ lt))
    | inr eq => rw [eq]; exact List.mem_cons_self

private theorem slotSize (k : Nat) : (slots k).length = k+1 := by
  induction k with
  | zero => rfl
  | succ k ih => exact congrArg Nat.succ ih

theorem mass_lower (rs : List (Row n)) (hn : 2 ≤ n) (sep : identifies rs) :
    2^n - 1 ≤ rs.length := by
  obtain ⟨ys, len, _⟩ := consume n (Nat.le_refl n) (fun s => score s rs) (slots rs.length)
    (fun s => containsSlot _ _ (bounded s rs)) (fun s t e i _ => extended rs hn sep s t e i)
  rw [slotSize] at len
  have le : 2^n ≤ rs.length + 1 := Nat.le_trans (Nat.le_add_left _ _) (Nat.le_of_eq len)
  have reduce (x y : Nat) (h : x ≤ y+1) : x - 1 ≤ y := by
    cases x with
    | zero => exact Nat.zero_le _
    | succ x => exact Nat.le_of_succ_le_succ h
  exact reduce _ _ le

#print axioms consume
#print axioms containsSlot
end QuantAge.Mass
#print axioms QuantAge.Mass.positive
#print axioms QuantAge.Mass.extended
#print axioms QuantAge.Mass.mass_lower
