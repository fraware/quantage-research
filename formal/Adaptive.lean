import Std
namespace QuantAge.Phase

variable {α : Type}

-- Diagonal entries encode singletons. Input order orients each pair once.
def pairs : List α → List (α × α)
  | [] => []
  | a :: xs => ((a :: xs).map fun b => (a,b)) ++ pairs xs

def yes (q : α → Bool) (x : α × α) := q x.1 && q x.2

-- A tree may be padded to constant depth with uninformative questions.
def Solves : Nat → List (α × α) → Prop
  | 0, xs => xs.length ≤ 1
  | d+1, xs => ∃ q : α → Bool, Solves d (xs.filter (yes q)) ∧
      Solves d (xs.filter (fun x => !(yes q x)))

def tri : Nat → Nat
  | 0 => 0
  | n+1 => n+1 + tri n

theorem size (xs : List α) : (pairs xs).length = tri xs.length := by
  induction xs with
  | nil => rfl
  | cons a xs ih => simp only [pairs, List.length_append, List.length_map,
      List.length_cons, ih, tri]

theorem retained (q : α → Bool) (xs : List α) :
    (pairs xs).filter (yes q) = pairs (xs.filter q) := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    have row (ys : List α) : ((ys.map fun b => (a,b)).filter (yes q)) =
        if q a then (ys.filter q).map (fun b => (a,b)) else [] := by
      induction ys with
      | nil => simp
      | cons b ys h =>
        cases ha : q a <;> cases hb : q b <;> simp [yes, ha, hb] at h ⊢ <;> exact h
    rw [pairs, List.filter_append, row, ih]
    cases ha : q a <;> simp [ha, pairs]

theorem splitSize (f : α → Bool) (xs : List α) :
    (xs.filter f).length + (xs.filter (fun x => !(f x))).length = xs.length := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    cases h : f a <;> simp only [List.filter_cons, h, Bool.not_true, Bool.not_false,
      Bool.false_eq_true, ↓reduceIte, List.length_cons] <;> omega

theorem capacity (d : Nat) (xs : List (α × α)) (ok : Solves d xs) :
    xs.length ≤ 2^d := by
  induction d generalizing xs with
  | zero => exact ok
  | succ d ih =>
    rw [Solves] at ok
    obtain ⟨q,a,b⟩ := ok
    rw [← splitSize (yes q) xs, Nat.pow_succ, Nat.mul_two]
    exact Nat.add_le_add (ih _ a) (ih _ b)

def Limit (d n : Nat) := ∀ (β : Type) (xs : List β), Solves d (pairs xs) → xs.length ≤ n

theorem mono {a b : Nat} (h : a ≤ b) : tri a ≤ tri b := by
  induction h with
  | refl => exact Nat.le_refl _
  | step _ ih => exact Nat.le_trans ih (Nat.le_add_left _ _)

theorem start : Limit 0 1 := by
  intro β xs h
  have b := capacity _ _ h
  rw [size] at b
  apply Nat.le_of_not_gt
  intro e
  have z : tri 2 ≤ 1 := Nat.le_trans (mono e) b
  exact (by decide : ¬tri 2 ≤ 1) z

theorem step {d m n : Nat} (bound : Limit d m)
    (check : tri m + 2^d < tri (n+1)) : Limit (d+1) n := by
  intro β xs h
  rw [Solves] at h
  obtain ⟨q,a,b⟩ := h
  have len := splitSize (yes q) (pairs xs)
  rw [retained] at a
  rw [retained, size, size] at len
  have s := Nat.add_le_add (mono (bound β _ a)) (capacity d _ b)
  rw [len] at s
  exact Nat.le_of_not_gt (fun e => Nat.not_le_of_lt check (Nat.le_trans (mono e) s))

theorem five : Limit 5 6 :=
  step (step (step (step (step start (n:=1) (by decide)) (n:=2) (by decide))
    (n:=3) (by decide)) (n:=4) (by decide)) (by decide)

