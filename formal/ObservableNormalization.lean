import RegisterPermutation

namespace QuantAge.ObservableNormalization

open QuantAge.ObservableProbes QuantAge.RegisterPermutation

universe u

-- These elementary proofs avoid the transitive axiom dependencies of some
-- standard-library lemmas in the pinned toolchain.
private theorem zero_mul_exact (b : Nat) : 0 * b = 0 := by
  induction b with
  | zero => rfl
  | succ b ih =>
    change 0 * b + 0 = 0
    exact ih

private theorem succ_mul_exact (a b : Nat) : (a + 1) * b = a * b + b := by
  induction b with
  | zero => rfl
  | succ b ih =>
    change (a + 1) * b + (a + 1) = (a * b + a) + (b + 1)
    rw [ih]
    calc
      (a * b + b) + (a + 1) = a * b + (b + (a + 1)) := Nat.add_assoc _ _ _
      _ = a * b + (a + (b + 1)) := congrArg (fun x => a * b + x) (Nat.add_left_comm b a 1)
      _ = (a * b + a) + (b + 1) := (Nat.add_assoc _ _ _).symm

private theorem mul_comm_exact (a b : Nat) : a * b = b * a := by
  induction b with
  | zero => exact (zero_mul_exact a).symm
  | succ b ih =>
    change a * b + a = (b + 1) * a
    rw [succ_mul_exact, ih]

private theorem mul_assoc_exact (a b c : Nat) : (a * b) * c = a * (b * c) := by
  induction c with
  | zero => rfl
  | succ c ih =>
    change (a * b) * c + a * b = a * (b * c + b)
    rw [ih, Nat.mul_add]

private theorem mul_pos_exact {a b : Nat} (ha : 0 < a) (hb : 0 < b) : 0 < a * b := by
  cases b with
  | zero => exact False.elim (Nat.not_lt_zero 0 hb)
  | succ b =>
    change 0 < a * b + a
    exact Nat.lt_of_lt_of_le ha (Nat.le_add_left _ _)

private theorem map_fst_length {Site : Type u} (rows : Outcome Site) :
    (rows.map Prod.fst).length = rows.length := by
  induction rows with
  | nil => rfl
  | cons row rest ih => exact congrArg Nat.succ ih

/-- Valid decoded outcomes use exactly the declared register order; identifiers
must be unique, and the register nonempty. No decoder correctness is assumed. -/
def ValidRegister {Site : Type u} (sites : List Site) : Prop :=
  sites ≠ [] ∧ sites.Nodup

def ValidObservable {Site : Type u} (sites : List Site) : Observable Site → Prop
  | .density => True
  | .population site => site ∈ sites
  | .coexcitation first second => first ∈ sites ∧ second ∈ sites ∧ first ≠ second

/-- Every unit-bounded row weight sums to at most the number of rows. -/
theorem row_sum_le_length {Site : Type u} (w : Site × Bool → Nat)
    (bounded : ∀ row, w row ≤ 1) (rows : Outcome Site) :
    rowSum w rows ≤ rows.length := by
  induction rows with
  | nil => exact Nat.le_refl 0
  | cons row rest ih =>
    change w row + rowSum w rest ≤ rest.length + 1
    rw [Nat.add_comm rest.length 1]
    exact Nat.add_le_add (bounded row) ih

/-- Absent identifiers contribute zero, including on invalid registers. -/
theorem site_weight_zero_of_absent {Site : Type u} [DecidableEq Site]
    (site : Site) (rows : Outcome Site) (absent : site ∉ rows.map Prod.fst) :
    siteWeight site rows = 0 := by
  induction rows with
  | nil => rfl
  | cons row rest ih =>
    have h : row.1 ≠ site := by
      intro eq
      apply absent
      rw [← eq]
      exact List.mem_cons_self
    have tailAbsent : site ∉ rest.map Prod.fst := by
      intro mem
      apply absent
      exact List.mem_cons_of_mem _ mem
    change (if row.1 = site ∧ row.2 = true then 1 else 0) + siteWeight site rest = 0
    rw [if_neg (fun yes => h yes.1), ih tailAbsent]

/-- Distinct register identifiers ensure a binary named-site weight. -/
theorem site_weight_le_one {Site : Type u} [DecidableEq Site]
    (site : Site) (rows : Outcome Site) (unique : (rows.map Prod.fst).Nodup) :
    siteWeight site rows ≤ 1 := by
  induction rows with
  | nil => exact Nat.zero_le 1
  | cons row rest ih =>
    have pairs : List.Pairwise (fun a b : Site => a ≠ b) (row.1 :: rest.map Prod.fst) := unique
    cases pairs with
    | cons distinct tailUnique =>
      change (if row.1 = site ∧ row.2 = true then 1 else 0) + siteWeight site rest ≤ 1
      by_cases h : row.1 = site
      · have absent : site ∉ rest.map Prod.fst := fun mem => (distinct site mem) h
        rw [site_weight_zero_of_absent site rest absent, Nat.add_zero]
        split <;> decide
      · rw [if_neg (fun yes => h yes.1), Nat.zero_add]
        exact ih tailUnique

