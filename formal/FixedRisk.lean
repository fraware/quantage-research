import FixedCount
namespace QuantAge.FixedCount
set_option maxHeartbeats 3000000
-- Non-XXX settings. XXZ and XZX have identical grouped rows.
inductive N where
  | xxz | xzz | zxx | zxz | zzx | zzz
  deriving DecidableEq

abbrev Loss := Nat → Nat → Nat → Nat
-- The last argument is the common C,D mass before XXX.
def push (s : N) (f : Loss) (p l d : Nat) : Nat :=
  match s with
  | .xxz => f (4*p) (2*l) d + f 0 0 (2*d) + f 0 (2*l) d
  | .xzz => f (4*p) (2*l) d + f 0 0 (3*d) + f 0 (2*l) 0
  | .zxx => f (2*p) (4*l) (2*d) + f (2*p) 0 (2*d)
  | .zxz => f p (2*l) d + f p 0 d + f p 0 0 + f 0 0 (2*d) + f p (2*l) 0
  | .zzx => f (2*p) l (2*d) + f 0 l 0 + f (2*p) l 0 + f 0 l (2*d)
  | .zzz => f (2*p) l (2*d) + f 0 (2*l) 0 + f (2*p) l 0 + f 0 0 (2*d)

def run : List N → Loss → Loss
  | [], f => f
  | s::ss, f => push s (run ss f)

def A : N → Nat
  | .zxx | .zxz => 2
  | _ => 4
def B : N → Nat
  | .zxx | .zxz => 4
  | _ => 2
def U : N → Nat
  | .xxz | .zxx => 4
  | .zzz => 1
  | _ => 2
def V : N → Nat
  | .xzz | .zxz => 1
  | .zzx => 4
  | _ => 2

def prod (f : N → Nat) : List N → Nat
  | [] => 1
  | s::ss => f s * prod f ss

def pl (K : Nat) : Loss := fun p l _ => min (K*p) l * K
def cd (K : Nat) : Loss := fun _ _ d => K*d
def ld (K : Nat) : Loss := fun _ l d => K*K*min l d

-- The two indicators on XXX shots are all first bits zero, all parities even.
-- Each has one successful pattern out of K. These patterns are independent under D.
def cross (K : Nat) : Loss := fun p l d =>
  min (max (K*p) l) (K*d) + (K-1)*min (max (K*p) l) d +
  (K-1)*min l (K*d) + (K-1)*(K-1)*min l d

theorem minScale (t a b : Nat) : min (t*a) (t*b) = t*min a b := by
  rcases Nat.le_total a b with h|h
  · rw [Nat.min_eq_left h,Nat.min_eq_left (Nat.mul_le_mul_left _ h)]
  · rw [Nat.min_eq_right h,Nat.min_eq_right (Nat.mul_le_mul_left _ h)]

theorem evalPL (ss : List N) (K p l d : Nat) :
    run ss (pl K) p l d = min (prod A ss*(K*p)) (prod B ss*l)*K := by
  induction ss generalizing p l d with
  | nil => simp [run,pl,prod]
  | cons s ss ih =>
    cases s <;> simp [run,push,ih,prod,A,B] <;> grind [minScale]

theorem evalLD (ss : List N) (K p l d : Nat) :
    run ss (ld K) p l d = K*K*min (prod U ss*l) (prod V ss*d) := by
  induction ss generalizing p l d with
  | nil => simp [run,ld,prod]
  | cons s ss ih =>
    cases s <;> simp [run,push,ih,prod,U,V] <;> grind [minScale]

theorem evalCD (ss : List N) (K p l d : Nat) :
    run ss (cd K) p l d = K*d*(2^ss.length)*(2^ss.length) := by
  induction ss generalizing p l d with
  | nil => simp [run,cd]
  | cons s ss ih =>
    cases s <;> simp [run,push,ih,Nat.pow_succ] <;> grind

theorem boundCross (ss : List N) (K p l d : Nat) (kp : 1 ≤ K) :
    run ss (ld K) p l d ≤ run ss (cross K) p l d := by
  induction ss generalizing p l d with
  | nil =>
    have h : min l d ≤ min (max (K*p) l) (K*d) := by
      have hh := Nat.mul_le_mul_right d kp
      omega
    have j : min l d ≤ min (max (K*p) l) d := by omega
    have t : min l d ≤ min l (K*d) := by
      have hh := Nat.mul_le_mul_right d kp
      omega
    have hj := Nat.mul_le_mul_left (K-1) j
    have ht := Nat.mul_le_mul_left (K-1) t
    have eq : K*K*min l d = ((K-1)+1)*((K-1)+1)*min l d := by
      rw [Nat.sub_add_cancel kp]
    simp only [run,ld,cross]
    rw [eq]
    grind
  | cons s ss ih =>
    cases s <;> simp only [run,push] <;>
      repeat first | apply Nat.add_le_add | exact ih _ _ _

theorem pureX (ss : List N) (K p l d : Nat) (hs : ∀ s ∈ ss, s = N.xzz) :
    run ss (cross K) p l d = cross K (p*2^ss.length*2^ss.length) (l*2^ss.length) d := by
  induction ss generalizing p l d with
  | nil => simp [run]
  | cons s ss ih =>
    simp at hs
    rw [hs.1]
    simp [run,push,ih _ _ _ hs.2,Nat.pow_succ,cross] <;> grind

theorem pureZ (ss : List N) (K p l d : Nat) (hs : ∀ s ∈ ss, s = N.zzz) :
    run ss (cross K) p l d = cross K (p*2^ss.length) l (d*2^ss.length) := by
  induction ss generalizing p l d with
  | nil => simp [run]
  | cons s ss ih =>
    simp at hs
    rw [hs.1]
    simp [run,push,ih _ _ _ hs.2,Nat.pow_succ,cross] <;> grind

end QuantAge.FixedCount
