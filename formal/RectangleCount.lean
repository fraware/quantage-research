import Counting
import Rectangle
namespace QuantAge.RectangleCount
open QuantAge.Protected QuantAge.Residual QuantAge.Counting
open Classical

/- Counting on two independent natural coordinate intervals, translated by
   physical offsets u,v. The intervals need not be adjacent. -/
noncomputable def weight (F : Family Nat) (u v a q : Nat) :=
  total (fun j => total (fun i => val F (u+i) (v+j)) a) q

theorem single (F : Family Nat) (u v a q : Nat) (hs : Single F) :
    weight F u v a q ≤ 1 := by
  obtain ⟨p,hp⟩ : ∃ p : Nat × Nat, ∀ e, F e → e=p := by
    by_cases someE : ∃ e, F e
    · obtain ⟨p,h⟩ := someE
      exact ⟨p,fun e m => hs e p m h⟩
    · exact ⟨(0,0), fun e m => False.elim (someE ⟨e,m⟩)⟩
  unfold weight
  apply Nat.le_trans (mono _ (fun j => if j=p.2-v then 1 else 0) _ ?_) ?_
  · intro j _
    apply Nat.le_trans (mono _ (fun i => if i=p.1-u then (if j=p.2-v then 1 else 0) else 0) _ ?_) ?_
    · intro i _
      unfold val
      split
      · next h => have e := hp (u+i,v+j) h; subst p; simp
      · exact Nat.zero_le _
    · rw [point]; split <;> simp
  · rw [point]; split <;> omega

theorem splitWeight (F : Family Nat) (Q : Mask Nat) (u v a q : Nat) :
    weight F u v a q =
      weight (cut F Q) u v a q + weight (rest F (cut F Q)) u v a q := by
  unfold weight
  apply add
  intro j _
  apply add
  intro i _
  by_cases e : F (u+i,v+j) <;> by_cases k : inside Q (u+i,v+j) <;>
    simp [val,cut,rest,e,k]

theorem limit (t : Tree Nat) (F : Family Nat) (u v a q : Nat) (ok : works none t F) :
    weight F u v a q ≤ 2^height t := by
  induction t generalizing F with
  | leaf => exact single F u v a q ok
  | ask Q y n iy inn =>
    rw [works] at ok
    rw [splitWeight F Q, height, Nat.pow_succ]
    have up (x z : Nat) (hle : x ≤ z) : (2:Nat)^x ≤ 2^z :=
      Nat.pow_le_pow_right (by decide) hle
    have yl := Nat.le_trans (iy _ ok.2.1) (up _ _ (Nat.le_max_left (height y) (height n)))
    have nl := Nat.le_trans (inn _ ok.2.2) (up _ _ (Nat.le_max_right (height y) (height n)))
    omega

theorem constantSum (f : Nat → Nat) (c n : Nat) (hf : ∀ i, i<n → f i=c) :
    total f n = c*n := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    rw [total, Nat.mul_succ, ih (by intro i hi; exact hf i (by omega)), hf n (by omega)]

theorem fullRect (l a y q : Nat) :
    weight (Rect l a y q) l (l+a+y) a q = a*q := by
  unfold weight
  apply constantSum
  intro j hj
  refine Eq.trans (constantSum _ 1 a ?_) (Nat.one_mul a)
  intro i hi
  have h : Rect l a y q (l+i, l+a+y+j) := by
    simp only [Rect]
    omega
  simp [val,h]

theorem optimal (l a y q h : Nat) :
    feasible none h (Rect l a y q) ↔ a*q ≤ 2^h := by
  refine ⟨?_,QuantAge.Rectangle.rectangles l a y q h⟩
  rintro ⟨t,ht,ok⟩
  have b := limit t (Rect l a y q) l (l+a+y) a q ok
  rw [fullRect] at b
  exact Nat.le_trans b (Nat.pow_le_pow_right (by decide) ht)

#print axioms optimal
end QuantAge.RectangleCount
