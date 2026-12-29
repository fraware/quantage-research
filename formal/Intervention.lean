import Std

/-! Integer-scaled Pauli expansion. The physical interpretation of each row,
    completeness of the measurement family, and validity of a pair of states
    are separate obligations. -/
namespace QuantAge.Intervention

structure Term where
  axes : Nat
  ideal : Int
  noisy : Int

def sumRow (f : Term → Int) : List (Int × Term) → Int
  | [] => 0
  | (a,t) :: rest => a * f t + sumRow f rest

theorem indistinguishable (k : Nat) (row : List (Int × Term))
    (locality : ∀ p ∈ row, p.2.axes ≤ k)
    (same : ∀ t : Term, t.axes ≤ k → t.ideal = t.noisy) :
    sumRow Term.ideal row = sumRow Term.noisy row := by
  induction row with
  | nil => rfl
  | cons p rest ih =>
    rcases p with ⟨a,t⟩
    have eq : t.ideal = t.noisy := same t (locality (a,t) (by simp))
    have tail := ih (fun p hp => locality p (by simp [hp]))
    simp only [sumRow, eq, tail]

-- Restrict the alphabet to the supplied terms. Singleton readout is allowed.
def detects (catalog : Term → Prop) (k : Nat) : Prop :=
  ∃ row : List (Int × Term), (∀ p ∈ row, catalog p.2 ∧ p.2.axes ≤ k) ∧
    sumRow Term.ideal row ≠ sumRow Term.noisy row

theorem criterion (catalog : Term → Prop) (k : Nat) :
    detects catalog k ↔ ∃ t, catalog t ∧ t.axes ≤ k ∧ t.ideal ≠ t.noisy := by
  constructor
  · rintro ⟨row, legal, ne⟩
    apply Classical.byContradiction
    intro no
    apply ne
    clear ne
    induction row with
    | nil => rfl
    | cons p rest ih =>
      rcases p with ⟨a,t⟩
      have h := legal (a,t) (by simp)
      have eq : t.ideal = t.noisy :=
        Classical.byContradiction (fun bad => no ⟨t,h.1,h.2,bad⟩)
      have tail := ih (fun p hp => legal p (by simp [hp]))
      simp only [sumRow, eq, tail]
  · rintro ⟨t, ht, hk, ne⟩
    refine ⟨[(1,t)], ?_, ?_⟩
    · intro p hp
      simp only [List.mem_singleton] at hp
      subst p
      exact ⟨ht,hk⟩
    · simpa [sumRow] using ne

theorem minimum (catalog : Term → Prop) (d : Nat)
    (witness : ∃ t, catalog t ∧ t.axes = d ∧ t.ideal ≠ t.noisy)
    (lower : ∀ t, catalog t → t.ideal ≠ t.noisy → d ≤ t.axes) (k : Nat) :
    detects catalog k ↔ d ≤ k := by
  rw [criterion]
  constructor
  · rintro ⟨t,ct,h,ne⟩
    exact Nat.le_trans (lower t ct ne) h
  · intro h
    obtain ⟨t,ct,eq,ne⟩ := witness
    exact ⟨t,ct,eq.symm ▸ h,ne⟩

-- A common sequence of reports drives a deterministic adaptive policy along
-- the same queries. Scores and gap are expressed on one integer scale.
variable {State Query Report : Type}

def feasible (ok : State → Query → Report → Prop)
    (ask : List Report → Query) (s : State) (past : List Report) :
    List Report → Prop
  | [] => True
  | x :: xs => ok s (ask past) x ∧ feasible ok ask s (x :: past) xs

theorem commonPath (ok : State → Query → Report → Prop)
    (ask : List Report → Query) (a b : State) (past xs : List Report) :
    feasible (fun _ q r => ok a q r ∧ ok b q r) ask a past xs ↔
      feasible ok ask a past xs ∧ feasible ok ask b past xs := by
  induction xs generalizing past with
  | nil => simp [feasible]
  | cons x xs ih =>
    simp only [feasible, ih]
    exact ⟨fun h => ⟨⟨h.1.1,h.2.1⟩,⟨h.1.2,h.2.2⟩⟩,
           fun h => ⟨⟨h.1.1,h.2.1⟩,⟨h.1.2,h.2.2⟩⟩⟩

theorem adaptiveLower (ok : State → Query → Report → Prop)
    (ask : List Report → Query) (estimate : List Report → Int)
    (score : State → Int) (a b : State) (gap : Int) (xs : List Report)
    (both : feasible (fun _ q r => ok a q r ∧ ok b q r) ask a [] xs)
    (sep : 2*gap ≤ score a - score b) :
    ∃ s, feasible ok ask s [] xs ∧
      (gap ≤ score s - estimate xs ∨ gap ≤ estimate xs - score s) := by
  have h := (commonPath ok ask a b [] xs).mp both
  by_cases ha : gap ≤ score a - estimate xs
  · exact ⟨a,h.1,Or.inl ha⟩
  · exact ⟨b,h.2,Or.inr (by omega)⟩

#print axioms criterion
#print axioms minimum
#print axioms commonPath
#print axioms adaptiveLower
end QuantAge.Intervention
