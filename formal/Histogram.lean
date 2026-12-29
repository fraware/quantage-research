import Std

/-! Block allocation for a complete Z population histogram and signed X parity.
    Common integer units. Endpoint population p, endpoint coherence cap a,
    remaining caps bs and parity x have denominator m. The larger overlap f
    with the two signed GHZ projectors has denominator 2m. Physical reduction
    and irrational capacities are discussed in core/HISTOGRAM.md. -/
namespace QuantAge.Histogram

def mag (x : Int) := if x < 0 then -x else x

def valid : List Int → Prop
  | [] => True
  | b :: bs => 0 ≤ b ∧ valid bs

def total : List Int → Int
  | [] => 0
  | b :: bs => b + total bs

-- Explicit signed contribution for every complementary pair in supplied order.
def fits : List Int → List Int → Prop
  | [], [] => True
  | b :: bs, y :: ys => -b ≤ y ∧ y ≤ b ∧ fits bs ys
  | _, _ => False

def clip (b r : Int) := if r < -b then -b else if b < r then b else r

def allocate : List Int → Int → List Int
  | [], _ => []
  | b :: bs, r => clip b r :: allocate bs (r - clip b r)

theorem nonneg (bs : List Int) (h : valid bs) : 0 ≤ total bs := by
  induction bs with
  | nil => simp [total]
  | cons b bs ih =>
    rw [valid] at h
    rw [total]
    exact Int.add_nonneg h.1 (ih h.2)

theorem bounded (bs ys : List Int) (h : fits bs ys) :
    -total bs ≤ total ys ∧ total ys ≤ total bs := by
  induction bs generalizing ys with
  | nil => cases ys <;> simp [fits, total] at *
  | cons b bs ih =>
    cases ys with
    | nil => simp [fits] at h
    | cons y ys =>
      rw [fits] at h
      have htail := ih ys h.2.2
      rw [total, total]
      omega

theorem construct (bs : List Int) (r : Int) (h : valid bs)
    (hr : -total bs ≤ r ∧ r ≤ total bs) :
    fits bs (allocate bs r) ∧ total (allocate bs r) = r := by
  induction bs generalizing r with
  | nil =>
    simp only [total] at hr
    exact ⟨by simp [allocate, fits], by simp only [allocate, total]; omega⟩
  | cons b bs ih =>
    rw [valid] at h
    rw [total] at hr
    have ht := nonneg bs h.2
    have hs : -b ≤ clip b r ∧ clip b r ≤ b ∧
        -total bs ≤ r - clip b r ∧ r - clip b r ≤ total bs := by
      unfold clip
      split
      · omega
      · split <;> omega
    obtain ⟨hy, he⟩ := ih (r - clip b r) h.2 hs.2.2
    rw [allocate, fits, total, he]
    exact ⟨⟨hs.1, hs.2.1, hy⟩, by omega⟩

theorem compatible (bs : List Int) (x : Int) (h : valid bs) :
    (∃ ys, fits bs ys ∧ total ys = x) ↔ mag x ≤ total bs := by
  constructor
  · rintro ⟨ys, hy, hx⟩
    have := bounded bs ys hy
    unfold mag
    split <;> omega
  · intro hx
    refine ⟨allocate bs x, construct bs x h ?_⟩
    unfold mag at hx
    split at hx <;> omega

def lower (p x b : Int) := p + (if mag x ≤ b then 0 else mag x - b)
def upper (p x a b : Int) := p + (if a ≤ mag x + b then a else mag x + b)
def orient (x c : Int) := if x < 0 then -c else c

def witness (bs : List Int) (p x f : Int) :=
  let y := orient x (f-p)
  y :: allocate bs (x-y)

def realizes (bs : List Int) (p x a f : Int) (ys : List Int) : Prop :=
  fits (a :: bs) ys ∧ total ys = x ∧
    ∃ y zs, ys = y :: zs ∧ p + mag y = f

