import MeasurementDecoder

namespace QuantAge.CheckedMeasurement

open QuantAge.ObservableProbes QuantAge.RegisterPermutation
open QuantAge.ObservableNormalization QuantAge.MeasurementDecoder

abbrev Raw := List (List Char × Nat)
abbrev Rows := List (Outcome String × Nat)

private def prepend (n : Nat) (entry : Option (Outcome String)) (tail : Option Rows) :
    Option Rows :=
  match entry with
  | none => none
  | some row =>
    match tail with
    | none => none
    | some rows => some ((row, n) :: rows)

/-- Reject the whole histogram on a malformed key, even at zero multiplicity. -/
def decodeAll (sites : List String) : Raw → Option Rows
  | [] => some []
  | (key, n) :: rest =>
    prepend n (decode sites key) (decodeAll sites rest)


theorem decoded_invariants (sites : List String) (raw : Raw) (rows : Rows)
    (h : decodeAll sites raw = some rows) :
    shotTotal rows = shotTotal raw ∧ ∀ r ∈ rows, r.1.map Prod.fst = sites := by
  induction raw generalizing rows with
  | nil =>
    change some [] = some rows at h
    cases h
    exact ⟨rfl, fun _ m => nomatch m⟩
  | cons item rest ih =>
    obtain ⟨key, n⟩ := item
    change prepend n (decode sites key) (decodeAll sites rest) = some rows at h
    cases hd : decode sites key with
    | none => rw [hd] at h; cases h
    | some row =>
      rw [hd] at h
      cases ht : decodeAll sites rest with
      | none => rw [ht] at h; cases h
      | some tail =>
        rw [ht] at h
        change some ((row, n) :: tail) = some rows at h
        cases h
        obtain ⟨mass, aligned⟩ := ih tail ht
        refine ⟨congrArg (n + ·) mass, ?_⟩
        intro r mem
        cases mem with
        | head => exact (decode_sound sites key row hd).1
        | tail _ m => exact aligned r m

instance (sites : List String) (obs : Observable String) :
    Decidable (ValidObservable sites obs) := by
  cases obs <;> unfold ValidObservable <;> infer_instance

/-- Typed domain. Counts are natural numbers and the observable has fixed arity. -/
def estimate (sites : List String) (obs : Observable String) (raw : Raw)
    [Decidable sites.Nodup] [Decidable (ValidObservable sites obs)] :
    Option (Nat × Nat) :=
  if sites ≠ [] ∧ sites.Nodup ∧ sites.length ≤ 4 ∧
      ValidObservable sites obs ∧ 0 < shotTotal raw then
    match decodeAll sites raw with
    | none => none
    | some rows => some (normalizedPair obs sites.length rows)
  else none

theorem accepted_bounds (sites : List String) (obs : Observable String) (raw : Raw)
    [Decidable sites.Nodup] [Decidable (ValidObservable sites obs)]
    (p : Nat × Nat) (h : estimate sites obs raw = some p) :
    ValidRegister sites ∧ sites.length ≤ 4 ∧ ValidObservable sites obs ∧
      0 < p.2 ∧ p.1 ≤ p.2 := by
  unfold estimate at h
  cases (inferInstance : Decidable (sites ≠ [] ∧ sites.Nodup ∧ sites.length ≤ 4 ∧
      ValidObservable sites obs ∧ 0 < shotTotal raw)) with
  | isTrue checks =>
    rw [if_pos checks] at h
    obtain ⟨ne, nd, small, valid, positive⟩ := checks
    cases hd : decodeAll sites raw with
    | none => rw [hd] at h; cases h
    | some rows =>
      rw [hd] at h
      change some (normalizedPair obs sites.length rows) = some p at h
      cases h
      obtain ⟨mass, aligned⟩ := decoded_invariants sites raw rows hd
      rw [← mass] at positive
      exact ⟨⟨ne, nd⟩, small, valid,
        normalized_bounds sites obs rows ⟨ne, nd⟩ aligned positive⟩
  | isFalse checks =>
    rw [if_neg checks] at h
    cases h

open QuantAge.HistogramRepresentation

def encodeAll : Rows → Raw
  | [] => []
  | (row, n) :: rest => (encodeBits row, n) :: encodeAll rest

