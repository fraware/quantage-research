import Rows
set_option maxHeartbeats 3000000
namespace QuantAge.HookProof
open QuantAge.Protected QuantAge.Residual QuantAge.Geometry QuantAge.Rows

-- One layer removes a two-row rectangle and a one-row star.
theorem layer (l m u v d s t h : Nat)
    (lm : l < m) (mu : m+3 ≤ u) (uv : u+t ≤ v) (hd : d≤1) (hs : 2^h<s)
    (tail : feasible none h (grid l m u (v+(2^h-d)) 0 3 (s-2^h) t)) :
    feasible none (h+2) (grid l m u v d 3 s t) := by
  have hp : 0<(2:Nat)^h := Nat.pow_pos (by decide)
  have f := blocks 1 h l m u v d 2 (2^h) 0 (by omega) (by omega) (by omega)
    (by omega) (by decide) (Nat.le_refl _) (by rw [Nat.pow_succ]; omega)
  have g := row l (m+2) u v d (2^h) 0 h (by omega) (by omega) (by omega)
    (by omega) (by omega)
  let F := grid l m u v d 3 s t
  let Q : Mask Nat := fun i => i < m+2 ∨ interval v (2^h-d) i
  have no : feasible none (h+1) (rest F (cut F Q)) := by
    apply join (fun i => i=l ∨ i=m+2 ∨ interval v (2^h-d) i) g tail
    all_goals
      intro e he hm
      simp only [rest,cut,F,inside,Q,grid,interval] at he hm ⊢
      omega
  apply join Q f no
  · intro e he hm
    simp only [Q,inside,grid,interval] at he hm ⊢
    omega
  · exact fun _ a b => ⟨a,fun e => b e.2⟩

theorem solve (h l m u d t : Nat) (lm : l<m) (mu : m+3≤u) (hd : d≤1)
    (v s : Nat) (uv : u+t≤v) (ds : d≤s) (cap : 3*s+t≤2^h) :
    feasible none h (grid l m u v d 3 s t) := by
  induction h using Nat.strongRecOn generalizing v s d with
  | ind h ih =>
    by_cases small : h<2
    · have h2 : (2:Nat)^h ≤ 2 := by
        have casesH : h=0 ∨ h=1 := by omega
        rcases casesH with e|e <;> subst h <;> decide
      have zs : s=0 := by omega
      have zd : d=0 := by omega
      subst s d
      obtain ⟨tree,ht,ok⟩ := starFits h l u t (by omega) (by omega)
      refine ⟨tree,ht,shrink ?_ ok⟩
      intro e he
      simp only [grid,interval,star] at he ⊢
      omega
    obtain ⟨k,hk⟩ : ∃ k, h=k+2 := ⟨h-2,by omega⟩
    subst h
    by_cases wide : s≤2^k
    · exact blocks 2 k l m u v d 3 s t (by omega) mu uv ds (by decide) wide cap
    apply layer l m u v d s t k lm mu uv hd (by omega)
    rw [Nat.pow_add] at cap
    exact ih k (by omega) 0 (by omega) _ _ (by omega) (by omega) (by omega)

theorem asCone (l u v r s t : Nat) :
    coneGraph l u v r s t = grid l l u v 1 r s t := by
  funext e
  simp [grid,coneGraph]

theorem asHook (l m u v s t : Nat) :
    hookGraph l m u v s t = grid l m u v 1 3 s t := by
  funext e
  simp [grid,hookGraph]

theorem coneRows (r s t h : Nat) (hs : 1≤s) (mass : r*s+t ≤ 2^h)
    (wide : 4*s≤2^h) (hr : r≤4) (_pos : 1≤r) : Cone r s t h := by
  intro l u v hu hv
  have ht : 2≤h := by
    by_cases h2 : 2≤h
    · exact h2
    have opts : h=0 ∨ h=1 := by omega
    rcases opts with e|e <;> subst h <;> simp at wide <;> omega
  obtain ⟨k,hk⟩ : ∃ k, h=k+2 := ⟨h-2,by omega⟩
  subst h
  rw [Nat.pow_add] at wide
  have w := blocks 2 k l l u v 1 r s t (Nat.le_refl _) hu hv hs hr (by omega) mass
  rw [asCone]; exact w

theorem binaryRows (s t h : Nat) (hs : 1≤s) (mass : 2*s+t ≤ 2^h) : Cone 2 s t h := by
  intro l u v hu hv
  cases h with
  | zero => rw [Nat.pow_zero] at mass; omega
  | succ k =>
    have wide := mass
    rw [Nat.pow_succ] at wide
    have w := blocks 1 k l l u v 1 2 s t (Nat.le_refl _) hu hv hs (by decide) (by omega) mass
    rw [asCone]; exact w

theorem hookRows (s t h : Nat) (hs : 1≤s) (mass : 3*s+t ≤ 2^h) : Hook s t h := by
  intro l m u v lm mu uv
  have w := solve h l m u 1 t lm mu (by decide) v s uv hs mass
  rw [asHook]; exact w

theorem five (b h : Nat) (cap : 15+5*b ≤ 2^h) :
    (Sol 5 b h ↔ 15+5*b+1 ≠ 2^h) ∧ Sol 5 b (h+1) :=
  exactFive ⟨coneRows,binaryRows,hookRows⟩ b h cap

#print axioms five
end QuantAge.HookProof
