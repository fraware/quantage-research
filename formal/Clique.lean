import Geometry
namespace QuantAge.Clique
open QuantAge.Protected QuantAge.Residual QuantAge.Geometry QuantAge.Growing

-- Split on the minimum, then locate the second endpoint in a star.
def box (l k j : Nat) : Family Nat :=
  fun e => l≤e.1 ∧ e.1<l+2^k ∧ e.1≤e.2 ∧ e.2<l+2^j

theorem ordered (l k j : Nat) : feasible none (j+k) (box l k j) := by
  induction k generalizing l with
  | zero =>
    obtain ⟨tree,ht,ok⟩ := starFits j l l (2^j) (Nat.le_refl _) (Nat.le_refl _)
    refine ⟨tree,ht,shrink ?_ ok⟩
    intro e he
    simp only [box,star,interval,Nat.pow_zero] at he ⊢
    omega
  | succ k ih =>
    apply join (fun i => l+2^k ≤ i) (ih (l+2^k)) (ih l)
    all_goals
      intro e he hm
      unfold box at he ⊢
      unfold inside at hm
      rw [Nat.pow_succ] at he
      omega

theorem limit (a b k j : Nat) (ha : a ≤ 2^k) (hab : a+b ≤ 2^j) :
    Sol a b (j+k) := by
  intro l
  obtain ⟨tree,ht,ok⟩ := ordered l k j
  refine ⟨tree,ht,shrink ?_ ok⟩
  intro e he
  simp only [box,R] at he ⊢
  omega

theorem size (a p : Nat) (hyp : a*(a+1) ≤ p*p) : a ≤ p := by
  by_cases ok : a≤p
  · exact ok
  have contra := Nat.mul_le_mul (show p+1 ≤ a by omega) (show p+1 ≤ a+1 by omega)
  rw [Nat.succ_mul p (p+1),Nat.mul_succ p p] at contra
  omega

theorem fits : Cliques := by
  intro a h cap
  rw [twice] at cap
  have casesH : h=1 ∨ (∃ k, h=k+k) ∨ ∃ k, h=k+k+3 := by
    by_cases small : h<3
    · by_cases mid : h=1
      · exact Or.inl mid
      · exact Or.inr (Or.inl ⟨h/2,by omega⟩)
    by_cases even : h%2=0
    · exact Or.inr (Or.inl ⟨h/2,by omega⟩)
    · exact Or.inr (Or.inr ⟨(h-3)/2,by omega⟩)
  rcases casesH with e | ⟨k,e⟩ | ⟨k,e⟩
  · subst h
    exact one a 0 1 (by rw [← twice] at cap; simp only [mass,Nat.mul_zero]; omega)
  · subst h
    rw [Nat.pow_add] at cap
    exact limit a 0 k k (size a (2^k) cap) (size a (2^k) cap)
  · subst h
    rw [Nat.pow_add,Nat.pow_add] at cap
    have le : a≤3*2^k := by
      apply size
      rw [Nat.mul_mul_mul_comm 3 (2^k) 3 (2^k)]
      omega
    let x := min a (2^(k+1))
    let z := a-x
    have eq : a=x+z := by unfold z x; omega
    have hx : x≤2^(k+1) := by unfold x; omega
    have hz : z≤2^k := by unfold z x; rw [Nat.pow_succ]; omega
    have ax : z+(0+x) ≤ 2^(k+2) := by rw [Nat.pow_succ,Nat.pow_succ]; omega
    have yes := limit x 0 (k+1) (k+1) hx hx
    have no := limit z (0+x) k (k+2) hz ax
    rw [show k+1+(k+1)=k+k+2 by omega] at yes
    rw [show k+2+k=k+k+2 by omega] at no
    rw [eq]
    exact split x z 0 (k+k+2) yes no

theorem completion (rect : Rectangles) (a b h : Nat)
    (budget : mass a b + 3*a*h ≤ 2^h) : Sol a b h :=
  concrete fits rect a b h budget

#print axioms completion
end QuantAge.Clique
