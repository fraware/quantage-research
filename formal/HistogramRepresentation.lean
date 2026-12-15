import ObservableNormalization

namespace QuantAge.HistogramRepresentation

open QuantAge.ObservableProbes

universe u

/-- Sum of per-shot weights in an uncompressed sequence of outcomes. -/
def streamWeight {α : Type u} (w : α → Nat) : List α → Nat
  | [] => 0
  | a :: rest => w a + streamWeight w rest

/-- Mathematical expansion only: this can allocate a list proportional to
shot mass, so it is not an implementation recommendation for large counts. -/
def repeatOutcome {α : Type u} (a : α) : Nat → List α
  | 0 => []
  | n + 1 => a :: repeatOutcome a n

def expand {α : Type u} : List (α × Nat) → List α
  | [] => []
  | row :: rest => repeatOutcome row.1 row.2 ++ expand rest

private theorem stream_weight_append {α : Type u} (w : α → Nat) (xs ys : List α) :
    streamWeight w (xs ++ ys) = streamWeight w xs + streamWeight w ys := by
  induction xs with
  | nil => exact (Nat.zero_add _).symm
  | cons a rest ih =>
    change w a + streamWeight w (rest ++ ys) = (w a + streamWeight w rest) + streamWeight w ys
    rw [ih, Nat.add_assoc]

private theorem repeat_weight {α : Type u} (w : α → Nat) (a : α) (n : Nat) :
    streamWeight w (repeatOutcome a n) = w a * n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change w a + streamWeight w (repeatOutcome a n) = w a * n + w a
    rw [ih]
    exact Nat.add_comm _ _

private theorem repeat_length {α : Type u} (a : α) (n : Nat) :
    (repeatOutcome a n).length = n := by
  induction n with
  | zero => rfl
  | succ n ih => exact congrArg Nat.succ ih

private theorem append_length_exact {α : Type u} (xs ys : List α) :
    (xs ++ ys).length = xs.length + ys.length := by
  induction xs with
  | nil => exact (Nat.zero_add _).symm
  | cons a rest ih =>
    change (rest ++ ys).length + 1 = (rest.length + 1) + ys.length
    rw [ih]
    calc
      (rest.length + ys.length) + 1 = rest.length + (ys.length + 1) := Nat.add_assoc _ _ _
      _ = rest.length + (1 + ys.length) := congrArg (fun x => rest.length + x) (Nat.add_comm _ _)
      _ = (rest.length + 1) + ys.length := (Nat.add_assoc _ _ _).symm

/-- Expansion preserves the exact weighted numerator. -/
theorem expanded_weight {α : Type u} (w : α → Nat) (rows : List (α × Nat)) :
    streamWeight w (expand rows) = weightedNumerator w rows := by
  induction rows with
  | nil => rfl
  | cons row rest ih =>
    change streamWeight w (repeatOutcome row.1 row.2 ++ expand rest) =
      w row.1 * row.2 + weightedNumerator w rest
    rw [stream_weight_append, repeat_weight, ih]

/-- Expansion preserves the exact shot total, including zero-count rows. -/
theorem expanded_length {α : Type u} (rows : List (α × Nat)) :
    (expand rows).length = shotTotal rows := by
  induction rows with
  | nil => rfl
  | cons row rest ih =>
    change (repeatOutcome row.1 row.2 ++ expand rest).length = row.2 + shotTotal rest
    rw [append_length_exact, repeat_length, ih]

/-- Count-weighted and expanded-shot representations yield exactly the same
unreduced numerator and shot total. For positive shot mass, division by the
same additional positive normalization factor preserves rational value. -/
theorem expand_correct {α : Type u} (w : α → Nat) (rows : List (α × Nat)) :
    exactEstimator w rows = (streamWeight w (expand rows), (expand rows).length) := by
  change (weightedNumerator w rows, shotTotal rows) = _
  rw [expanded_weight, expanded_length]

/-- Insert a count, merging with the first equal outcome if present. -/
def insertCount {α : Type u} [DecidableEq α] (a : α) (count : Nat) :
    List (α × Nat) → List (α × Nat)
  | [] => [(a, count)]
  | row :: rest =>
    if row.1 = a then (row.1, row.2 + count) :: rest
    else row :: insertCount a count rest