theorem ten : Limit 10 43 :=
  step (step (step (step (step five (n:=9) (by decide)) (n:=14) (by decide))
    (n:=21) (by decide)) (n:=30) (by decide)) (by decide)

theorem doubled (n : Nat) : tri n + tri n = n*(n+1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [tri]
    simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one] at ih ⊢
    omega

theorem twoSteps {d m : Nat} (bound : Limit d m)
    (check : tri m + 2^d + 2^(d+1) < tri (2*m+2+1)) : Limit (d+2) (2*m+2) := by
  intro β xs h
  rw [Solves] at h
  obtain ⟨q,a,b⟩ := h
  have len := splitSize (yes q) (pairs xs)
  rw [retained] at a
  rw [retained, size, size] at len
  rw [Solves] at a
  obtain ⟨p,c,e⟩ := a
  have len' := splitSize (yes p) (pairs (xs.filter q))
  rw [retained] at c
  rw [retained, size, size] at len'
  have s := Nat.add_le_add (Nat.add_le_add (mono (bound β _ c)) (capacity d _ e))
    (capacity (d+1) _ b)
  rw [len', len] at s
  exact Nat.le_of_not_gt (fun v => Nat.not_le_of_lt check (Nat.le_trans (mono v) s))

-- d=5+2k, m=2^(k+3)-2. Keep the two identities with the invariant.
theorem infiniteGap (k : Nat) :
    ∃ d m : Nat, Limit d m ∧ d = 5+2*k ∧ m+2 = 2^(k+3) ∧
      2^d + 2^d = (m+2)*(m+2) ∧ 6 ≤ m := by
  induction k with
  | zero => exact ⟨5,6,five,rfl,rfl,rfl,Nat.le_refl _⟩
  | succ k ih =>
    obtain ⟨d,m,b,hd,hm,sq,lo⟩ := ih
    refine ⟨d+2,2*m+2,twoSteps b ?_,?_,?_,?_,?_⟩
    · have a := doubled m
      have c := doubled (2*m+2+1)
      rw [Nat.pow_succ]
      simp only [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul, Nat.mul_assoc, Nat.mul_comm m 2] at a c sq
      have prod : m*(2*m) = 2*(m*m) := by rw [← Nat.mul_assoc, Nat.mul_comm m 2, Nat.mul_assoc]
      omega
    · omega
    · rw [show k+1+3 = (k+3)+1 by omega, Nat.pow_succ]
      omega
    · rw [show 2*m+2+2 = (m+2)*2 by omega, Nat.pow_add]
      rw [Nat.mul_mul_mul_comm (m+2) 2 (m+2) 2]
      omega
    · omega

theorem obstruction (k : Nat) (xs : List α) (len : xs.length + 1 = 2^(k+3)) :
    ¬Solves (5+2*k) (pairs xs) := by
  obtain ⟨d,m,b,hd,hm,_,_⟩ := infiniteGap k
  intro ok
  rw [← hd] at ok
  have bound := b α xs ok
  omega

set_option maxRecDepth 8192
set_option maxHeartbeats 2000000
theorem fourteen : Limit 14 179 :=
  step (step (step (step ten (n:=62) (by decide)) (n:=88) (by decide))
    (n:=126) (by decide)) (by decide)

theorem eighteen : Limit 18 722 :=
  step (step (step (step fourteen (n:=254) (by decide)) (n:=360) (by decide))
    (n:=510) (by decide)) (by decide)

theorem twenty : Limit 20 1446 :=
  step (step eighteen (n:=1022) (by decide)) (by decide)

#print axioms twenty
#print axioms eighteen
end QuantAge.Phase
#print axioms QuantAge.Phase.obstruction
#print axioms QuantAge.Phase.fourteen
#print axioms QuantAge.Phase.step
#print axioms QuantAge.Phase.ten
#print axioms QuantAge.Phase.infiniteGap
