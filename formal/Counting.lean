import Residual
namespace QuantAge.Counting
open QuantAge.Protected QuantAge.Residual QuantAge.Growing
open Classical

def total (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => total f n + f n

theorem add (f g j : Nat → Nat) (n : Nat) (he : ∀ i, i<n → f i=g i+j i) :
    total f n = total g n + total j n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [total, total, total, he n (by omega), ih (by intro i hi; exact he i (by omega))]
    omega

theorem mono (f g : Nat → Nat) (n : Nat) (he : ∀ i, i<n → f i ≤ g i) :
    total f n ≤ total g n := by
  induction n with
  | zero => exact Nat.le_refl _
  | succ n ih =>
    rw [total,total]
    exact Nat.add_le_add (ih (by intro i hi; exact he i (by omega))) (he n (by omega))

theorem point (k c n : Nat) :
    total (fun i => if i=k then c else 0) n = if k<n then c else 0 := by
  induction n with
  | zero => simp [total]
  | succ n ih => rw [total, ih]; split <;> split <;> split <;> omega

noncomputable def val (F : Family Nat) (i j : Nat) : Nat :=
  if F (i,j) then 1 else 0

noncomputable def card (F : Family Nat) (b : Nat) :=
  total (fun j => total (fun i => val F i j) (min 5 (j+1))) (5+b)

theorem boundSingle (F : Family Nat) (b : Nat) (hs : Single F) : card F b ≤ 1 := by
  obtain ⟨p,hp⟩ : ∃ p : Nat × Nat, ∀ e, F e → e=p := by
    by_cases someE : ∃ e, F e
    · obtain ⟨p,h⟩ := someE
      exact ⟨p,fun e m => hs e p m h⟩
    · exact ⟨(0,0), fun e m => False.elim (someE ⟨e,m⟩)⟩
  unfold card
  apply Nat.le_trans (mono _ (fun j => if j=p.2 then 1 else 0) _ ?_) ?_
  · intro j _
    apply Nat.le_trans (mono _ (fun i => if i=p.1 then (if j=p.2 then 1 else 0) else 0) _ ?_) ?_
    · intro i _
      unfold val
      split
      · next h => have e := hp (i,j) h; subst p; simp
      · exact Nat.zero_le _
    · rw [point]; split <;> simp
  · rw [point]; split <;> omega

theorem partition (F : Family Nat) (Q : Mask Nat) (b : Nat) :
    card F b = card (cut F Q) b + card (rest F (cut F Q)) b := by
  unfold card
  apply add
  intro j _
  apply add
  intro i _
  by_cases a : F (i,j) <;> by_cases q : inside Q (i,j) <;>
    simp [val,cut,rest,a,q]

theorem bound (t : Tree Nat) (F : Family Nat) (b : Nat) (ok : works none t F) :
    card F b ≤ 2^height t := by
  induction t generalizing F with
  | leaf => exact boundSingle F b ok
  | ask Q y n iy inn =>
    rw [works] at ok
    rw [partition F Q, height, Nat.pow_succ]
    have up (u v : Nat) (hle : u ≤ v) : (2:Nat)^u ≤ 2^v :=
      Nat.pow_le_pow_right (by decide) hle
    have yl := Nat.le_trans (iy _ ok.2.1) (up _ _ (Nat.le_max_left (height y) (height n)))
    have nl := Nat.le_trans (inn _ ok.2.2) (up _ _ (Nat.le_max_right (height y) (height n)))
    omega

noncomputable def selected (Q : Mask Nat) (n : Nat) :=
  total (fun i => if Q i then 1 else 0) n

theorem stepQ (Q : Mask Nat) (n : Nat) :
    selected Q (n+1) = selected Q n + if Q n then 1 else 0 := rfl

theorem limits (Q : Mask Nat) (m n : Nat) :
    selected Q m ≤ selected Q (m+n) ∧ selected Q (m+n) ≤ selected Q m+n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.add_succ,stepQ]
    split <;> omega

theorem triangularCount (Q : Mask Nat) (n : Nat) :
    total (fun j => if Q j then selected Q (j+1) else 0) n = tri (selected Q n) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [total,ih,stepQ]
    split <;> simp [tri]

