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

theorem baseline (f : N → Nat) (c : Nat) (ss : List N) (hf : ∀ s, c ≤ f s) :
    c^ss.length ≤ prod f ss := by
  induction ss with
  | nil => simp [prod]
  | cons s ss ih =>
    simp only [prod,List.length_cons,Nat.pow_succ]
    rw [Nat.mul_comm]
    exact Nat.mul_le_mul (hf s) ih

theorem restrictProd (f : N → Nat) (c : Nat) (ss : List N)
    (hf : ∀ s, c ≤ f s) (h : prod f ss < 2*c^ss.length) :
    ∀ s ∈ ss, f s < 2*c := by
  induction ss with
  | nil => simp
  | cons s ss ih =>
    simp only [prod,List.length_cons,Nat.pow_succ] at h
    have low := baseline f c ss hf
    have low' := hf s
    simp only [List.forall_mem_cons]
    constructor
    · apply Nat.lt_of_not_ge; intro ht
      have hh := Nat.mul_le_mul (show 2*c ≤ f s by omega) low
      grind
    · apply ih
      apply Nat.lt_of_not_ge; intro ht
      have hh := Nat.mul_le_mul low' (show 2*c^ss.length ≤ prod f ss by omega)
      grind

theorem xvalue (K M : Nat) (kp : 1 ≤ K) (mp : 1 ≤ M) :
    cross K (M*M) M 1 = K*K + (K-1)*min M K := by
  have hm := Nat.mul_le_mul mp mp
  have hk : K ≤ K*(M*M) := by simpa using Nat.mul_le_mul_left K hm
  have h : K ≤ max (K*(M*M)) M := by omega
  unfold cross
  rw [Nat.mul_one, Nat.min_eq_right h, Nat.min_eq_right (show 1 ≤ max (K*(M*M)) M by omega),
      Nat.min_eq_right mp]
  have e : K-1+1 = K := Nat.sub_add_cancel kp
  have g := congrArg (fun t => t*t) e
  grind

theorem zvalue (K M : Nat) (kp : 1 ≤ K) (mp : 1 ≤ M) :
    K*K + (K-1)*min M K ≤ cross K M 1 M := by
  have h : M ≤ K*M := by simpa using Nat.mul_le_mul_right M kp
  have t := Nat.mul_le_mul_left (K-1) (Nat.min_le_left M K)
  have hk : K ≤ K*M := by simpa using Nat.mul_le_mul_left K mp
  unfold cross
  rw [Nat.max_eq_left (show 1 ≤ K*M by omega), Nat.min_self,
      Nat.min_eq_right h, Nat.min_eq_left (show 1 ≤ K*M by omega), Nat.min_eq_left mp]
  have e : K-1+1 = K := Nat.sub_add_cancel kp
  have g := congrArg (fun t => t*t) e
  grind

def risk (ss : List N) (K : Nat) :=
  run ss (cd K) 1 1 1 + run ss (pl K) 1 1 1 + run ss (cross K) 1 1 1