/-- Insertion adds exactly the weight of the inserted multiplicity. -/
theorem insert_count_weight {α : Type u} [DecidableEq α] (w : α → Nat)
    (a : α) (count : Nat) (rows : List (α × Nat)) :
    weightedNumerator w (insertCount a count rows) =
      w a * count + weightedNumerator w rows := by
  induction rows with
  | nil => rfl
  | cons row rest ih =>
    change weightedNumerator w (if row.1 = a then (row.1, row.2 + count) :: rest
      else row :: insertCount a count rest) = w a * count + (w row.1 * row.2 + weightedNumerator w rest)
    by_cases h : row.1 = a
    · rw [if_pos h]
      change w row.1 * (row.2 + count) + weightedNumerator w rest =
        w a * count + (w row.1 * row.2 + weightedNumerator w rest)
      rw [Nat.mul_add, h, Nat.add_assoc]
      exact Nat.add_left_comm _ _ _
    · rw [if_neg h]
      change w row.1 * row.2 + weightedNumerator w (insertCount a count rest) =
        w a * count + (w row.1 * row.2 + weightedNumerator w rest)
      rw [ih]
      exact Nat.add_left_comm _ _ _

/-- Insertion adds exactly the inserted shot count, even if it is zero. -/
theorem insert_count_shots {α : Type u} [DecidableEq α]
    (a : α) (count : Nat) (rows : List (α × Nat)) :
    shotTotal (insertCount a count rows) = count + shotTotal rows := by
  induction rows with
  | nil => rfl
  | cons row rest ih =>
    change shotTotal (if row.1 = a then (row.1, row.2 + count) :: rest
      else row :: insertCount a count rest) = count + (row.2 + shotTotal rest)
    by_cases h : row.1 = a
    · rw [if_pos h]
      change (row.2 + count) + shotTotal rest = count + (row.2 + shotTotal rest)
      rw [Nat.add_assoc]
      exact Nat.add_left_comm _ _ _
    · rw [if_neg h]
      change row.2 + shotTotal (insertCount a count rest) = count + (row.2 + shotTotal rest)
      rw [ih]
      exact Nat.add_left_comm _ _ _

/-- Coalesce equal outcomes in a histogram. Canonical ordering and uniqueness
of the output keys are not asserted by the preservation theorem below. -/
def aggregate {α : Type u} [DecidableEq α] : List (α × Nat) → List (α × Nat)
  | [] => []
  | row :: rest => insertCount row.1 row.2 (aggregate rest)

/-- Duplicate-outcome aggregation preserves the exact estimator pair for
arbitrary natural weights, even for zero-mass histograms (undefined ratios).
This proves the Lean algorithm, not refinement of a Python dictionary. -/
theorem aggregate_correct {α : Type u} [DecidableEq α] (w : α → Nat)
    (rows : List (α × Nat)) : exactEstimator w (aggregate rows) = exactEstimator w rows := by
  induction rows with
  | nil => rfl
  | cons row rest ih =>
    have hw : weightedNumerator w (aggregate rest) = weightedNumerator w rest := congrArg Prod.fst ih
    have hs : shotTotal (aggregate rest) = shotTotal rest := congrArg Prod.snd ih
    change (weightedNumerator w (insertCount row.1 row.2 (aggregate rest)),
      shotTotal (insertCount row.1 row.2 (aggregate rest))) =
      (w row.1 * row.2 + weightedNumerator w rest, row.2 + shotTotal rest)
    rw [insert_count_weight, insert_count_shots, hw, hs]

/-- Direct composition: compressed and expanded representations agree. -/
theorem aggregate_expand_correct {α : Type u} [DecidableEq α] (w : α → Nat)
    (rows : List (α × Nat)) :
    exactEstimator w (aggregate rows) = (streamWeight w (expand rows), (expand rows).length) :=
  (aggregate_correct w rows).trans (expand_correct w rows)

end QuantAge.HistogramRepresentation

#print axioms QuantAge.HistogramRepresentation.expanded_weight
#print axioms QuantAge.HistogramRepresentation.expanded_length
#print axioms QuantAge.HistogramRepresentation.expand_correct
#print axioms QuantAge.HistogramRepresentation.insert_count_weight
#print axioms QuantAge.HistogramRepresentation.insert_count_shots
#print axioms QuantAge.HistogramRepresentation.aggregate_correct
#print axioms QuantAge.HistogramRepresentation.aggregate_expand_correct