theorem induced (Q : Mask Nat) (b : Nat) :
    card (cut (R 0 5 b) Q) b =
      tri (selected Q 5) + selected Q 5 * (selected Q (5+b)-selected Q 5) := by
  let f := fun j => if Q j then selected Q (min 5 (j+1)) else 0
  have he : card (cut (R 0 5 b) Q) b = total f (5+b) := by
    unfold card
    have eq (j : Nat) (hj : j<5+b) :
        total (fun i => val (cut (R 0 5 b) Q) i j) (min 5 (j+1)) = f j := by
      by_cases q : Q j
      · simp only [f,q,if_true,selected]
        apply Nat.le_antisymm <;> apply mono <;> intro i hi <;>
          simp [val,cut,R,inside,q,show i<5 by omega,show i≤j by omega,hj]
      · simp [f,q,val,cut,inside]
        generalize min 5 (j+1) = k
        induction k with
        | zero => rfl
        | succ k ih => rw [total,ih]
    apply Nat.le_antisymm <;> apply mono <;> intro j hj <;> rw [eq j hj] <;> exact Nat.le_refl _
  rw [he]
  clear he
  induction b with
  | zero =>
    rw [Nat.add_zero,Nat.sub_self,Nat.mul_zero,Nat.add_zero,← triangularCount]
    apply Nat.le_antisymm <;> apply mono <;> intro j hj <;>
      simp [f,Nat.min_eq_right (show j+1≤5 by omega)]
  | succ b ih =>
    rw [Nat.add_succ,total,ih,stepQ Q (5+b)]
    have hl := limits Q 5 b
    by_cases q : Q (5+b)
    · simp only [f,q,if_true,Nat.min_eq_left (show 5≤5+b+1 by omega)]
      rw [show selected Q (5+b)+1-selected Q 5 = (selected Q (5+b)-selected Q 5)+1 by omega,
          Nat.mul_succ (selected Q 5) (selected Q (5+b)-selected Q 5)]
      omega
    · simp [f,q]

theorem full (b : Nat) : card (R 0 5 b) b = 15+5*b := by
  let Q : Mask Nat := fun _ => True
  have eq : cut (R 0 5 b) Q = R 0 5 b := by
    funext e
    simp [cut,Q,inside]
  have allQ (n : Nat) : selected Q n = n := by
    induction n with
    | zero => rfl
    | succ n ih => simp [stepQ,ih,Q]
  have m := induced Q b
  rw [eq,allQ,allQ,show tri 5 = 15 by decide] at m
  omega

theorem first (b h : Nat) (ok : Sol 5 b h) :
    ∃ x y : Nat, x ≤ 5 ∧ y ≤ b ∧ x*(x+1+2*y) ≤ 2^h ∧
        2*(15+5*b) ≤ 2^h+x*(x+1+2*y) := by
  obtain ⟨t,ht,worksT⟩ := ok 0
  cases t with
  | leaf =>
    have small := boundSingle _ b worksT
    rw [full] at small
    omega
  | ask Q y n =>
    rw [height] at ht
    rw [works] at worksT
    have mass := partition (R 0 5 b) Q b
    have yes := bound y _ b worksT.2.1
    have no := bound n _ b worksT.2.2
    have double (k : Nat) (hk : k+1≤h) : 2*2^k ≤ 2^h := by
      rw [Nat.mul_comm,← Nat.pow_succ]
      exact Nat.pow_le_pow_right (by decide) hk
    have hy := double (height y) (by omega)
    have hn := double (height n) (by omega)
    rw [full,induced] at mass
    rw [induced] at yes
    have l := limits Q 5 b
    have u := limits Q 0 5
    rw [Nat.zero_add,show selected Q 0 = 0 by rfl] at u
    refine ⟨selected Q 5, selected Q (5+b)-selected Q 5,by omega,by omega,?_⟩
    rw [Nat.mul_add,← twice,Nat.mul_left_comm (selected Q 5) 2]
    omega

#print axioms first
end QuantAge.Counting
