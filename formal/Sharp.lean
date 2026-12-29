import Std

/-! The two-setting GHZ identification region. All probabilities use a common
    positive integer denominator m. The four cat-basis populations and the
    fidelity numerator use denominator 2m. See phase17/SHARP.md. -/
namespace QuantAge.Sharp

def mag (x : Int) := if x < 0 then -x else x

def lo (m p x : Int) := if p + mag x ≤ m then p else 2*p + mag x - m
def hi (m p x : Int) := if 2*p ≤ m + mag x then 2*p else m + mag x

structure Cats where
  ep : Int
  em : Int
  op : Int
  om : Int

-- ep/em are the two endpoint GHZ states. op/om aggregate all other pairs.
def Fits (w : Cats) (m p x f : Int) : Prop :=
  0 ≤ w.ep ∧ 0 ≤ w.em ∧ 0 ≤ w.op ∧ 0 ≤ w.om ∧
  w.ep + w.em = 2*p ∧ w.op + w.om = 2*(m-p) ∧
  w.ep - w.em + w.op - w.om = 2*x ∧
  (w.ep = f ∨ w.em = f) ∧ w.ep ≤ f ∧ w.em ≤ f

def inside (m p x f : Int) : Prop :=
  p ≤ f ∧ 2*p + mag x - m ≤ f ∧ f ≤ 2*p ∧ f ≤ m + mag x

theorem bounds (m p x f : Int) :
    inside m p x f ↔ lo m p x ≤ f ∧ f ≤ hi m p x := by
  unfold inside lo hi
  split <;> split <;> omega

theorem necessary (w : Cats) (m p x f : Int) (h : Fits w m p x f) :
    inside m p x f := by
  unfold Fits at h
  unfold inside mag
  split <;> omega

-- Assign the larger endpoint weight to the observed parity sign.
def realize (m p x f : Int) : Cats :=
  if x < 0 then ⟨2*p-f, f, m-2*p+x+f, m-x-f⟩
  else ⟨f, 2*p-f, m+x-f, m-2*p-x+f⟩

theorem attainable (m p x f : Int) (h : inside m p x f) :
    Fits (realize m p x f) m p x f := by
  by_cases hx : x < 0
  · simp only [inside, mag, hx, if_true] at h
    rw [realize, if_pos hx]
    change 0 ≤ 2*p-f ∧ 0 ≤ f ∧ 0 ≤ m-2*p+x+f ∧ 0 ≤ m-x-f ∧
      2*p-f + f = 2*p ∧ m-2*p+x+f + (m-x-f) = 2*(m-p) ∧
      2*p-f - f + (m-2*p+x+f) - (m-x-f) = 2*x ∧
      (2*p-f = f ∨ f = f) ∧ 2*p-f ≤ f ∧ f ≤ f
    omega
  · simp only [inside, mag, hx, if_false] at h
    rw [realize, if_neg hx]
    change 0 ≤ f ∧ 0 ≤ 2*p-f ∧ 0 ≤ m+x-f ∧ 0 ≤ m-2*p-x+f ∧
      f + (2*p-f) = 2*p ∧ m+x-f + (m-2*p-x+f) = 2*(m-p) ∧
      f - (2*p-f) + (m+x-f) - (m-2*p-x+f) = 2*x ∧
      (f = f ∨ 2*p-f = f) ∧ f ≤ f ∧ 2*p-f ≤ f
    omega

theorem sharp (m p x f : Int) :
    (∃ w, Fits w m p x f) ↔ lo m p x ≤ f ∧ f ≤ hi m p x := by
  rw [← bounds]
  constructor
  · rintro ⟨w, hw⟩
    exact necessary w m p x f hw
  · exact fun h => ⟨_, attainable m p x f h⟩

