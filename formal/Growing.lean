import Std
namespace QuantAge.Growing

/-!
The parameters of R are the looped clique size a and the independent size b.
A certificate describes a finite decomposition by two explicit cuts. Its only
nontrivial terminal forms are a clique with factor-two slack and a complete
rectangle. Interpretation in a concrete query model is conditional on Rules.
-/
def tri : Nat → Nat
  | 0 => 0
  | n+1 => tri n + (n+1)

def mass (a b : Nat) := tri a + a*b
def pot (a b h : Nat) := tri a + a*(b + 3*h)

theorem tri_add (x z : Nat) : tri (x+z) = tri x + tri z + x*z := by
  induction z with
  | zero => simp [tri]
  | succ z ih =>
    rw [Nat.add_succ, tri, ih, tri, Nat.mul_succ]
    omega

theorem twice (a : Nat) : 2*tri a = a*(a+1) := by
  induction a with
  | zero => rfl
  | succ n ih =>
    rw [tri, Nat.mul_add, ih, Nat.succ_mul n (n+1+1), Nat.mul_succ n (n+1)]
    omega

theorem step (x b h : Nat) :
    pot (x+1) b h = pot x b h + (x+1+b+3*h) := by
  unfold pot
  rw [tri, Nat.succ_mul]
  omega

theorem both_sum (x z b h : Nat) :
    pot x b h + pot z (b+x) h + 3*(x+z) = pot (x+z) b (h+1) := by
  simp only [pot, tri_add, Nat.mul_add, Nat.add_mul, Nat.mul_one,
    Nat.mul_comm z x, Nat.mul_comm x 3, Nat.mul_comm z 3] <;> omega

theorem shave_sum (a y q h : Nat) :
    pot a y h + a*q + 3*a = pot a (y+q) (h+1) := by
  simp only [pot, Nat.mul_add, Nat.mul_one, Nat.mul_comm a 3] <;> omega

theorem last_fit (P : Nat → Prop) (h0 : P 0) (n : Nat) :
    ∃ k, k ≤ n ∧ P k ∧ (k < n → ¬ P (k+1)) := by
  induction n with
  | zero => exact ⟨0, Nat.le_refl _, h0, by omega⟩
  | succ n ih =>
    by_cases hz : P (n+1)
    · exact ⟨n+1, Nat.le_refl _, hz, by omega⟩
    obtain ⟨k,le,hk,over⟩ := ih
    refine ⟨k, by omega, hk, ?_⟩
    intro _
    by_cases he : k = n
    · subst k
      exact hz
    · exact over (by omega)

theorem increment_bound (a b h B : Nat)
    (bud : pot a b (h+1) ≤ 2*B) (large : B < 2*tri a) :
    a + b + 3*h ≤ 3*a := by
  unfold pot at bud
  have eq : a * (2*(b + 3*(h+1))) < a * (3*(a+1)) := by
    rw [Nat.mul_left_comm a 2, Nat.mul_left_comm a 3, ← twice]
    omega
  have aux : 2*(b + 3*(h+1)) < 3*(a+1) := by
    apply Nat.lt_of_not_ge
    intro bad
    exact (Nat.not_le_of_lt eq) (Nat.mul_le_mul_left a bad)
  omega

inductive Cert : Nat → Nat → Nat → Prop where
  | single {a b h} : mass a b ≤ 1 → Cert a b h
  | clique {a h} : 2*tri a ≤ 2^h → Cert a 0 h
  | shave {a y q h} : Cert a y h → a*q ≤ 2^h → Cert a (y+q) (h+1)
  | both {x z b h} : Cert x b h → Cert z (b+x) h → Cert (x+z) b (h+1)

/-- Induction with an additive reserve per universal vertex per level. -/
theorem complete (h a b : Nat) (bud : pot a b h ≤ 2^h) : Cert a b h := by
  induction h generalizing a b with
  | zero =>
    apply Cert.single
    simpa [mass, pot] using bud
  | succ h ih =>
    rw [Nat.pow_succ, Nat.mul_comm (2^h) 2] at bud
    by_cases small : 2*tri a ≤ 2^h
    · obtain ⟨q,hq,fit,over⟩ :=
        last_fit (fun k => a*k ≤ 2^h) (by simp) b
      let y := b-q
      have hy : y+q = b := by unfold y; omega
      rw [← hy] at bud ⊢
      refine Cert.shave ?_ fit
      by_cases zero : y = 0
      · rw [zero]
        exact Cert.clique small
      · have out : ¬ a*(q+1) ≤ 2^h := over (by omega)
        rw [Nat.mul_succ] at out
        rw [← shave_sum] at bud
        apply ih
        omega
    · have stepBound := increment_bound a b h (2^h) bud (by omega)
      obtain ⟨x,hx,fit,over⟩ :=
        last_fit (fun k => pot k b h ≤ 2^h) (by simp [pot,tri]) a
      let z := a-x
      have hz : x+z = a := by unfold z; omega
      rw [← hz] at bud ⊢
      refine Cert.both (ih x b fit) ?_
      apply ih
      by_cases zero : z = 0
      · simp [zero,pot,tri]
      · have out : ¬ pot (x+1) b h ≤ 2^h := over (by omega)
        rw [step] at out
        rw [← both_sum] at bud
        omega

structure Rules (S : Nat → Nat → Nat → Prop) : Prop where
  single : ∀ a b h, mass a b ≤ 1 → S a b h
  clique : ∀ a h, 2*tri a ≤ 2^h → S a 0 h
  shave : ∀ a y q h, S a y h → a*q ≤ 2^h → S a (y+q) (h+1)
  both : ∀ x z b h, S x b h → S z (b+x) h → S (x+z) b (h+1)

theorem interpret {S : Nat → Nat → Nat → Prop} (rules : Rules S)
    {a b h} (cert : Cert a b h) : S a b h := by
  induction cert with
  | single le => exact rules.single _ _ _ le
  | clique le => exact rules.clique _ _ le
  | shave _ le ih => exact rules.shave _ _ _ _ ih le
  | both _ _ l r => exact rules.both _ _ _ _ l r

theorem growing {S : Nat → Nat → Nat → Prop} (rules : Rules S)
    (a b h : Nat) (bud : mass a b + 3*a*h ≤ 2^h) : S a b h := by
  apply interpret rules
  apply complete
  unfold pot
  rw [Nat.mul_add, ← Nat.mul_assoc a 3 h, Nat.mul_comm a 3]
  unfold mass at bud
  omega

theorem width {S : Nat → Nat → Nat → Prop} (rules : Rules S)
    (n h : Nat) (bud : tri (n+3*h) ≤ 2^h) : S n 0 h := by
  apply interpret rules
  apply complete
  rw [tri_add] at bud
  unfold pot
  rw [Nat.zero_add]
  omega

#print axioms complete
#print axioms growing
#print axioms width
end QuantAge.Growing
