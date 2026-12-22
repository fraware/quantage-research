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

end QuantAge.CheckedMeasurement

#print axioms QuantAge.CheckedMeasurement.decodeAll
#print axioms QuantAge.CheckedMeasurement.estimate
#print axioms QuantAge.CheckedMeasurement.decoded_invariants
#print axioms QuantAge.CheckedMeasurement.accepted_bounds
