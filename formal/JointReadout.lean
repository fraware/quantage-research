import Std

/-! Integer identities with scaling explicit. The analytic concentration
    and the correspondence to a device are outside these reductions. -/
namespace QuantAge.JointReadout

-- p has denominator m. s and r denote science and reference coordinates.
-- If each coordinate moves by at most t, the scaled contrast moves
-- by at most (m+p)t. Only the two relevant one-sided bounds are needed.
theorem separation (m p s₀ s₁ r₀ r₁ t gap : Int)
    (hm : 0 ≤ m) (hp : 0 ≤ p)
    (contrast : gap ≤ (m*s₁-p*r₁) - (m*s₀-p*r₀))
    (science : s₁-s₀ ≤ t) (reference : r₀-r₁ ≤ t) :
    gap ≤ (m+p)*t := by
  have hs := Int.mul_le_mul_of_nonneg_left science hm
  have hr := Int.mul_le_mul_of_nonneg_left reference hp
  grind

-- Null leakage b, alternative leakage zero. Vacuum responses differ by
-- 2d+t and the reference responses by t. Coordinates here clear m.
theorem touching (m p q a b d t : Int)
    (balance : (m+p)*t = (q-p)*a - (m-p)*b - 2*p*d) :
    q*a - (p*(a+2*d+t)+(m-p)*b) = m*t ∧
    (a+2*d+t-d) - (a+d) = t := by
  constructor <;> grind

-- The continuous allocation problem has its minimum at m*nc=p*ns.
theorem allocation (m p ns nc : Int) :
    (ns+nc)*(m^2*nc+p^2*ns) - (m+p)^2*ns*nc = (m*nc-p*ns)^2 := by
  grind

#print axioms separation
#print axioms touching
#print axioms allocation
end QuantAge.JointReadout
