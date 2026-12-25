import SixSite

namespace QuantAge.SevenLower
open QuantAge.Protected QuantAge.Residual QuantAge.Growing QuantAge.Counting
open QuantAge.Geometry QuantAge.SixSite
open Classical
set_option maxHeartbeats 5000000

theorem monotone (Q : Mask Nat) {i j : Nat} (h : i ≤ j) :
    selected Q i ≤ selected Q j := by
  have a := (limits Q i (j-i)).1
  rwa [show i+(j-i)=j by omega] at a

theorem rankExists (Q : Mask Nat) (N k : Nat) (h : k < selected Q N) :
    ∃ i, i < N ∧ Q i ∧ selected Q i = k := by
  induction N with
  | zero =>
    have : selected Q 0 = 0 := rfl
    omega
  | succ N ih =>
    rw [stepQ] at h
    by_cases small : k < selected Q N
    · obtain ⟨i,u,v,w⟩ := ih small
      exact ⟨i,by omega,v,w⟩
    · by_cases q : Q N
      · rw [if_pos q] at h
        exact ⟨N,by omega,q,by omega⟩
      · rw [if_neg q] at h
        omega

/-- Compress an arbitrary induced positive child in increasing label order.
    Unused labels go above the ambient register, preserving global injectivity. -/
theorem compress (Q : Mask Nat) (a b h : Nat)
    (ok : feasible none h (cut (R 0 a b) Q)) :
    Sol (selected Q a) (selected Q (a+b)-selected Q a) h := by
  intro l
  obtain ⟨t,ht,wt⟩ := ok
  let f := fun i : Nat =>
    if u : l ≤ i ∧ i-l < selected Q (a+b) then
      choose (rankExists Q (a+b) (i-l) u.2)
    else a+b+i
  have spec (i : Nat) (hi : l ≤ i ∧ i-l < selected Q (a+b)) :
      f i < a+b ∧ Q (f i) ∧ selected Q (f i) = i-l := by
    unfold f
    rw [dif_pos hi]
    exact choose_spec (rankExists Q (a+b) (i-l) hi.2)
  have outside (i : Nat) (hi : ¬ (l ≤ i ∧ i-l < selected Q (a+b))) : f i = a+b+i := by
    unfold f
    rw [dif_neg hi]
  have inj : ∀ i j, f i = f j → i=j := by
    intro i j eq
    by_cases hi : l ≤ i ∧ i-l < selected Q (a+b)
    · have si := spec i hi
      by_cases hj : l ≤ j ∧ j-l < selected Q (a+b)
      · have sj := spec j hj
        rw [eq] at si
        omega
      · have sj := outside j hj
        omega
    · have si := outside i hi
      by_cases hj : l ≤ j ∧ j-l < selected Q (a+b)
      · have sj := spec j hj
        omega
      · have sj := outside j hj
        omega
  refine ⟨pull f t,by rw [pullHeight]; exact ht,pullWorks f inj t _ _ ?_ wt⟩
  rintro ⟨i,j⟩ he
  simp only [R] at he
  have ab := (limits Q a b).1
  have si := spec i (by omega)
  have sj := spec j (by omega)
  have fa : f i < a := by
    apply Classical.byContradiction
    intro hf
    have := monotone Q (i:=a) (j:=f i) (by omega)
    omega
  have ord : f i ≤ f j := by
    apply Classical.byContradiction
    intro hf
    have m := monotone Q (i:=f j+1) (j:=f i) (by omega)
    rw [stepQ,if_pos sj.2.1] at m
    omega
  exact ⟨⟨Nat.zero_le _,by simpa using fa,ord,by simpa using sj.1⟩,si.2.1,sj.2.1⟩

theorem recursiveCut (a b h : Nat) (many : 1 < tri a + a*b)
    (ok : Sol a b (h+1)) :
    ∃ x y, x ≤ a ∧ y ≤ b ∧ tri x + x*y ≤ 2^h ∧
      tri a + a*b ≤ 2^h + (tri x + x*y) ∧ Sol x y h := by
  obtain ⟨t,ht,w⟩ := ok 0
  cases t with
  | leaf =>
    have sm := boundSingleA a _ b w
    rw [fullA] at sm
    omega
  | ask Q y n =>
    rw [height] at ht
    rw [works] at w
    have mass := partitionA a (R 0 a b) Q b
    have yes := boundA a y _ b w.2.1
    have no := boundA a n _ b w.2.2
    have hy : (2:Nat)^height y ≤ 2^h := Nat.pow_le_pow_right (by decide) (by omega)
    have hn : (2:Nat)^height n ≤ 2^h := Nat.pow_le_pow_right (by decide) (by omega)
    rw [fullA,inducedA] at mass
    rw [inducedA] at yes
    have l := limits Q a b
    have u := limits Q 0 a
    rw [Nat.zero_add,show selected Q 0 = 0 by rfl] at u
    exact ⟨selected Q a,selected Q (a+b)-selected Q a,by omega,by omega,by omega,by omega,
      compress Q a b h ⟨y,by omega,w.2.1⟩⟩

theorem excludeSeven (b h : Nat) (eq : 28+7*b+1 = 2^h) : ¬ Sol 7 b h := by
  intro ok
  have hh := atLeastFive b h (by omega)
  obtain ⟨m,hm⟩ : ∃ m, h=m+4+1 := ⟨h-5,by omega⟩
  subst h
  have mods := QuantAge.Five.residues m
  dsimp only at mods
  rw [Nat.pow_succ] at eq
  obtain ⟨x,y,hx,hy,u,v,child⟩ := recursiveCut 7 b (m+4) (by rw [show tri 7=28 by decide]; omega) ok
  rw [show tri 7=28 by decide] at v
  have t : x=0 ∨ x=1 ∨ x=2 ∨ x=3 ∨ x=4 ∨ x=5 ∨ x=6 ∨ x=7 := by omega
  rcases t with e|e|e|e|e|e|e|e <;> subst x <;> simp only [tri] at u v
  all_goals first | omega | exact excludeFive y _ (by omega) child | exact excludeSix y _ (by omega) child

theorem excludeZero : ¬ Sol 7 0 5 := by
  intro ok
  obtain ⟨x,y,hx,hy,u,v,child⟩ := recursiveCut 7 0 4 (by decide) ok
  have t : x=0 ∨ x=1 ∨ x=2 ∨ x=3 ∨ x=4 ∨ x=5 ∨ x=6 ∨ x=7 := by omega
  rcases t with e|e|e|e|e|e|e|e <;> subst x <;> simp only [tri] at u v
  all_goals first | omega | exact excludeFive y _ (by omega) child

#print axioms compress
#print axioms recursiveCut
#print axioms excludeSeven
#print axioms excludeZero
end QuantAge.SevenLower