/-- The extra denominator factor used by the declarative estimator. -/
def normalization {Site : Type u} (obs : Observable Site) (n : Nat) : Nat :=
  match obs with
  | .density => n
  | .population _ => 1
  | .coexcitation _ _ => 1

/-- All three observable weights are bounded by their normalization factor.
Membership and distinct pair identities are separate validity conditions;
the numeric bound alone does not establish them. -/
theorem observable_weight_le_normalization {Site : Type u} [DecidableEq Site]
    (obs : Observable Site) (rows : Outcome Site) (unique : (rows.map Prod.fst).Nodup) :
    observableWeight obs rows ≤ normalization obs rows.length := by
  cases obs with
  | density =>
    apply row_sum_le_length
    intro row
    split <;> decide
  | population site => exact site_weight_le_one site rows unique
  | coexcitation first second =>
    exact Nat.mul_le_mul (site_weight_le_one first rows unique)
      (site_weight_le_one second rows unique)

/-- Positive total mass is equivalent to at least one strictly positive count.
A nonempty list of rows alone is insufficient. -/
theorem shot_total_pos_iff {α : Type u} (rows : List (α × Nat)) :
    0 < shotTotal rows ↔ ∃ row ∈ rows, 0 < row.2 := by
  induction rows with
  | nil =>
    constructor
    · intro h
      exact False.elim (Nat.not_lt_zero 0 h)
    · rintro ⟨entry, mem, _⟩
      cases mem
  | cons row rest ih =>
    constructor
    · intro h
      change 0 < row.2 + shotTotal rest at h
      cases hc : row.2 with
      | zero =>
        rw [hc, Nat.zero_add] at h
        obtain ⟨entry, mem, positive⟩ := ih.mp h
        exact ⟨entry, List.mem_cons_of_mem _ mem, positive⟩
      | succ k =>
        have pos : 0 < row.2 := by
          rw [hc]
          exact Nat.zero_lt_succ k
        exact ⟨row, List.mem_cons_self, pos⟩
    · rintro ⟨entry, mem, pos⟩
      change 0 < row.2 + shotTotal rest
      cases mem with
      | head => exact Nat.lt_of_lt_of_le pos (Nat.le_add_right _ _)
      | tail _ tailMem =>
        have tailPos := ih.mpr ⟨entry, tailMem, pos⟩
        exact Nat.lt_of_lt_of_le tailPos (Nat.le_add_left _ _)

/-- A bound on the numerator for any histogram of bounded weights. -/
theorem weighted_numerator_le {α : Type u} (w : α → Nat) (scale : Nat)
    (rows : List (α × Nat)) (bounded : ∀ row ∈ rows, w row.1 ≤ scale) :
    weightedNumerator w rows ≤ scale * shotTotal rows := by
  induction rows with
  | nil => exact Nat.zero_le _
  | cons row rest ih =>
    have h := bounded row List.mem_cons_self
    have tailBound : ∀ entry ∈ rest, w entry.1 ≤ scale :=
      fun entry mem => bounded entry (List.mem_cons_of_mem _ mem)
    rw [weightedNumerator, shotTotal, Nat.mul_add]
    exact Nat.add_le_add (Nat.mul_le_mul_right row.2 h) (ih tailBound)

/-- Unreduced exact rational representation: numerator and denominator.
Only positive denominators denote a defined physical estimator. -/
def normalizedPair {Site : Type u} [DecidableEq Site] (obs : Observable Site)
    (n : Nat) (rows : List (Outcome Site × Nat)) : Nat × Nat :=
  (weightedNumerator (observableWeight obs) rows, normalization obs n * shotTotal rows)

