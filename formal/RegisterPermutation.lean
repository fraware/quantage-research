import ObservableProbes

namespace QuantAge.RegisterPermutation

open QuantAge.ObservableProbes

universe u

/-- A decoded measurement row couples a stable site identifier to its bit.
A valid physical register contains each site exactly once. The permutation
results hold even for repeated identifiers, but the named-site weights have
the physical population interpretation only under that validity condition. -/
abbrev Outcome (Site : Type u) := List (Site × Bool)

/-- Sum a row-local weight over a decoded outcome. -/
def rowSum {Site : Type u} (w : Site × Bool → Nat) : Outcome Site → Nat
  | [] => 0
  | row :: rest => w row + rowSum w rest

/-- Reordering complete (identifier, bit) pairs preserves every additive
row-local quantity. No claim is made about the correctness of decoding. -/
theorem row_sum_perm {Site : Type u} (w : Site × Bool → Nat)
    {a b : Outcome Site} (h : a.Perm b) : rowSum w a = rowSum w b := by
  induction h with
  | nil => rfl
  | cons x _ ih => exact congrArg (fun n => w x + n) ih
  | swap x y rest =>
    change w y + (w x + rowSum w rest) = w x + (w y + rowSum w rest)
    exact Nat.add_left_comm _ _ _
  | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂

inductive Observable (Site : Type u) where
  | density
  | population (site : Site)
  | coexcitation (first second : Site)

/-- Count excited rows with the requested identity. For unique site IDs this
is a binary indicator (and the site must be present for a valid contract). -/
def siteWeight {Site : Type u} [DecidableEq Site] (site : Site)
    (rows : Outcome Site) : Nat :=
  rowSum (fun row => if row.1 = site ∧ row.2 = true then 1 else 0) rows

/-- Integer per-shot weights for the three declarative observable families.
Density still needs division by the positive register size. The pair case
assumes distinct named sites for the physical coexcitation interpretation. -/
def observableWeight {Site : Type u} [DecidableEq Site] :
    Observable Site → Outcome Site → Nat
  | .density, rows => rowSum (fun row => if row.2 then 1 else 0) rows
  | .population site, rows => siteWeight site rows
  | .coexcitation first second, rows => siteWeight first rows * siteWeight second rows

/-- A consistent permutation preserves all three per-shot weights. -/
theorem observable_weight_perm {Site : Type u} [DecidableEq Site]
    (obs : Observable Site) {a b : Outcome Site} (h : a.Perm b) :
    observableWeight obs a = observableWeight obs b := by
  cases obs with
  | density => exact row_sum_perm _ h
  | population site => exact row_sum_perm _ h
  | coexcitation first second =>
    change siteWeight first a * siteWeight second a =
      siteWeight first b * siteWeight second b
    have hf : siteWeight first a = siteWeight first b := row_sum_perm _ h
    have hs : siteWeight second a = siteWeight second b := row_sum_perm _ h
    rw [hf, hs]

/-- Transport every decoded outcome while preserving its count. The same
integer numerator and shot total result for any histogram. For nonempty
valid fixed-size registers the density normalization is unchanged as well,
by `List.Perm.length_eq`. This models reordering, not backend bit ordering,
histogram parsing, count aggregation, or floating-point execution. -/
theorem exact_estimator_perm {Site : Type u} [DecidableEq Site]
    (obs : Observable Site) (reencode : Outcome Site → Outcome Site)
    (consistent : ∀ outcome : Outcome Site, outcome.Perm (reencode outcome))
    (rows : List (Outcome Site × Nat)) :
    exactEstimator (observableWeight obs) rows =
      exactEstimator (observableWeight obs)
        (rows.map (fun row => (reencode row.1, row.2))) := by
  have nums : weightedNumerator (observableWeight obs) rows =
      weightedNumerator (observableWeight obs)
        (rows.map (fun row => (reencode row.1, row.2))) := by
    induction rows with
    | nil => rfl
    | cons row rest ih =>
      simp only [List.map_cons, weightedNumerator]
      rw [← observable_weight_perm obs (consistent row.1), ih]
  have shots : shotTotal rows =
      shotTotal (rows.map (fun row => (reencode row.1, row.2))) := by
    clear nums
    induction rows with
    | nil => rfl
    | cons row rest ih =>
      simp only [List.map_cons, shotTotal]
      rw [ih]
  change (weightedNumerator (observableWeight obs) rows, shotTotal rows) =
    (weightedNumerator (observableWeight obs)
      (rows.map (fun row => (reencode row.1, row.2))),
      shotTotal (rows.map (fun row => (reencode row.1, row.2))))
  rw [nums, shots]

/-- Asymmetric three-site witness: changing the order from [0,1,2] to [0,2,1]
while leaving raw bits 110 unchanged corrupts named-site semantics, even
though density agrees. The correctly reordered bits would be 101. -/
theorem stale_bits_counterexample :
    let original : Outcome Nat := [(0, true), (1, true), (2, false)]
    let stale : Outcome Nat := [(0, true), (2, true), (1, false)]
    observableWeight .density original = observableWeight .density stale ∧
    observableWeight (.population 1) original ≠ observableWeight (.population 1) stale ∧
    observableWeight (.coexcitation 0 1) original ≠
      observableWeight (.coexcitation 0 1) stale := by
  decide

end QuantAge.RegisterPermutation

#print axioms QuantAge.RegisterPermutation.row_sum_perm
#print axioms QuantAge.RegisterPermutation.observable_weight_perm
#print axioms QuantAge.RegisterPermutation.exact_estimator_perm
#print axioms QuantAge.RegisterPermutation.stale_bits_counterexample
