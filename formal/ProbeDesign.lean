import Std

namespace QuantAge.ProbeDesign

-- A preparation records the sites switched OFF. A positive conjunction
-- evaluates to zero exactly when its support meets this set.
abbrev Mask (n : Nat) := Fin n → Prop

variable {n : Nat}

def hit (r s : Mask n) := ∃ i, r i ∧ s i

def isolates (r : Mask n) (i : Fin n) :=
  r i ∧ ∀ j, r j → j = i

def covers (rs : List (Mask n)) := ∀ i, ∃ r ∈ rs, isolates r i

-- Ordered witnesses suffice: swap s and t for the other direction.
def separates (rs : List (Mask n)) :=
  ∀ s t : Mask n, (∃ j, t j) → (∃ i, s i ∧ ¬t i) →
    ∃ r ∈ rs, (hit r s ∧ ¬hit r t) ∨ (hit r t ∧ ¬hit r s)

theorem read_support (r s : Mask n) (i : Fin n) (h : isolates r i) :
    hit r s ↔ s i := by
  constructor
  · rintro ⟨j, a, b⟩
    exact h.2 j a ▸ b
  · exact fun a => ⟨i, h.1, a⟩

theorem identify (rs : List (Mask n)) (hc : covers rs)
    (s t : Mask n) (agree : ∀ r ∈ rs, hit r s ↔ hit r t) (i : Fin n) :
    s i ↔ t i := by
  obtain ⟨r, mem, one⟩ := hc i
  exact (read_support r s i one).symm.trans ((agree r mem).trans (read_support r t i one))

theorem sufficient (rs : List (Mask n)) (hc : covers rs) : separates rs := by
  intro s t _ diff
  obtain ⟨i, hi, no⟩ := diff
  obtain ⟨r, mem, one⟩ := hc i
  exact ⟨r, mem, Or.inl ⟨⟨i, one.1, hi⟩, fun h => no ((read_support r t i one).mp h)⟩⟩

theorem necessary (rs : List (Mask n)) (hn : 2 ≤ n) (hs : separates rs) :
    covers rs := by
  intro i
  have other : ∃ j : Fin n, j ≠ i := by
    let a : Fin n := ⟨0, Nat.lt_of_lt_of_le (Nat.zero_lt_succ 1) hn⟩
    let b : Fin n := ⟨1, hn⟩
    by_cases h : a = i
    · exact ⟨b, fun e => Nat.noConfusion (congrArg Fin.val (e.trans h.symm))⟩
    · exact ⟨a, h⟩
  obtain ⟨r, mem, diff⟩ := hs (fun _ => True) (fun j => j ≠ i) other
    ⟨i, trivial, fun ne => ne rfl⟩
  cases diff with
  | inl h =>
    obtain ⟨⟨j, hj, _⟩, no⟩ := h
    have only : ∀ k, r k → k = i := by
      intro k hk
      by_cases eq : k = i
      · exact eq
      · exact False.elim (no ⟨k, hk, eq⟩)
    exact ⟨r, mem, only j hj ▸ hj, only⟩
  | inr h =>
    obtain ⟨⟨j, hj, _⟩, no⟩ := h
    exact False.elim (no ⟨j, hj, trivial⟩)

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

private theorem count (k : Nat) (bound : k ≤ n) (rs : List (Mask n))
    (h : ∀ i : Fin n, i.val < k → ∃ r ∈ rs, isolates r i) : k ≤ rs.length := by
  induction k generalizing rs with
  | zero => exact Nat.zero_le _
  | succ k ih =>
    let j : Fin n := ⟨k, bound⟩
    obtain ⟨r, mem, one⟩ := h j (Nat.lt_succ_self k)
    obtain ⟨ys, len, keep⟩ := remove_one r rs mem
    rw [← len]
    apply Nat.succ_le_succ
    apply ih (Nat.le_of_succ_le bound)
    intro i hi
    obtain ⟨u, m, hu⟩ := h i (Nat.lt_succ_of_lt hi)
    refine ⟨u, keep u m ?_, hu⟩
    intro eq
    have e : i = j := one.2 i (eq ▸ hu.1)
    exact (Nat.ne_of_lt hi) (congrArg Fin.val e)

theorem minimal (rs : List (Mask n)) (hn : 2 ≤ n) (hs : separates rs) :
    n ≤ rs.length :=
  count n (Nat.le_refl n) rs (fun i _ => necessary rs hn hs i)