/-- For valid fixed-register histograms with positive shot mass, all three
normalized estimators have positive denominator and numerator <= denominator.
This is the integer characterization of a rational value in [0, 1]. -/
theorem normalized_bounds {Site : Type u} [DecidableEq Site]
    (sites : List Site) (obs : Observable Site) (rows : List (Outcome Site × Nat))
    (valid : ValidRegister sites)
    (aligned : ∀ row ∈ rows, row.1.map Prod.fst = sites)
    (positive : 0 < shotTotal rows) :
    0 < (normalizedPair obs sites.length rows).2 ∧
      (normalizedPair obs sites.length rows).1 ≤ (normalizedPair obs sites.length rows).2 := by
  have sizePos : 0 < sites.length := by
    cases sites with
    | nil => exact False.elim (valid.1 rfl)
    | cons _ _ => exact Nat.zero_lt_succ _
  have scalePos : 0 < normalization obs sites.length := by
    cases obs with
    | density => exact sizePos
    | population _ => exact Nat.zero_lt_succ 0
    | coexcitation _ _ => exact Nat.zero_lt_succ 0
  have bound : ∀ row ∈ rows, observableWeight obs row.1 ≤ normalization obs sites.length := by
    intro row mem
    have eq := aligned row mem
    have unique : (row.1.map Prod.fst).Nodup := by
      rw [eq]
      exact valid.2
    have len : row.1.length = sites.length := by
      have h := congrArg List.length eq
      rw [map_fst_length] at h
      exact h
    rw [← len]
    exact observable_weight_le_normalization obs row.1 unique
  exact ⟨mul_pos_exact scalePos positive, weighted_numerator_le _ _ rows bound⟩

/-- Rescale every multiplicity, keeping decoded outcomes fixed. -/
def scaledCounts {α : Type u} (k : Nat) (rows : List (α × Nat)) : List (α × Nat) :=
  rows.map (fun row => (row.1, k * row.2))

theorem shot_total_scale {α : Type u} (k : Nat) (rows : List (α × Nat)) :
    shotTotal (scaledCounts k rows) = k * shotTotal rows := by
  induction rows with
  | nil => exact (Nat.mul_zero k).symm
  | cons row rest ih =>
    change k * row.2 + shotTotal (scaledCounts k rest) = k * (row.2 + shotTotal rest)
    rw [ih, Nat.mul_add]

theorem weighted_numerator_scale {α : Type u} (w : α → Nat) (k : Nat)
    (rows : List (α × Nat)) :
    weightedNumerator w (scaledCounts k rows) = k * weightedNumerator w rows := by
  induction rows with
  | nil => exact (Nat.mul_zero k).symm
  | cons row rest ih =>
    change w row.1 * (k * row.2) + weightedNumerator w (scaledCounts k rest) =
      k * (w row.1 * row.2 + weightedNumerator w rest)
    rw [ih, Nat.mul_add, ← mul_assoc_exact (w row.1) k row.2,
      mul_comm_exact (w row.1) k, mul_assoc_exact k (w row.1) row.2]

/-- Positive scaling preserves rational value (cross-product equality) and
positivity of the denominator. Zero scaling is intentionally excluded. -/
theorem normalized_scale {Site : Type u} [DecidableEq Site] (obs : Observable Site)
    (n k : Nat) (rows : List (Outcome Site × Nat)) (kPos : 0 < k)
    (denPos : 0 < (normalizedPair obs n rows).2) :
    let original := normalizedPair obs n rows
    let scaled := normalizedPair obs n (scaledCounts k rows)
    0 < scaled.2 ∧ original.1 * scaled.2 = scaled.1 * original.2 := by
  change 0 < normalization obs n * shotTotal (scaledCounts k rows) ∧
    weightedNumerator (observableWeight obs) rows *
      (normalization obs n * shotTotal (scaledCounts k rows)) =
    weightedNumerator (observableWeight obs) (scaledCounts k rows) *
      (normalization obs n * shotTotal rows)
  rw [shot_total_scale, weighted_numerator_scale]
  constructor
  · rw [← mul_assoc_exact, mul_comm_exact (normalization obs n) k, mul_assoc_exact]
    exact mul_pos_exact kPos denPos
  · rw [← mul_assoc_exact (normalization obs n) k (shotTotal rows),
      mul_comm_exact (normalization obs n) k, mul_assoc_exact k (normalization obs n) (shotTotal rows),
      ← mul_assoc_exact (weightedNumerator (observableWeight obs) rows) k
        (normalization obs n * shotTotal rows),
      mul_comm_exact (weightedNumerator (observableWeight obs) rows) k]

end QuantAge.ObservableNormalization

#print axioms QuantAge.ObservableNormalization.row_sum_le_length
#print axioms QuantAge.ObservableNormalization.site_weight_zero_of_absent
#print axioms QuantAge.ObservableNormalization.site_weight_le_one
#print axioms QuantAge.ObservableNormalization.observable_weight_le_normalization
#print axioms QuantAge.ObservableNormalization.shot_total_pos_iff
#print axioms QuantAge.ObservableNormalization.weighted_numerator_le
#print axioms QuantAge.ObservableNormalization.normalized_bounds
#print axioms QuantAge.ObservableNormalization.shot_total_scale
#print axioms QuantAge.ObservableNormalization.weighted_numerator_scale
#print axioms QuantAge.ObservableNormalization.normalized_scale
