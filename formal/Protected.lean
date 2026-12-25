import Std

/-!
Decision trees for induced-edge queries. A live graph is a predicate on
ordered pairs with one orientation per edge. The proofs need looplessness
only, so they also hold without finiteness. The value none represents the
isolated auxiliary label (no constraint). A leaf can be decoded exactly
when at most one candidate reaches it. Empty branches are harmless.
-/
namespace QuantAge.Protected

variable {V : Type}
abbrev Family (V : Type) := V × V → Prop
abbrev Mask (V : Type) := V → Prop

def Simple (F : Family V) := ∀ e, F e → e.1 ≠ e.2
def Single (F : Family V) := ∀ e f, F e → F f → e = f
def inside (Q : Mask V) (e : V × V) := Q e.1 ∧ Q e.2
def cut (F : Family V) (Q : Mask V) : Family V := fun e => F e ∧ inside Q e
def rest (F A : Family V) : Family V := fun e => F e ∧ ¬ A e
def ends (A : Family V) : Mask V := fun v => ∃ e, A e ∧ (e.1 = v ∨ e.2 = v)

def boundary (F : Family V) (S : Mask V) (v : V) :=
  ¬ S v ∧ ∃ e, F e ∧ ((e.1 = v ∧ S e.2) ∨ (e.2 = v ∧ S e.1))

def requires (d : Option V) (Q : Mask V) := ∀ v, d = some v → Q v
def allowed (d : Option V) (F A : Family V) :=
  ∀ v, d = some v → ¬ boundary F (ends A) v

theorem endpoints_sub (F : Family V) (Q : Mask V) (v : V)
    (h : ends (cut F Q) v) : Q v := by
  obtain ⟨e, ⟨_, a, b⟩, h⟩ := h
  rcases h with h | h
  · exact h ▸ a
  · exact h ▸ b

theorem induced_cut (F : Family V) (Q : Mask V) :
    cut F (ends (cut F Q)) = cut F Q := by
  funext e
  apply propext
  constructor
  · rintro ⟨m, a, b⟩
    exact ⟨m, endpoints_sub F Q _ a, endpoints_sub F Q _ b⟩
  · intro h
    exact ⟨h.1, ⟨e, h, Or.inl rfl⟩, ⟨e, h, Or.inr rfl⟩⟩

theorem admissible_cut (d : Option V) (F : Family V) (Q : Mask V)
    (hq : requires d Q) : allowed d F (cut F Q) := by
  intro v hv h
  obtain ⟨out, e, m, side⟩ := h
  apply out
  refine ⟨e, ⟨m, ?_⟩, ?_⟩
  · rcases side with ⟨eq,b⟩ | ⟨eq,a⟩
    · exact ⟨eq.symm ▸ hq v hv, endpoints_sub F Q _ b⟩
    · exact ⟨endpoints_sub F Q _ a, eq.symm ▸ hq v hv⟩
  · exact side.imp And.left And.left

/-- Adding the one protected endpoint creates no new edges exactly
    when it lies outside the outer vertex boundary. -/
theorem realizable (d : Option V) (F A : Family V) (hs : Simple F) :
    (∃ Q, requires d Q ∧ cut F Q = A) ↔
      cut F (ends A) = A ∧ allowed d F A := by
  constructor
  · rintro ⟨Q, hq, rfl⟩
    exact ⟨induced_cut F Q, admissible_cut d F Q hq⟩
  · rintro ⟨hind, ok⟩
    refine ⟨fun v => ends A v ∨ d = some v, fun _ h => Or.inr h, ?_⟩
    funext e
    apply propext
    constructor
    · rintro ⟨m, a, b⟩
      have h : inside (ends A) e := by
        rcases a with a | a <;> rcases b with b | b
        · exact ⟨a,b⟩
        · exact ⟨a, Classical.byContradiction (fun h =>
            ok _ b ⟨h, e, m, Or.inr ⟨rfl,a⟩⟩)⟩
        · exact ⟨Classical.byContradiction (fun h =>
            ok _ a ⟨h, e, m, Or.inl ⟨rfl,b⟩⟩), b⟩
        · exact False.elim (hs e m (Option.some.inj (a.symm.trans b)))
      exact (congrFun hind e).mp ⟨m,h⟩
    · intro h
      exact ⟨((congrFun hind e).mpr h).1,
             Or.inl ⟨e,h,Or.inl rfl⟩, Or.inl ⟨e,h,Or.inr rfl⟩⟩

inductive Tree (V : Type) where
  | leaf
  | ask (Q : Mask V) (yes no : Tree V)

def height : Tree V → Nat
  | .leaf => 0
  | .ask _ y n => max (height y) (height n) + 1

def works (d : Option V) : Tree V → Family V → Prop
  | .leaf, F => Single F
  | .ask Q y n, F => requires d Q ∧ works d y (cut F Q) ∧ works d n (rest F (cut F Q))

def feasible (d : Option V) (h : Nat) (F : Family V) :=
  ∃ t, height t ≤ h ∧ works d t F

/-- Unpruned recurrence on induced edge sets, with no quantification over
    queries or trees. Empty and full induced subsets may cost a wasted step. -/
def region (d : Option V) : Nat → Family V → Prop
  | 0, F => Single F
  | h+1, F => Single F ∨ ∃ A, cut F (ends A) = A ∧ allowed d F A ∧
                    region d h A ∧ region d h (rest F A)

theorem characterization (d : Option V) (h : Nat) (F : Family V) (hs : Simple F) :
    region d h F ↔ feasible d h F := by
  induction h generalizing F with
  | zero =>
    constructor
    · intro m
      exact ⟨.leaf, Nat.le_refl _, m⟩
    · rintro ⟨t, ht, m⟩
      cases t with
      | leaf => exact m
      | ask => simp [height] at ht
  | succ h ih =>
    rw [region]
    constructor
    · rintro (m | ⟨A, ind, ok, y, n⟩)
      · exact ⟨.leaf, Nat.zero_le _, m⟩
      obtain ⟨Q,hq,eq⟩ := (realizable d F A hs).mpr ⟨ind,ok⟩
      subst A
      obtain ⟨ty,hy,wy⟩ := (ih (cut F Q) (fun e he => hs e he.1)).mp y
      obtain ⟨tn,hn,wn⟩ := (ih (rest F (cut F Q)) (fun e he => hs e he.1)).mp n
      refine ⟨.ask Q ty tn, ?_, ?_⟩
      · simp only [height]
        omega
      · rw [works]
        exact ⟨hq,wy,wn⟩
    · rintro ⟨t, ht, m⟩
      cases t with
      | leaf => exact Or.inl m
      | ask Q ty tn =>
        simp only [height] at ht
        rw [works] at m
        refine Or.inr ⟨cut F Q, induced_cut F Q, admissible_cut d F Q m.1, ?_, ?_⟩
        · apply (ih (cut F Q) (fun e he => hs e he.1)).mpr
          exact ⟨ty, by omega, m.2.1⟩
        · apply (ih (rest F (cut F Q)) (fun e he => hs e he.1)).mpr
          exact ⟨tn, by omega, m.2.2⟩

/-- At any given unrestricted optimum, strict loss is decided by
    membership in a recursively computed region. No plus-one assumption. -/
theorem strict_loss (v : V) (h : Nat) (F : Family V) (hs : Simple F) :
    (feasible none h F ∧ ¬ feasible (some v) h F) ↔
    (region none h F ∧ ¬ region (some v) h F) := by
  rw [characterization none h F hs, characterization (some v) h F hs]

#print axioms realizable
#print axioms characterization
#print axioms strict_loss

end QuantAge.Protected
