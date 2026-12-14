import Std

namespace QuantAge.ObservableProbes

universe u v

/-- A count histogram is represented by a list of (outcome, multiplicity) rows.
Duplicate outcomes are allowed in this mathematical model; no parsing or SDK
semantics are assumed. -/
def shotTotal {α : Type u} : List (α × Nat) → Nat
  | [] => 0
  | row :: rest => row.2 + shotTotal rest

/-- The current handoff challenges have one or four shots. Any reference
callback with an alternative value at a two-shot input admits a competing
callback that agrees on every input of any other shot total. This theorem is
about unrestricted functions, not the execution of candidate Python. -/
theorem two_shot_blind_spot {α : Type u} {β : Type v}
    (reference : List (α × Nat) → β) (outcome : α) (other : β)
    (different : other ≠ reference [(outcome, 2)]) :
    ∃ candidate : List (α × Nat) → β,
      (∀ rows, shotTotal rows ≠ 2 → candidate rows = reference rows) ∧
      candidate [(outcome, 2)] ≠ reference [(outcome, 2)] := by
  refine ⟨fun rows => if shotTotal rows = 2 then other else reference rows, ?_, ?_⟩
  · intro rows h
    exact if_neg h
  · have h : shotTotal [(outcome, 2)] = 2 := rfl
    exact fun eq => different ((if_pos h).symm.trans eq)

/-- The zero reference and an alternative value one give a concrete instance
of the blind spot; these scalar values are also exactly representable floats. -/
example {α : Type u} (outcome : α) :
    ∃ candidate : List (α × Nat) → Nat,
      (∀ rows, shotTotal rows ≠ 2 → candidate rows = 0) ∧
      candidate [(outcome, 2)] ≠ 0 :=
  two_shot_blind_spot (fun _ => 0) outcome 1 (Nat.succ_ne_zero 0)

/-- Exact integer numerator of a count-weighted observable. -/
def weightedNumerator {α : Type u} (weight : α → Nat) :
    List (α × Nat) → Nat
  | [] => 0
  | row :: rest => weight row.1 * row.2 + weightedNumerator weight rest

/-- Unreduced numerator and denominator, not a quotient or floating-point
value. Interpret as a ratio only for positive total shots; a shared additional
positive normalization factor (e.g. site count) may be applied separately. -/
def exactEstimator {α : Type u} (weight : α → Nat)
    (rows : List (α × Nat)) : Nat × Nat :=
  (weightedNumerator weight rows, shotTotal rows)

/-- Within the exact count-weighted estimator family, agreement on every
singleton unit-count histogram implies identical numerator/denominator pairs
on every histogram. Family membership and exact basis equality are hypotheses,
not consequences of finite tests of arbitrary or floating-point callbacks. -/
theorem exact_estimator_eq_of_basis {α : Type u} (w v : α → Nat)
    (basis : ∀ b, exactEstimator w [(b, 1)] = exactEstimator v [(b, 1)])
    (rows : List (α × Nat)) : exactEstimator w rows = exactEstimator v rows := by
  have weights : ∀ b, w b = v b := by
    intro b
    have h := congrArg Prod.fst (basis b)
    change w b * 1 + 0 = v b * 1 + 0 at h
    simpa only [Nat.mul_one, Nat.add_zero] using h
  have nums : weightedNumerator w rows = weightedNumerator v rows := by
    induction rows with
    | nil => rfl
    | cons row rest ih =>
      change w row.1 * row.2 + weightedNumerator w rest =
        v row.1 * row.2 + weightedNumerator v rest
      rw [weights row.1, ih]
  exact congrArg (fun n => (n, shotTotal rows)) nums

end QuantAge.ObservableProbes

#print axioms QuantAge.ObservableProbes.two_shot_blind_spot
#print axioms QuantAge.ObservableProbes.exact_estimator_eq_of_basis