theorem riskLower (ss : List N) (K : Nat) (kp : 1 ≤ K) :
    numerator K (2^ss.length) ≤ risk ss K := by
  let M := 2^ss.length
  have mp : 1 ≤ M := Nat.one_le_pow _ _ (by decide)
  have ha : M ≤ prod A ss := baseline A 2 ss (by intro s; cases s <;> decide)
  have hb : M ≤ prod B ss := baseline B 2 ss (by intro s; cases s <;> decide)
  have hu : 1 ≤ prod U ss := by simpa using baseline U 1 ss (by intro s; cases s <;> decide)
  have hv : 1 ≤ prod V ss := by simpa using baseline V 1 ss (by intro s; cases s <;> decide)
  have hc := boundCross ss K 1 1 1 kp
  rw [evalLD, Nat.mul_one, Nat.mul_one] at hc
  have hm : M ≤ prod A ss*K := by simpa using Nat.mul_le_mul ha kp
  have hpl := Nat.mul_le_mul_right K
      (show M ≤ min (prod A ss*K) (prod B ss) by omega)
  have hld := Nat.mul_le_mul_left (K*K) (show 1 ≤ min (prod U ss) (prod V ss) by omega)
  have bonus := Nat.mul_le_mul (Nat.sub_le K 1) (Nat.min_le_left M K)
  have bonus' := Nat.mul_le_mul (Nat.sub_le K 1) (Nat.min_le_right M K)
  unfold numerator risk
  rw [evalCD,evalPL]
  simp only [Nat.mul_one] at *
  change K*M*M + K*M + K*K + (K-1)*min M K ≤ K*M*M +
    min (prod A ss*K) (prod B ss)*K + run ss (cross K) 1 1 1
  by_cases hk : K = 1
  · subst K; simp at *; omega
  by_cases h : 2*M ≤ prod B ss
  · have hh := Nat.mul_le_mul ha (show 2 ≤ K by omega)
    rw [Nat.mul_comm M 2] at hh
    have := Nat.mul_le_mul_right K (show 2*M ≤ min (prod A ss*K) (prod B ss) by omega)
    grind
  have noRev := restrictProd B 2 ss (by intro s; cases s <;> decide) (by omega)
  by_cases hz : prod U ss < 2
  · have only := restrictProd U 1 ss (by intro s; cases s <;> decide) (by simpa using hz)
    have allz : ∀ s ∈ ss, s = N.zzz := by
      intro s hs
      have z := only s hs
      cases s <;> first | rfl | contradiction | exact absurd z (by decide)
    rw [pureZ _ _ _ _ _ allz,Nat.one_mul]
    have := zvalue K M kp mp
    grind
  by_cases hx : prod V ss < 2
  · have only := restrictProd V 1 ss (by intro s; cases s <;> decide) (by simpa using hx)
    have allx : ∀ s ∈ ss, s = N.xzz := by
      intro s hs
      have x := only s hs
      have b := noRev s hs
      cases s <;> simp [V,B] at x b ⊢
    rw [pureX _ _ _ _ _ allx,Nat.one_mul,xvalue _ _ kp mp]
    grind
  have := Nat.mul_le_mul_left (K*K) (show 2 ≤ min (prod U ss) (prod V ss) by omega)
  grind

theorem allX (m : Nat) (K : Nat) (kp : 1 ≤ K) :
    risk (List.replicate m N.xzz) K = numerator K (2^m) := by
  let ss := List.replicate m N.xzz
  have hb : prod B (List.replicate m N.xzz) = 2^m := by
    induction m with
    | zero => rfl
    | succ m ih => rw [List.replicate_succ, prod, ih, Nat.pow_succ, Nat.mul_comm]; rfl
  have hh : ∀ s ∈ ss, s = N.xzz := by simp [ss]
  have ha := baseline A 2 ss (by intro s; cases s <;> decide)
  rw [show ss.length = m by simp [ss]] at ha
  have hp : 2^m ≤ prod A ss*K := by simpa using Nat.mul_le_mul ha kp
  unfold risk numerator
  rw [evalCD,evalPL,pureX _ _ _ _ _ hh,hb,List.length_replicate]
  simp only [Nat.mul_one,Nat.one_mul]
  rw [Nat.min_eq_right hp,xvalue K _ kp (Nat.one_le_pow _ _ (by decide))]
  grind

theorem fixedOptimal (h k : Nat) (ss : List N) (len : k + ss.length = h) :
    risk (List.replicate (h-target h) N.xzz) (2^target h) ≤ risk ss (2^k) := by
  rw [allX _ _ (Nat.one_le_pow _ _ (by decide))]
  have hh := bestCount h k (by omega)
  unfold score at hh
  rw [show h-k = ss.length by omega] at hh
  exact Nat.le_trans hh (riskLower _ _ (Nat.one_le_pow _ _ (by decide)))

#print axioms fixedOptimal
end QuantAge.FixedCount