theorem endpoints (m p x : Int) (hp : 0 ≤ p) (hpm : p ≤ m)
    (hx : -m ≤ x) (hxm : x ≤ m) :
    (∃ w, Fits w m p x (lo m p x)) ∧ (∃ w, Fits w m p x (hi m p x)) := by
  rw [sharp, sharp]
  have h : 0 ≤ mag x ∧ mag x ≤ m := by
    unfold mag
    split <;> omega
  unfold lo hi
  split <;> split <;> omega

-- Simultaneous perturbation. Use scale nm for n shots per setting.
-- d bounds the error in each Bernoulli frequency numerator. Signed
-- parity is twice the parity-plus frequency minus one.
theorem enclose (m p x f z y d : Int) (h : inside m p x f)
    (hz : -d ≤ z-p ∧ z-p ≤ d) (hy : -2*d ≤ y-x ∧ y-x ≤ 2*d) :
    lo m z y - 4*d ≤ f ∧ f ≤ hi m z y + 2*d := by
  have he : -2*d ≤ mag y - mag x ∧ mag y - mag x ≤ 2*d := by
    unfold mag
    split <;> split <;> omega
  unfold inside at h
  unfold lo hi
  split <;> split <;> omega

-- Weighted Bernoulli paths. Each step has a success labels and m-a failures.
-- t is the accumulated centered numerator. This is a specification, not
-- a recommendation to enumerate the exponentially many paths.
def mass (m : Int) : Nat → Int
  | 0 => 1
  | n+1 => m * mass m n

def bad (m a d : Int) : Nat → Int → Int
  | 0, t => if d < t ∨ t < -d then 1 else 0
  | n+1, t => a * bad m a d n (t+m-a) + (m-a) * bad m a d n (t-a)

private theorem square (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have := Int.mul_nonneg hn hn
    grind

theorem massNonneg (m : Int) (hm : 0 ≤ m) (n : Nat) : 0 ≤ mass m n := by
  induction n with
  | zero => simp [mass]
  | succ n ih => exact Int.mul_nonneg hm ih

set_option maxHeartbeats 800000 in
theorem finiteTail (m a d : Int) (ha : 0 ≤ a) (ham : a ≤ m) (hd : 0 ≤ d)
    (n : Nat) (t : Int) :
    4*d*d * bad m a d n t ≤ mass m n * (4*t*t + (n:Int)*m*m) := by
  induction n generalizing t with
  | zero =>
    simp only [mass, bad, show ((0:Nat):Int) = 0 by rfl]
    split
    · rename_i h
      rcases h with ht | ht
      · have := Int.mul_nonneg (show 0 ≤ t-d by omega) (show 0 ≤ t+d by omega)
        grind
      · have := Int.mul_nonneg (show 0 ≤ -t-d by omega) (show 0 ≤ -t+d by omega)
        grind
    · have := square t
      grind
  | succ n ih =>
    have hm : 0 ≤ m := by omega
    have h1 := Int.mul_le_mul_of_nonneg_left (ih (t+m-a)) ha
    have h2 := Int.mul_le_mul_of_nonneg_left (ih (t-a)) (show 0 ≤ m-a by omega)
    have h3 := Int.mul_nonneg (Int.mul_nonneg hm (massNonneg m hm n)) (square (m-2*a))
    rw [bad, mass, show ((n.succ : Nat) : Int) = (n:Int)+1 by omega]
    grind

-- Marginal union budget. No cross-setting independence needed.
theorem joint (m a b d : Int) (ha : 0 ≤ a) (ham : a ≤ m)
    (hb : 0 ≤ b) (hbm : b ≤ m) (hd : 0 ≤ d) (n : Nat) :
    4*d*d * (bad m a d n 0 + bad m b d n 0) ≤ 2 * mass m n * (n:Int)*m*m := by
  have h1 := finiteTail m a d ha ham hd n 0
  have h2 := finiteTail m b d hb hbm hd n 0
  grind

#print axioms sharp
#print axioms endpoints
#print axioms enclose
#print axioms finiteTail
#print axioms joint
end QuantAge.Sharp
