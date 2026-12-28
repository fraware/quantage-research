import Std

/-! A monomial suffix acts on each amplitude by choosing one preimage
and applying a magnitude-preserving map. Invertibility is unnecessary
for equality of the paired records, not for unitarity itself. -/
namespace QuantAge.PhaseBlind

variable {Word Amp Weight : Type}

structure Step (Word Amp : Type) where
  src : Word → Word
  phase : Word → Amp → Amp

def Preserves (mass : Amp → Weight) (g : Step Word Amp) : Prop :=
  ∀ i a, mass (g.phase i a) = mass a

def applyStep (g : Step Word Amp) (v : Word → Amp) (i : Word) : Amp :=
  g.phase i (v (g.src i))

def evolve (v : Word → Amp) : List (Step Word Amp) → Word → Amp
  | [] => v
  | g :: gs => evolve (applyStep g v) gs

theorem suffix (mass : Amp → Weight) (gs : List (Step Word Amp))
    (ok : ∀ g ∈ gs, Preserves mass g) (v w : Word → Amp)
    (same : ∀ i, mass (v i) = mass (w i)) :
    ∀ i, mass (evolve v gs i) = mass (evolve w gs i) := by
  induction gs generalizing v w with
  | nil => exact same
  | cons g gs ih =>
    have h := ok g (by simp)
    apply ih (fun a ha => ok a (by simp [ha]))
    intro i
    unfold applyStep
    rw [h i, h i, same]

theorem invisible (mass : Amp → Weight) (gs : List (Step Word Amp))
    (ok : ∀ g ∈ gs, Preserves mass g) (v : Word → Amp)
    (a b : Word → Amp → Amp)
    (ha : ∀ i z, mass (a i z) = mass z)
    (hb : ∀ i z, mass (b i z) = mass z)
    {Report : Type} (decode : (Word → Weight) → Report) :
    decode (fun i => mass (evolve (fun j => a j (v j)) gs i)) =
    decode (fun i => mass (evolve (fun j => b j (v j)) gs i)) := by
  apply congrArg decode
  funext i
  exact suffix mass gs ok (fun j => a j (v j)) (fun j => b j (v j))
    (fun j => (ha j (v j)).trans (hb j (v j)).symm) i

-- Real and imaginary components with integer scale. This identity
-- clears denominators for rational rotations of arbitrary radius.
theorem rotation (a b x y : Int) :
    (a*x-b*y)^2 + (b*x+a*y)^2 = (a^2+b^2)*(x^2+y^2) := by
  grind

-- A03. H creates a distribution over control bits with target zero.
-- CX then puts every ideal outcome on the even support. Let m be its
-- total integer mass. Replacement probability p/q adds equal mass to
-- each word. Clear the common denominator 4q.
def zz (e₀ e₁ o₀ o₁ : Int) := e₀ + e₁ - o₀ - o₁

theorem replacement (u v p q : Int) :
    zz (4*(q-p)*u+p*(u+v)) (4*(q-p)*v+p*(u+v))
       (p*(u+v)) (p*(u+v)) = 4*(q-p)*(u+v) := by
  unfold zz
  grind

theorem mismatch (d s : Int) (h : d < s) :
    4*d < 4*s-3*(s-d) := by
  omega

-- Counting-only X/Z feedback. Homogeneous identities after clearing
-- denominators. A and B have common integer scale. These do not assert
-- square-root existence, optimality or the analytic affinity bound.
theorem bayesSign (a b r : Int) (hr : r^2 = a^2+b^2) :
    (a*(r+a)-b*(r-b))*(a+b) = r*(a*(r+a)+b*(r-b)) ∧
    (a*(r-a)-b*(r+b))*(a+b) = -r*(a*(r-a)+b*(r+b)) := by
  constructor <;> grind

theorem productUpdate (a b r : Int) (hr : r^2 = a^2+b^2) :
    (a+b)^2-r^2 = 2*a*b := by
  grind

#print axioms bayesSign
#print axioms productUpdate
#print axioms invisible
#print axioms rotation
#print axioms replacement
#print axioms mismatch
end QuantAge.PhaseBlind
