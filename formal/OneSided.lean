import Std

/-! One-sided pure-state discrimination. The first result is over a
real Gram compression of an effect and its complement. The second uses
integer pairs for exact local feedback on the missed-fanout family. -/
namespace QuantAge.OneSided

-- Minimal scalar laws used in the real two-state compression.
structure Scalars (R : Type) where
  z : R
  u : R
  mul : R → R → R
  sub : R → R → R
  le : R → R → Prop
  refl : ∀ a, le a a
  zeroMul : ∀ a, mul z a = z
  oneMul : ∀ a, mul u a = a
  selfSub : ∀ a, sub a a = z
  eqOfSub : ∀ a b, sub a b = z → a = b
  square : ∀ a, le (mul a a) z → a = z

variable {R : Type}

-- Unit target, overlap c after phase alignment. Entries are target
-- acceptance x, real cross term y, alternative acceptance t.
def bounds (s : Scalars R) (c x y t : R) : Prop :=
  s.le (s.mul y y) (s.mul x t) ∧
  s.le (s.mul (s.sub c y) (s.sub c y)) (s.mul (s.sub s.u x) (s.sub s.u t))

theorem lower (s : Scalars R) (c x y t : R) (h : bounds s c x y t)
    (perfect : x = s.u) : y = c ∧ s.le (s.mul c c) t := by
  subst x
  obtain ⟨hp, hn⟩ := h
  rw [s.selfSub, s.zeroMul] at hn
  have eq := s.eqOfSub c y (s.square _ hn)
  rw [← eq, s.oneMul] at hp
  exact ⟨eq.symm, hp⟩

theorem attained (s : Scalars R) (c : R) :
    bounds s c s.u c (s.mul c c) := by
  unfold bounds
  rw [s.oneMul, s.selfSub c, s.selfSub s.u, s.zeroMul, s.zeroMul]
  exact ⟨s.refl _, s.refl _⟩

-- (a,b) encodes a + b sqrt(2). The implicit denominator of each
-- first/last local projector is 4. A middle X outcome contributes 1/2.
abbrev Quad := Int × Int

def add (x y : Quad) : Quad := (x.1+y.1, x.2+y.2)
def mul (x y : Quad) : Quad :=
  (x.1*y.1+2*x.2*y.2, x.1*y.2+x.2*y.1)

structure Sym where
  a : Quad
  b : Quad
  d : Quad
deriving DecidableEq

def proj (s : Bool) : Sym :=
  let r : Int := if s then 1 else -1
  ⟨(2,r), (0,-r), (2,-r)⟩

def conjugate (h : Bool) (p : Sym) : Sym :=
  ⟨p.a, mul (if h then (-1,0) else (1,0)) p.b, p.d⟩

def valid (p : Sym) : Prop :=
  add (mul p.a p.a) (mul p.b p.b) = mul (4,0) p.a ∧
  add (mul p.a p.b) (mul p.b p.d) = mul (4,0) p.b ∧
  add (mul p.b p.b) (mul p.d p.d) = mul (4,0) p.d ∧
  add p.a p.d = (4,0)

theorem projectors (s h : Bool) :
    valid (conjugate h (proj s)) ∧
    add (proj s).a (proj (!s)).a = (4,0) ∧
    add (proj s).b (proj (!s)).b = (0,0) ∧
    add (proj s).d (proj (!s)).d = (4,0) := by
  cases s <;> cases h <;> unfold valid <;> decide

-- After phase removal the unnormalized endpoint vectors are
-- |00> + H|11> and |00> + |10>, H = (-1)^h. Compute all three entries
-- of the Gram matrix for the accepting product of endpoint projectors.
def leaf (s h : Bool) : Sym :=
  let p := proj s
  let f := conjugate h p
  let sign : Quad := if h then (-1,0) else (1,0)
  let aa := mul p.a f.a
  let ab := mul p.b f.a
  let bb := mul p.b f.b
  ⟨add (add aa (mul sign bb)) (add (mul sign bb) (mul (mul sign sign) (mul p.d f.d))),
   add (add aa ab) (mul sign (add bb (mul p.d f.b))),
   add (add aa ab) (add ab (mul p.d f.a))⟩

theorem leafExact (s h : Bool) : leaf s h = ⟨(16,0),(8,0),(4,0)⟩ := by
  cases s <;> cases h <;> decide

def plus (x y : Sym) : Sym := ⟨add x.a y.a, add x.b y.b, add x.d y.d⟩

def tree : Nat → Bool → Sym
  | 0, h => plus (leaf false h) (leaf true h)
  | k+1, h => plus (tree k h) (tree k (!h))

def units : Nat → Int
  | 0 => 8
  | k+1 => units k + units k

theorem unitsPositive (k : Nat) : 0 < units k := by
  induction k with
  | zero => decide
  | succ k ih => rw [units]; omega

-- For k = n-2 the common denominator is 4 * units k = 32 * 2^k.
theorem feedback (k : Nat) (h : Bool) :
    tree k h = ⟨(4 * units k,0),(2 * units k,0),(units k,0)⟩ := by
  induction k generalizing h with
  | zero => cases h <;> decide
  | succ k ih =>
    rw [tree, ih h, ih (!h), units]
    simp [plus, add, Int.mul_add]


-- Decode by dividing by the common denominator. Only normalization
-- and products of exactly representable rationals enter this bridge.
theorem optimum (k : Nat) (h : Bool) (s : Scalars R) (read : Quad → R)
    (norm : read (4 * units k, 0) = s.u)
    (product : ∀ a b t : Int, a*b = (4 * units k)*t →
      s.mul (read (a,0)) (read (b,0)) = read (t,0)) :
    let g := tree k h
    let c := read (2 * units k, 0)
    read g.a = s.u ∧ read g.b = c ∧
    bounds s c (read g.a) (read g.b) (read g.d) ∧
    ∀ x y t, bounds s c x y t → x = s.u → s.le (read g.d) t := by
  have sq := product (2 * units k) (2 * units k) (units k) (by grind)
  rw [feedback]
  dsimp only
  rw [norm, ← sq]
  exact ⟨rfl, rfl, attained s _, fun x y t ht hx => (lower s _ x y t ht hx).2⟩

#print axioms optimum
#print axioms lower
#print axioms attained
#print axioms projectors
#print axioms leafExact
#print axioms unitsPositive
#print axioms feedback
end QuantAge.OneSided
