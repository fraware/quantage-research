import Std
namespace QuantAge.FixedCount
set_option maxHeartbeats 2000000

-- K = 2^k and M = 2^m. Scale uniform Bayes error by 4 * (KM)^2.
def numerator (K M : Nat) :=
  K*M*M + K*M + K*K + (K-1) * min M K

def score (h k : Nat) := numerator (2^k) (2^(h-k))
def target (h : Nat) := 2*h/3

theorem increase (K M : Nat) (kp : 1 ≤ K) (mp : 1 ≤ M) (small : M*M ≤ K) :
    numerator K (2*M) ≤ numerator (2*K) M := by
  have hm : M ≤ K := Nat.le_trans (by simpa using Nat.mul_le_mul_left M mp) small
  have extra := Nat.mul_le_mul_left K small
  have hb := Nat.mul_le_mul_left (K-1) (Nat.min_le_left (2*M) K)
  unfold numerator
  rw [Nat.min_eq_left (show M ≤ 2*K by omega)]
  have he : (K-1)*(2*M) + 2*M = K*(2*M) := by
    simpa [Nat.add_mul] using congrArg (fun t => t*(2*M)) (Nat.sub_add_cancel kp)
  have he' : (2*K-1)*M + M = 2*K*M := by
    simpa [Nat.add_mul] using congrArg (fun t => t*M) (Nat.sub_add_cancel (show 1 ≤ 2*K by omega))
  grind

theorem decrease (K M : Nat) (kp : 1 ≤ K) (mp : 1 ≤ M) (large : 2*K ≤ M*M)
    (gap : 4 ≤ M ∨ M ≤ 2) :
    numerator (2*K) M ≤ numerator K (2*M) := by
  have hb := Nat.mul_le_mul (Nat.sub_le (2*K) 1) (Nat.min_le_left M (2*K))
  by_cases hx : 3*K + 2*M ≤ 2*(M*M)
  · have aux := Nat.mul_le_mul_left K hx
    unfold numerator
    grind
  · have hm : M ≤ 2 := by
      rcases gap with h|h
      · have := Nat.mul_le_mul_right M h
        omega
      · exact h
    have hu := Nat.mul_le_mul hm hm
    have hk : K ≤ 2 := by omega
    have mk : K = 1 ∨ K = 2 := by omega
    have mm : M = 1 ∨ M = 2 := by omega
    rcases mk with rfl|rfl <;> rcases mm with rfl|rfl <;> first | omega | decide

theorem step (h k : Nat) (hk : k < h) :
    (k < target h → score h (k+1) ≤ score h k) ∧
    (target h ≤ k → score h k ≤ score h (k+1)) := by
  let m := h-(k+1)
  have pos (i : Nat) : 1 ≤ 2^i := Nat.one_le_pow i 2 (by decide)
  have sq : (2:Nat)^m * 2^m = 2^(m+m) := (Nat.pow_add ..).symm
  have gap : 4 ≤ (2:Nat)^m ∨ 2^m ≤ 2 := by
    by_cases g : 2 ≤ m
    · exact Or.inl (Nat.pow_le_pow_right (by decide : 0 < (2:Nat)) g)
    · exact Or.inr (Nat.pow_le_pow_right (by decide : 0 < (2:Nat)) (show m ≤ 1 by omega))
  unfold score target
  rw [show h-k = m+1 by omega, Nat.pow_succ, Nat.pow_succ,
      Nat.mul_comm (2^k) 2, Nat.mul_comm (2^m) 2]
  constructor
  · intro ht
    apply decrease _ _ (pos k) (pos m) _ gap
    rw [sq, Nat.mul_comm, ← Nat.pow_succ]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  · intro ht
    apply increase _ _ (pos k) (pos m)
    rw [sq]
    exact Nat.pow_le_pow_right (by decide) (by omega)

theorem bestCount (h k : Nat) (hk : k ≤ h) :
    score h (target h) ≤ score h k := by
  have ht : target h ≤ h := by unfold target; omega
  by_cases left : k ≤ target h
  · suffices ∀ d : Nat, k+d ≤ target h → score h (k+d) ≤ score h k by
      simpa [Nat.add_sub_of_le left] using this (target h-k) (by omega)
    intro d
    induction d with
    | zero => intro; exact Nat.le_refl _
    | succ d ih =>
      intro hd
      exact Nat.le_trans ((step h (k+d) (by omega)).1 (by omega)) (ih (by omega))
  · suffices ∀ d : Nat, target h+d ≤ h → score h (target h) ≤ score h (target h+d) by
      simpa [Nat.add_sub_of_le (show target h ≤ k by omega)] using this (k-target h) (by omega)
    intro d
    induction d with
    | zero => intro; exact Nat.le_refl _
    | succ d ih =>
      intro hd
      exact Nat.le_trans (ih (by omega)) ((step h (target h+d) (by omega)).2 (by omega))

#print axioms bestCount
end QuantAge.FixedCount
