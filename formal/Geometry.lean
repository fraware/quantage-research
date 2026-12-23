import Residual
import Five

namespace QuantAge.Geometry
open QuantAge.Protected QuantAge.Residual

/- Intervals may have gaps. This avoids silently assuming that the compressed
   row indices can be reused as physical labels in the two children. -/
def interval (i n j : Nat) := i ≤ j ∧ j < i+n

def coneGraph (l u v r s t : Nat) : Family Nat := fun e =>
  (e.1 = l ∧ (interval l r e.2 ∨ interval u t e.2)) ∨
  (interval l r e.1 ∧ interval v (s-1) e.2)

def hookGraph (l m u v s t : Nat) : Family Nat := fun e =>
  (e.1 = l ∧ (interval m 3 e.2 ∨ interval u t e.2)) ∨
  (interval m 3 e.1 ∧ interval v (s-1) e.2)

def Cone (r s t h : Nat) := ∀ l u v, l+r ≤ u → u+t ≤ v →
    feasible none h (coneGraph l u v r s t)
def Hook (s t h : Nat) := ∀ l m u v, l < m → m+3 ≤ u → u+t ≤ v →
    feasible none h (hookGraph l m u v s t)

theorem coneCut (s t k h : Nat) (hk : k ≤ t)
    (yes : Cone 2 s k h) (no : Hook s (t-k) h) : Cone 5 s t (h+1) := by
  intro l u v hu hv
  apply join (fun i => i < l+2 ∨ interval u k i ∨ v ≤ i)
    (yes l u v (by omega) (by omega))
    (no l (l+2) (u+k) v (by omega) (by omega) (by omega))
  all_goals
    intro e he hm
    simp only [inside,coneGraph,hookGraph,interval] at he hm ⊢
    omega

theorem peelCut (a b y h : Nat) (hy : y ≤ b)
    (yes : Sol a y h) (no : Cone (a+1) (b-y+1) y h) : Sol (a+1) b (h+1) := by
  intro l
  apply join (interval (l+1) (a+y)) (yes (l+1))
    (no l (l+a+1) (l+a+1+y) (by omega) (by omega))
  all_goals
    intro e he hm
    simp only [inside,coneGraph,interval,R] at he hm ⊢
    omega

theorem restrictSol (a b c h : Nat) (le : b ≤ c) (w : Sol a c h) : Sol a b h := by
  intro l
  obtain ⟨t,ht,ok⟩ := w l
  refine ⟨t,ht,shrink ?_ ok⟩
  intro e he
  unfold R at he ⊢
  omega

def budget (f : Nat → Prop) (P : Nat) := ∀ h : Nat, P=2^h → f h

theorem half {P h : Nat} (eq : 2*P=2^h) :
    ∃ k, h=k+1 ∧ P=2^k := by
  cases h with
  | zero => simp at eq; omega
  | succ k =>
    rw [Nat.pow_succ] at eq
    exact ⟨k,rfl,by omega⟩

structure Terminals : Prop where
  two : ∀ b h, 3+2*b ≤ 2^h → Sol 2 b h
  rows : ∀ r s t h, 1 ≤ s → r*s+t ≤ 2^h → 4*s ≤ 2^h → r ≤ 4 → 1 ≤ r → Cone r s t h
  binary : ∀ s t h, 1 ≤ s → 2*s+t ≤ 2^h → Cone 2 s t h
  hook : ∀ s t h, 1 ≤ s → 3*s+t ≤ 2^h → Hook s t h
  first : ∀ b h, Sol 5 b h → ∃ x y : Nat, x ≤ 5 ∧ y ≤ b ∧
    x*(x+1+2*y) ≤ 2^h ∧ 2*(15+5*b) ≤ 2^h+x*(x+1+2*y)

def rules (t : Terminals) : QuantAge.Five.Rules where
  R a b := budget (Sol a b)
  C r s k := budget (Cone r s k)
  hook s k := budget (Hook s k)
  restrict a b c P le w h eq := restrictSol a b c h le (w h eq)
  two b P hb h eq := t.two b h (by omega)
  rows r s k P hs h1 h2 h3 h4 h eq := t.rows r s k h hs (by omega) (by omega) h3 h4
  binary s k P hs hm h eq := t.binary s k h hs (by omega)
  threeHook s k P hs hm h eq := t.hook s k h hs (by omega)
  splitCone s n k P hk left right h eq := by
    obtain ⟨j,rfl,hj⟩ := half eq
    exact coneCut s n k j hk (left j hj) (right j hj)
  peel a b y P le left right h eq := by
    obtain ⟨j,rfl,hj⟩ := half eq
    exact peelCut a b y j le (left j hj) (right j hj)
  allColumns b P left right h eq := by
    obtain ⟨j,rfl,hj⟩ := half eq
    exact split 3 2 b j (left j hj) (right j hj)
  necessary b h ok := t.first b h (ok h rfl)

theorem exactFive (t : Terminals) (b h : Nat) (cap : 15+5*b ≤ 2^h) :
    (Sol 5 b h ↔ 15+5*b+1 ≠ 2^h) ∧ Sol 5 b (h+1) := by
  obtain ⟨main,extra⟩ := QuantAge.Five.classification (rules t) b h cap
  refine ⟨⟨?_,fun ne => (main.mpr ne) h rfl⟩,extra (h+1) rfl⟩
  intro ok
  apply main.mp
  change budget (Sol 5 b) (2^h)
  intro k eq
  have he : h = k := by
    by_cases hlt : h < k
    · have lt : (2:Nat)^h < 2^k := Nat.pow_lt_pow_right (by decide) hlt
      omega
    by_cases klt : k < h
    · have lt : (2:Nat)^k < 2^h := Nat.pow_lt_pow_right (by decide) klt
      omega
    omega
  exact he ▸ ok

#print axioms coneCut
#print axioms peelCut
#print axioms exactFive
end QuantAge.Geometry