/-- Count and row order are retained, including duplicates and zero counts. -/
theorem decode_all_complete (sites : List String) (rows : Rows)
    (aligned : ∀ r ∈ rows, r.1.map Prod.fst = sites) :
    decodeAll sites (encodeAll rows) = some rows := by
  induction rows with
  | nil => rfl
  | cons item rest ih =>
    obtain ⟨row, n⟩ := item
    have order : row.map Prod.fst = sites := aligned _ List.mem_cons_self
    have hd := decode_complete row
    rw [order] at hd
    have ht := ih (fun r m => aligned r (List.mem_cons_of_mem _ m))
    change prepend n (decode sites (encodeBits row))
      (decodeAll sites (encodeAll rest)) = _
    rw [hd, ht]
    rfl

theorem reencode_exact (sites : List String) (raw : Raw) (rows : Rows)
    (h : decodeAll sites raw = some rows) : encodeAll rows = raw := by
  induction raw generalizing rows with
  | nil =>
    change some [] = some rows at h
    cases h
    rfl
  | cons item rest ih =>
    obtain ⟨key, n⟩ := item
    change prepend n (decode sites key) (decodeAll sites rest) = some rows at h
    cases hd : decode sites key with
    | none => rw [hd] at h; cases h
    | some row =>
      rw [hd] at h
      cases ht : decodeAll sites rest with
      | none => rw [ht] at h; cases h
      | some tail =>
        rw [ht] at h
        change some ((row, n) :: tail) = some rows at h
        cases h
        change (encodeBits row, n) :: encodeAll tail = _
        rw [(decode_sound sites key row hd).2, ih tail ht]

def shotPair (sites : List String) (obs : Observable String) (rows : Rows) : Nat × Nat :=
  (streamWeight (observableWeight obs) (expand rows),
   normalization obs sites.length * (expand rows).length)

/-- Exact equality before rational reduction. No expansion at runtime. -/
theorem compressed_eq_shots (sites : List String) (obs : Observable String) (rows : Rows) :
    normalizedPair obs sites.length rows = shotPair sites obs rows := by
  unfold normalizedPair shotPair
  rw [expanded_weight, expanded_length]

/-- Characterize acceptance and the exact answer in both directions. -/
theorem estimate_iff_shots (sites : List String) (obs : Observable String) (raw : Raw)
    [Decidable sites.Nodup] [Decidable (ValidObservable sites obs)] (p : Nat × Nat) :
    estimate sites obs raw = some p ↔
      ValidRegister sites ∧ sites.length ≤ 4 ∧ ValidObservable sites obs ∧
      ∃ rows : Rows, (∀ r ∈ rows, r.1.map Prod.fst = sites) ∧
        encodeAll rows = raw ∧ 0 < shotTotal rows ∧ shotPair sites obs rows = p := by
  constructor
  · intro h
    have checks := (accepted_bounds sites obs raw p h)
    refine ⟨checks.1, checks.2.1, checks.2.2.1, ?_⟩
    unfold estimate at h
    cases (inferInstance : Decidable (sites ≠ [] ∧ sites.Nodup ∧ sites.length ≤ 4 ∧
        ValidObservable sites obs ∧ 0 < shotTotal raw)) with
    | isFalse no => rw [if_neg no] at h; cases h
    | isTrue yes =>
      rw [if_pos yes] at h
      cases hd : decodeAll sites raw with
      | none => rw [hd] at h; cases h
      | some rows =>
        rw [hd] at h
        change some (normalizedPair obs sites.length rows) = some p at h
        cases h
        obtain ⟨mass, aligned⟩ := decoded_invariants sites raw rows hd
        refine ⟨rows, aligned, reencode_exact sites raw rows hd, ?_,
          (compressed_eq_shots sites obs rows).symm⟩
        rw [mass]
        exact yes.2.2.2.2
  · rintro ⟨valid, size, allowed, rows, aligned, encoded, positive, result⟩
    have hd := decode_all_complete sites rows aligned
    rw [encoded] at hd
    rw [(decoded_invariants sites raw rows hd).1] at positive
    unfold estimate
    rw [if_pos ⟨valid.1, valid.2, size, allowed, positive⟩, hd]
    exact congrArg some ((compressed_eq_shots sites obs rows).trans result)

end QuantAge.CheckedMeasurement

#print axioms QuantAge.CheckedMeasurement.decodeAll
#print axioms QuantAge.CheckedMeasurement.estimate
#print axioms QuantAge.CheckedMeasurement.decoded_invariants
#print axioms QuantAge.CheckedMeasurement.accepted_bounds
#print axioms QuantAge.CheckedMeasurement.decode_all_complete
#print axioms QuantAge.CheckedMeasurement.reencode_exact
#print axioms QuantAge.CheckedMeasurement.compressed_eq_shots
#print axioms QuantAge.CheckedMeasurement.estimate_iff_shots