def build (n : Nat) : Nat → List (Mask n)
  | 0 => []
  | k+1 => (fun j => j.val = k) :: build n k

private theorem built (k : Nat) (i : Fin n) (h : i.val < k) :
    ∃ r ∈ build n k, isolates r i := by
  induction k with
  | zero => exact False.elim (Nat.not_lt_zero _ h)
  | succ k ih =>
    cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ h) with
    | inl lt =>
      obtain ⟨r, mem, one⟩ := ih lt
      exact ⟨r, List.mem_cons_of_mem _ mem, one⟩
    | inr eq =>
      exact ⟨fun j => j.val = k, List.mem_cons_self, eq,
        fun j hj => Fin.ext (hj.trans eq.symm)⟩

private theorem size (n k : Nat) : (build n k).length = k := by
  induction k with
  | zero => rfl
  | succ k ih => exact congrArg Nat.succ ih

theorem optimal (n : Nat) :
    separates (build n n) ∧ (build n n).length = n :=
  ⟨sufficient _ (fun i => built n i i.isLt), size n n⟩

-- The deficit in a histogram of singleton probes of weights 1,2,4,...
-- is the binary number whose bits are the support indicators.
def step (b : Bool) : Nat → Nat
  | 0 => if b then 1 else 0
  | x+1 => (step b x).succ.succ

private theorem unpack (b c : Bool) (x y : Nat) (h : step b x = step c y) :
    b = c ∧ x = y := by
  induction x generalizing y with
  | zero =>
    cases y with
    | zero => cases b <;> cases c <;> first | exact ⟨rfl,rfl⟩ | exact Nat.noConfusion h
    | succ y =>
      change step b 0 = (step c y).succ.succ at h
      cases b with
      | false => exact Nat.noConfusion h
      | true => exact Nat.noConfusion (Nat.succ.inj h)
  | succ x ih =>
    cases y with
    | zero =>
      change (step b x).succ.succ = step c 0 at h
      cases c with
      | false => exact Nat.noConfusion h
      | true => exact Nat.noConfusion (Nat.succ.inj h)
    | succ y =>
      change (step b x).succ.succ = (step c y).succ.succ at h
      obtain ⟨hb, hx⟩ := ih y (Nat.succ.inj (Nat.succ.inj h))
      exact ⟨hb, congrArg Nat.succ hx⟩

theorem step_value (b : Bool) (x : Nat) :
    step b x = (if b then 1 else 0) + 2 * x := by
  induction x with
  | zero => rfl
  | succ x ih =>
    change (step b x).succ.succ = _
    exact congrArg (fun y : Nat => y.succ.succ) ih

def deficit : List Bool → Nat
  | [] => 0
  | b :: rest => step b (deficit rest)

theorem fingerprint (a b : List Bool) (width : a.length = b.length)
    (same : deficit a = deficit b) : a = b := by
  induction a generalizing b with
  | nil => cases b with
    | nil => rfl
    | cons => exact Nat.noConfusion width
  | cons u us ih =>
    cases b with
    | nil => exact Nat.noConfusion width
    | cons v vs =>
      obtain ⟨head, tail⟩ := unpack u v (deficit us) (deficit vs) same
      cases head
      exact congrArg (List.cons u) (ih vs (Nat.succ.inj width) tail)

-- If arbitrary Boolean functions are allowed, every omitted input is a blind spot.
theorem omitted_input {α : Type} [DecidableEq α] (queries : List α)
    (a : α) (miss : a ∉ queries) :
    ∃ f g : α → Bool, (∀ x ∈ queries, f x = g x) ∧ f a ≠ g a := by
  refine ⟨fun _ => false, fun x => if x = a then true else false, ?_, ?_⟩
  · intro x h
    exact (if_neg (fun e : x = a => miss (e ▸ h))).symm
  · change false ≠ (if a = a then true else false)
    rw [if_pos rfl]
    intro e
    cases e

#print axioms unpack
#print axioms deficit
end QuantAge.ProbeDesign
#print axioms QuantAge.ProbeDesign.read_support
#print axioms QuantAge.ProbeDesign.identify
#print axioms QuantAge.ProbeDesign.sufficient
#print axioms QuantAge.ProbeDesign.necessary
#print axioms QuantAge.ProbeDesign.minimal
#print axioms QuantAge.ProbeDesign.optimal
#print axioms QuantAge.ProbeDesign.omitted_input

#print axioms QuantAge.ProbeDesign.fingerprint

#print axioms QuantAge.ProbeDesign.step_value