theorem necessary (bs ys : List Int) (p x a f : Int)
    (h : realizes bs p x a f ys) :
    lower p x (total bs) ≤ f ∧ f ≤ upper p x a (total bs) := by
  obtain ⟨hw, hx, y, zs, rfl, hf⟩ := h
  rw [fits] at hw
  rw [total] at hx
  have ht := bounded bs zs hw.2.2
  unfold lower upper
  have hc : 0 ≤ mag y ∧ mag y ≤ a ∧ mag x - total bs ≤ mag y ∧
      mag y ≤ mag x + total bs := by
    unfold mag
    split <;> split <;> omega
  split <;> split <;> omega

theorem sufficient (bs : List Int) (p x a f : Int) (hb : valid bs)
    (h : lower p x (total bs) ≤ f ∧ f ≤ upper p x a (total bs)) :
    realizes bs p x a f (witness bs p x f) := by
  have hd : 0 ≤ f-p ∧ f-p ≤ a ∧ mag x - total bs ≤ f-p ∧
      f-p ≤ mag x + total bs := by
    unfold lower upper at h
    split at h <;> split at h <;> omega
  let y := orient x (f-p)
  have hy : -a ≤ y ∧ y ≤ a ∧ p + mag y = f ∧
      -total bs ≤ x-y ∧ x-y ≤ total bs := by
    by_cases hs : x < 0
    · simp only [mag, hs, if_true] at hd
      simp only [y, orient, mag, hs, if_true]
      split <;> omega
    · simp only [mag, hs, if_false] at hd
      simp only [y, orient, mag, hs, if_false]
      split <;> omega
  obtain ⟨hz, he⟩ := construct bs (x-y) hb hy.2.2.2
  change fits (a :: bs) (y :: allocate bs (x-y)) ∧
    total (y :: allocate bs (x-y)) = x ∧
    ∃ u zs, y :: allocate bs (x-y) = u :: zs ∧ p + mag u = f
  rw [fits, total, he]
  exact ⟨⟨hy.1,hy.2.1,hz⟩, by omega, y, _, rfl, hy.2.2.1⟩

theorem sharp (bs : List Int) (p x a f : Int) (hb : valid bs) :
    (∃ ys, realizes bs p x a f ys) ↔
      lower p x (total bs) ≤ f ∧ f ≤ upper p x a (total bs) := by
  constructor
  · rintro ⟨ys, hy⟩
    exact necessary bs ys p x a f hy
  · exact fun h => ⟨_, sufficient bs p x a f hb h⟩

theorem endpoints (bs : List Int) (p x a : Int) (hb : valid bs)
    (ha : 0 ≤ a) (hx : mag x ≤ a + total bs) :
    (∃ ys, realizes bs p x a (lower p x (total bs)) ys) ∧
    (∃ ys, realizes bs p x a (upper p x a (total bs)) ys) := by
  have ht := nonneg bs hb
  have hm : 0 ≤ mag x := by unfold mag; split <;> omega
  have h : lower p x (total bs) ≤ upper p x a (total bs) := by
    unfold lower upper
    split <;> split <;> omega
  exact ⟨⟨_, sufficient bs p x a (lower p x (total bs)) hb ⟨by omega, h⟩⟩,
         ⟨_, sufficient bs p x a (upper p x a (total bs)) hb ⟨h, by omega⟩⟩⟩

-- Given compatibility, distinguish a singleton interval from irreducible ambiguity.
theorem singleton (bs : List Int) (p x a : Int) (hb : valid bs)
    (ha : 0 ≤ a) (hx : mag x ≤ a + total bs) :
    lower p x (total bs) = upper p x a (total bs) ↔
      a = 0 ∨ total bs = 0 ∨ mag x = a + total bs := by
  have ht := nonneg bs hb
  have hm : 0 ≤ mag x := by unfold mag; split <;> omega
  unfold lower upper
  split <;> split <;> omega

#print axioms singleton
#print axioms construct
#print axioms compatible
#print axioms sharp
#print axioms endpoints
end QuantAge.Histogram
