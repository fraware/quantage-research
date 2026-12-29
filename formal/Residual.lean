import Protected
import Growing

namespace QuantAge.Residual
open QuantAge.Protected QuantAge.Growing

/- Singletons are represented directly as loops. 'none' means there is no
   additional classical vertex in this representation. -/
def R (l a b : Nat) : Family Nat :=
  fun e => l ≤ e.1 ∧ e.1 < l+a ∧ e.1 ≤ e.2 ∧ e.2 < l+a+b

def Rect (l a y q : Nat) : Family Nat :=
  fun e => l ≤ e.1 ∧ e.1 < l+a ∧ l+a+y ≤ e.2 ∧ e.2 < l+a+y+q

def Sol (a b h : Nat) := ∀ l, feasible none h (R l a b)

theorem shrink {t : Tree Nat} {F G : Family Nat} (sub : ∀ e, F e → G e)
    (w : works none t G) : works none t F := by
  induction t generalizing F G with
  | leaf =>
    rw [works] at w ⊢
    exact fun e f u v => w e f (sub e u) (sub f v)
  | ask Q y n iy inn =>
    rw [works] at w ⊢
    refine ⟨w.1, iy (fun e h => ⟨sub e h.1,h.2⟩) w.2.1, inn ?_ w.2.2⟩
    exact fun e h => ⟨sub e h.1,fun k => h.2 ⟨h.1,k.2⟩⟩

theorem join {F Y N : Family Nat} {h : Nat} (Q : Mask Nat)
    (yes : feasible none h Y) (no : feasible none h N)
    (sy : ∀ e, F e → inside Q e → Y e)
    (sn : ∀ e, F e → ¬ inside Q e → N e) : feasible none (h+1) F := by
  obtain ⟨y,hy,wy⟩ := yes
  obtain ⟨n,hn,wn⟩ := no
  refine ⟨.ask Q y n, ?_, ?_⟩
  · rw [height]; omega
  · rw [works]
    exact ⟨by intro v hv; contradiction,
           shrink (fun e m => sy e m.1 m.2) wy,
           shrink (fun e m => sn e m.1 (fun s => m.2 ⟨m.1,s⟩)) wn⟩

theorem split (x z b h : Nat) (left : Sol x b h) (right : Sol z (b+x) h) :
    Sol (x+z) b (h+1) := by
  intro l
  apply join (fun i => l+z ≤ i) (left (l+z)) (right l)
  all_goals intro e he hm; simp only [inside,R] at he hm ⊢; omega

def Rectangles := ∀ l a y q h, a*q ≤ 2^h → feasible none h (Rect l a y q)
def Cliques := ∀ a h, 2*tri a ≤ 2^h → Sol a 0 h

theorem shave (rect : Rectangles) (a y q h : Nat) (left : Sol a y h)
    (cap : a*q ≤ 2^h) : Sol a (y+q) (h+1) := by
  intro l
  apply join (fun i => i < l+a+y) (left l) (rect l a y q h cap)
  all_goals intro e he hm; simp only [inside,R,Rect] at he hm ⊢; omega

theorem one (a b h : Nat) (hm : mass a b ≤ 1) : Sol a b h := by
  intro l
  refine ⟨.leaf, Nat.zero_le _, ?_⟩
  rw [works]
  intro e f he hf
  unfold R at he hf
  unfold mass at hm
  have ht := twice a
  have ha : a ≤ 1 := by
    by_cases small : a ≤ 1
    · exact small
    have big := Nat.mul_le_mul (show 2 ≤ a by omega) (show 3 ≤ a+1 by omega)
    omega
  have eq : a = 1 := by omega
  subst a
  simp only [Nat.one_mul,tri] at hm
  apply Prod.ext <;> omega

theorem concrete (cl : Cliques) (rect : Rectangles) (a b h : Nat)
    (budget : mass a b + 3*a*h ≤ 2^h) : Sol a b h :=
  growing ⟨one,cl,shave rect,split⟩ a b h budget

#print axioms concrete
end QuantAge.Residual
