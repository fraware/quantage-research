import FixedRisk
namespace QuantAge.FixedCount
set_option maxHeartbeats 3000000

-- Grouped XXX has four equiprobable cells under D, in units of quarters.
def allXBayes : Nat → Nat → Nat → Nat → Nat → Nat
  | 0, p,l,c,d => p+l+c+d - max (max p l) (max c d)
  | k+1, p,l,c,d =>
      allXBayes k (2*p) l (2*c) d + allXBayes k (2*p) l 0 d +
      allXBayes k 0 l (2*c) d + allXBayes k 0 l 0 d

def formula (K p l c d : Nat) :=
  min (K*p) l * K + min (K*c) d * K +
  min (max (K*p) l) (max (K*c) d) + (K-1)*min (max (K*p) l) d +
  (K-1)*min l (max (K*c) d) + (K-1)*(K-1)*min l d

theorem doubling (K p l c d : Nat) (kp : 1 ≤ K) :
    formula K (2*p) l (2*c) d + formula K (2*p) l 0 d +
    formula K 0 l (2*c) d + formula K 0 l 0 d = formula (K*2) p l c d := by
  have he : K-1+1 = K := Nat.sub_add_cancel kp
  have hf : K*2-1 = (K-1)*2+1 := by omega
  simp only [formula, Nat.mul_zero,Nat.zero_mul,Nat.zero_min,Nat.zero_max,
             Nat.add_zero,Nat.zero_add, hf, Nat.mul_assoc]
  grind

theorem block (k p l c d : Nat) :
    allXBayes k p l c d = formula (2^k) p l c d := by
  induction k generalizing p l c d with
  | zero =>
    simp [allXBayes,formula]
    omega
  | succ k ih =>
    rw [allXBayes, ih, ih, ih, ih, Nat.pow_succ]
    exact doubling _ _ _ _ _ (Nat.one_le_pow _ _ (by decide))

theorem sumLoss (ss : List N) (f g : Loss) (p l d : Nat) :
    run ss (fun x y z => f x y z + g x y z) p l d =
    run ss f p l d + run ss g p l d := by
  induction ss generalizing p l d with
  | nil => rfl
  | cons s ss ih => cases s <;> simp only [run,push,ih] <;> omega

def bayes (ss : List N) (k : Nat) :=
  run ss (fun p l d => allXBayes k p l d d) 1 1 1

theorem identify (ss : List N) (k : Nat) :
    bayes ss k = risk ss (2^k) := by
  have eq : (fun p l d => allXBayes k p l d d) =
      (fun p l d => cd (2^k) p l d + pl (2^k) p l d + cross (2^k) p l d) := by
    funext p l d
    have hm : d ≤ 2^k*d := by
      simpa using Nat.mul_le_mul_right d (Nat.one_le_pow k 2 (by decide))
    rw [block]
    unfold formula cd pl cross
    rw [Nat.min_eq_right hm,Nat.max_eq_left hm,Nat.mul_comm d (2^k)]
    omega
  unfold bayes risk
  rw [eq,sumLoss,sumLoss]

theorem exactFixed (h k : Nat) (ss : List N) (len : k+ss.length = h) :
    bayes (List.replicate (h-target h) N.xzz) (target h) = score h (target h) ∧
    score h (target h) ≤ bayes ss k := by
  rw [identify,identify]
  have opt := fixedOptimal h k ss len
  rw [allX _ _ (Nat.one_le_pow _ _ (by decide))] at opt ⊢
  exact ⟨rfl,opt⟩

#print axioms exactFixed
end QuantAge.FixedCount
