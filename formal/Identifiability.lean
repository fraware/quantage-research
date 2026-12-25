import Std

/-! Scale all probabilities and coherences by a common denominator.
    The interface is arithmetic. It does not formalize the quantum model. -/
namespace QuantAge.Identifiability

def admissible (r s c x : Int) : Prop :=
  -r ≤ x ∧ x ≤ r ∧ -s ≤ c-x ∧ c-x ≤ s

theorem interval (r s c x : Int) :
    admissible r s c x ↔ max (-r) (c-s) ≤ x ∧ x ≤ min r (c+s) := by
  unfold admissible
  omega

theorem diameter (r s c x y : Int) (hx : admissible r s c x)
    (hy : admissible r s c y) : x-y ≤ 2 * min r s := by
  unfold admissible at *
  omega

theorem attained (r s : Int) (hr : 0 ≤ r) (hs : 0 ≤ s) :
    ∃ x y, admissible r s 0 x ∧ admissible r s 0 y ∧ x-y = 2 * min r s := by
  refine ⟨min r s, -(min r s), ?_⟩
  unfold admissible
  omega

-- A scalar leakage budget is attainable by independent interval variables.
def possible : List Int → Int → Prop
  | [], t => t = 0
  | r :: rs, t => ∃ u, -r ≤ u ∧ u ≤ r ∧ possible rs (t-u)

private theorem nonnegative (rs : List Int) (h : ∀ a ∈ rs, 0 ≤ a) :
    0 ≤ rs.sum := by
  induction rs with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have rest := ih (by intros b hb; exact h b (by simp [hb]))
    rw [List.sum_cons]
    omega

theorem aggregate (rs : List Int) (h : ∀ a ∈ rs, 0 ≤ a) (t : Int) :
    possible rs t ↔ -rs.sum ≤ t ∧ t ≤ rs.sum := by
  induction rs generalizing t with
  | nil => simp [possible] <;> omega
  | cons r rs ih =>
    have hr := h r (by simp)
    have ht : ∀ a ∈ rs, 0 ≤ a := by
      intro a ha
      exact h a (by simp [ha])
    have hn := nonnegative rs ht
    rw [possible, List.sum_cons]
    constructor
    · rintro ⟨u, hu, hv, hw⟩
      have := (ih ht (t-u)).mp hw
      omega
    · intro bounds
      refine ⟨max (-r) (t-rs.sum), ?_, ?_, (ih ht _).mpr ?_⟩ <;> omega

-- P is target population, C twice the target real coherence, X total parity.
theorem safe (P C X D : Int) (leak : X-C ≤ D-P) :
    2*P+X-D ≤ P+C := by omega

-- Two-sided additive allowances include model or sampling error.
theorem ordered (f g a b u v : Int) (left : f ≤ a+u) (right : b-v ≤ g)
    (test : a-b+u+v < 0) : f < g := by omega

#print axioms interval
#print axioms diameter
#print axioms attained
#print axioms aggregate
#print axioms safe
#print axioms ordered
end QuantAge.Identifiability
