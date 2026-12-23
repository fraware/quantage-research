import Std
namespace QuantAge.Five

/- R and C are indexed by binary leaf budget. The interface contains the
   geometric rules used below. Their implementation by actual queries is
   a separate obligation, not a Lean axiom or a conclusion of this file. -/
structure Rules where
  R : Nat → Nat → Nat → Prop
  C : Nat → Nat → Nat → Nat → Prop
  hook : Nat → Nat → Nat → Prop
  restrict : ∀ a b c P, b ≤ c → R a c P → R a b P
  two : ∀ b P, 3+2*b ≤ P → R 2 b P
  rows : ∀ r s t P, 1 ≤ s → r*s+t ≤ P → 4*s ≤ P → r ≤ 4 → 1 ≤ r → C r s t P
  binary : ∀ s t P, 1 ≤ s → 2*s+t ≤ P → C 2 s t P
  threeHook : ∀ s t P, 1 ≤ s → 3*s+t ≤ P → hook s t P
  splitCone : ∀ s t l P, l ≤ t → C 2 s l P → hook s (t-l) P → C 5 s t (2*P)
  peel : ∀ a b y P, y ≤ b → R a y P → C (a+1) (b-y+1) y P → R (a+1) b (2*P)
  allColumns : ∀ b P, R 3 b P → R 2 (b+3) P → R 5 b (2*P)
  necessary : ∀ b h, R 5 b (2^h) → ∃ x y : Nat, x ≤ 5 ∧ y ≤ b ∧
    x*(x+1+2*y) ≤ 2^h ∧ 2*(15+5*b) ≤ 2^h+x*(x+1+2*y)

-- Rules are only needed at dyadic budgets. Parameterizing the relation by
-- capacity permits monotone interpolation at other values.
theorem cone (g : Rules) (s t P : Nat) (hs : 1 ≤ s)
    (hm : 5*s+t ≤ 2*P) (hd : 6*s ≤ 2*P) : g.C 5 s t (2*P) := by
  apply g.splitCone s t (min t (P-2*s)) P (by omega)
  · apply g.binary <;> omega
  · apply g.threeHook <;> omega

theorem three (g : Rules) (b z : Nat) (hz : 1 ≤ z) (hm : z%3 ≠ 0)
    (hf : 6+3*b ≤ 16*z) : g.R 3 b (16*z) := by
  let c := (16*z-6)/3
  let y := 4*z-2
  apply g.restrict 3 b c _ (by unfold c; omega)
  rw [show 16*z = 2*(8*z) by omega]
  apply g.peel 2 c y (8*z) (by unfold c y; omega)
  · apply g.two; unfold y; omega
  · have strict : 16*z ≠ 3*c + 6 := by
      intro eq
      have hz2 : z = 3*(c+2-5*z) := by omega
      rw [hz2] at hm
      simp at hm
    unfold c at strict
    unfold c y
    apply g.rows <;> omega

theorem four (g : Rules) (b z : Nat) (hz : 1 ≤ z) (hm : z%3 ≠ 0)
    (hf : 10+4*b ≤ 32*z) : g.R 4 b (32*z) := by
  let y := (16*z-6)/3
  apply g.restrict 4 b (8*z-3) _ (by omega)
  rw [show 32*z = 2*(16*z) by omega]
  apply g.peel 3 (8*z-3) y (16*z) (by unfold y; omega)
  · apply three g y z hz hm; unfold y; omega
  · unfold y; apply g.rows <;> omega

theorem large (g : Rules) (b z : Nat) (hz : 1 ≤ z) (hm : z%3 ≠ 0)
    (hf : 17+5*b ≤ 64*z) : g.R 5 b (64*z) := by
  let c := (64*z-17)/5
  let y := 8*z-3
  apply g.restrict 5 b c _ (by unfold c; omega)
  rw [show 64*z = 2*(32*z) by omega]
  apply g.peel 4 c y (32*z) (by unfold c y; omega)
  · apply four g y z hz hm; unfold y; omega
  · rw [show 32*z = 2*(16*z) by omega]
    unfold c y; apply cone <;> omega

theorem power (n : Nat) : 1 ≤ 2^n ∧ (2^n : Nat)%3 ≠ 0 := by
  induction n with
  | zero => decide
  | succ n ih => rw [Nat.pow_succ]; omega

theorem sufficient (g : Rules) (b h : Nat) (hf : 17+5*b ≤ 2^h) :
    g.R 5 b (2^h) := by
  by_cases hh : h < 6
  · have casesH : h=0 ∨ h=1 ∨ h=2 ∨ h=3 ∨ h=4 ∨ h=5 := by omega
    rcases casesH with e|e|e|e|e|e <;> subst h <;> simp [Nat.pow_succ] at hf <;> try omega
    apply g.restrict 5 b 3 _ (by omega)
    apply g.allColumns 3 16
    · exact three g 3 1 (by decide) (by decide) (by decide)
    · exact g.two 6 16 (by decide)
  · obtain ⟨z,hz⟩ : ∃ z, h=z+6 := ⟨h-6,by omega⟩
    rw [hz,Nat.pow_add,Nat.mul_comm (2^z) (2^6)] at hf ⊢
    exact large g b (2^z) (power z).1 (power z).2 hf

theorem residues (n : Nat) :
    let P := (2:Nat)^(n+4)
    P%120=16 ∨ P%120=32 ∨ P%120=64 ∨ P%120=8 := by
  induction n with
  | zero => decide
  | succ n ih =>
    dsimp only at ih ⊢
    rw [show n+1+4=n+4+1 by omega,Nat.pow_succ]
    omega

theorem classification (g : Rules) (b h : Nat) (hf : 15+5*b ≤ 2^h) :
    (g.R 5 b (2^h) ↔ 15+5*b+1 ≠ 2^h) ∧ g.R 5 b (2^(h+1)) := by
  have hh : 4 ≤ h := by
    by_cases h4 : 4 ≤ h
    · exact h4
    have low : h=0 ∨ h=1 ∨ h=2 ∨ h=3 := by omega
    rcases low with e|e|e|e <;> subst h <;> simp [Nat.pow_succ] at hf <;> omega
  obtain ⟨n,hn⟩ : ∃ n, h=n+4 := ⟨h-4,by omega⟩
  subst h
  have mods := residues n
  dsimp only at mods
  refine ⟨⟨?_,fun e => sufficient g b _ (by omega)⟩,sufficient g b _ ?_⟩
  · intro ok e
    obtain ⟨x,y,hx,hy,u,v⟩ := g.necessary b (n+4) ok
    have opts : x=0 ∨ x=1 ∨ x=2 ∨ x=3 ∨ x=4 ∨ x=5 := by omega
    rcases opts with a|a|a|a|a|a <;> subst x <;> omega
  · rw [Nat.pow_succ]
    omega

#print axioms cone
#print axioms classification
end QuantAge.Five
