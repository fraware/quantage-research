import Geometry
set_option maxHeartbeats 3000000
namespace QuantAge.Rows
open QuantAge.Protected QuantAge.Residual QuantAge.Geometry

/- d=1 includes a distinguished column at l. For d=0 the private star
   is disjoint from the rectangle. All other columns start at v. -/
def grid (l m u v d r s t : Nat) : Family Nat := fun e =>
  (e.1=l ∧ ((d=1 ∧ interval m r e.2) ∨ interval u t e.2)) ∨
  (interval m r e.1 ∧ interval v (s-d) e.2)

theorem locate (F : Family Nat) (code : Nat × Nat → Nat)
    (inj : ∀ e f, F e → F f → code e = code f → e=f)
    (query : ∀ k : Nat, 0<k → ∃ Q : Mask Nat, ∀ e, F e → (inside Q e ↔ code e < k))
    (h j : Nat) (A : Family Nat) (sub : ∀ e, A e → F e)
    (rangeA : ∀ e, A e → j ≤ code e ∧ code e < j+2^h) :
    feasible none h A := by
  induction h generalizing j A with
  | zero =>
    refine ⟨.leaf,Nat.le_refl _,?_⟩
    rw [works]
    intro e f he hf
    apply inj e f (sub e he) (sub f hf)
    have a := rangeA e he
    have b := rangeA f hf
    rw [Nat.pow_zero] at a b
    omega
  | succ h ih =>
    have pos : 0<(2:Nat)^h := Nat.pow_pos (by decide)
    obtain ⟨Q,hq⟩ := query (j+2^h) (by omega)
    have y : feasible none h (cut A Q) := by
      apply ih j _ (fun e he => sub e he.1)
      intro e he
      exact ⟨(rangeA e he.1).1,(hq e (sub e he.1)).mp he.2⟩
    have n : feasible none h (rest A (cut A Q)) := by
      apply ih (j+2^h) _ (fun e he => sub e he.1)
      intro e he
      have a := rangeA e he.1
      rw [Nat.pow_succ] at a
      have b : ¬ code e < j+2^h := fun w => he.2 ⟨he.1,(hq e (sub e he.1)).mpr w⟩
      omega
    exact join Q y n (fun _ a b => ⟨a,b⟩) (fun _ a b => ⟨a,fun e => b e.2⟩)

theorem row (l m u v d s t h : Nat) (lm : l ≤ m) (mu : m+1 ≤ u) (uv : u+t ≤ v)
    (ds : d ≤ s) (cap : s+t ≤ 2^h) : feasible none h (grid l m u v d 1 s t) := by
  let c := fun i : Nat => if i<u then 0 else if i<v then s+(i-u) else d+(i-v)
  refine locate (grid l m u v d 1 s t) (fun e => c e.2) ?_ ?_ h 0 _ (fun _ he => he) ?_
  · intro e f he hf eq
    simp only [grid,interval,c] at he hf eq
    by_cases eu : e.2 < u <;> by_cases ev : e.2 < v <;>
      by_cases fu : f.2 < u <;> by_cases fv : f.2 < v <;>
      simp only [eu,ev,fu,fv,if_true,if_false] at eq <;> apply Prod.ext <;> omega
  · intro k hk
    refine ⟨fun i => i < u ∨ c i < k,?_⟩
    intro e he
    simp only [grid,interval,c,inside] at he ⊢
    split <;> (repeat first | split) <;> omega

  · intro e he
    simp only [grid,interval,c] at he ⊢
    split <;> (repeat first | split) <;> omega

theorem rowCut (l m u v d a b s t k h : Nat)
    (lm : l ≤ m) (mu : m+(a+b) ≤ u) (uv : u+t ≤ v) (ha : 0<a) (hk : k≤t)
    (yes : feasible none h (grid l m u v d a s k))
    (no : feasible none h (grid l (m+a) (u+k) v d b s (t-k))) :
    feasible none (h+1) (grid l m u v d (a+b) s t) := by
  apply join (fun i => i<m+a ∨ interval u k i ∨ v≤i) yes no
  all_goals
    intro e he hm
    simp only [inside,grid,interval] at he hm ⊢
    omega

theorem blocks (k h l m u v d r s t : Nat)
    (lm : l ≤ m) (mu : m+r ≤ u) (uv : u+t ≤ v) (ds : d ≤ s)
    (hr : r ≤ 2^k) (hs : s ≤ 2^h) (cap : r*s+t ≤ 2^(h+k)) :
    feasible none (h+k) (grid l m u v d r s t) := by
  induction k generalizing m r u t with
  | zero =>
    rw [Nat.pow_zero] at hr
    by_cases hz : r=0
    · subst r
      simp only [Nat.zero_mul,Nat.zero_add] at cap
      obtain ⟨tree,ht,ok⟩ := starFits (h+0) l u t (by omega) cap
      refine ⟨tree,ht,shrink ?_ ok⟩
      intro e he
      simp only [star,grid,interval] at he ⊢
      omega
    · have eq : r=1 := by omega
      subst r
      rw [Nat.one_mul] at cap
      exact row l m u v d s t h lm mu uv ds cap
  | succ k ih =>
    rw [Nat.pow_succ] at hr
    rw [Nat.add_succ,Nat.pow_succ] at cap
    let a := min r (2^k)
    let b := r-a
    let w := min t (2^(h+k)-a*s)
    have ab : r=a+b := by unfold b a; omega
    have ha : a≤2^k := by unfold a; omega
    have hb : b≤2^k := by unfold b a; omega
    have fit (i : Nat) (hi : i≤2^k) : i*s ≤ 2^(h+k) := by
      rw [Nat.pow_add,Nat.mul_comm (2^h)]
      exact Nat.mul_le_mul hi hs
    have fa := fit a ha
    have fb := fit b hb
    have eq : r*s=a*s+b*s := by rw [← Nat.add_mul,← ab]
    have left := ih m u a w lm (by omega) (by unfold w; omega) ha (by unfold w; omega)
    by_cases hz : r=0
    · rw [hz]
      rw [hz,Nat.zero_mul,Nat.zero_add,← Nat.pow_succ] at cap
      obtain ⟨tree,ht,ok⟩ := starFits (h+k+1) l u t (by omega) cap
      refine ⟨tree,ht,shrink ?_ ok⟩
      intro e he
      simp only [star,grid,interval] at he ⊢
      omega
    have right := ih (m+a) (u+w) b (t-w) (by omega) (by omega) (by unfold w; omega)
      hb (by unfold w; omega)
    rw [ab]
    exact rowCut l m u v d a b s t w (h+k) lm (by omega) uv
      (by have hp : 0<(2:Nat)^k := Nat.pow_pos (by decide); unfold a; omega)
      (by unfold w; omega) left right

#print axioms blocks
end QuantAge.Rows
