import Std
namespace QuantAge.Six

variable {α β : Type}

abbrev Edge (A : Type) := A × A
def hit (q : α → Bool) (x : Edge α) := q x.1 && q x.2

inductive Tree (A : Type) where
  | leaf (label : Edge A)
  | ask (q : A → Bool) (yes no : Tree A)

def read : Tree α → Edge α → Edge α
  | .leaf p, _ => p
  | .ask q y n, p => bif hit q p then read y p else read n p

def height : Tree α → Nat
  | .leaf _ => 0
  | .ask _ y n => max (height y) (height n) + 1

-- The policy can be heuristic or supplied by a compressed solver.
-- Successful generation needs no assumption on that policy.
abbrev Policy (A : Type) := List (Edge A) → A → Bool

def grow (f : Policy α) : Nat → List (Edge α) → Option (Tree α)
  | 0, [a] => some (.leaf a)
  | 0, _ => none
  | d+1, xs =>
    let q := f xs
    match grow f d (xs.filter (hit q)), grow f d (xs.filter (fun p => !(hit q p))) with
    | some y, some n => some (.ask q y n)
    | some y, none => if xs.all (hit q) then some y else none
    | none, some n => if xs.all (fun p => !(hit q p)) then some n else none
    | none, none => none

theorem generated (f : Policy α) (d : Nat) (xs : List (Edge α)) (t : Tree α)
    (ok : grow f d xs = some t) : height t ≤ d ∧ ∀ p ∈ xs, read t p = p := by
  induction d generalizing xs t with
  | zero =>
    cases xs with
    | nil => simp [grow] at ok
    | cons a xs =>
      cases xs with
      | nil =>
        simp [grow] at ok
        subst t
        simp [height, read]
      | cons => simp [grow] at ok
  | succ d ih =>
    rw [grow] at ok
    cases hy : grow f d (xs.filter (hit (f xs))) <;>
      cases hn : grow f d (xs.filter (fun p => !(hit (f xs) p))) <;>
      simp only [hy, hn] at ok
    · contradiction
    · split at ok
      next h =>
        cases ok
        obtain ⟨le,sol⟩ := ih _ _ hn
        exact ⟨Nat.le.step le, fun p m => sol p (List.mem_filter.mpr
          ⟨m,List.all_eq_true.mp h p m⟩)⟩
      next => contradiction
    · split at ok
      next h =>
        cases ok
        obtain ⟨le,sol⟩ := ih _ _ hy
        exact ⟨Nat.le.step le, fun p m => sol p (List.mem_filter.mpr
          ⟨m,List.all_eq_true.mp h p m⟩)⟩
      next => contradiction
    · cases ok
      obtain ⟨ly,sy⟩ := ih _ _ hy
      obtain ⟨ln,sn⟩ := ih _ _ hn
      refine ⟨Nat.succ_le_succ (max_le ly ln), ?_⟩
      intro p m
      rw [read]
      cases he : hit (f xs) p with
      | true => exact sy p (List.mem_filter.mpr ⟨m,he⟩)
      | false => exact sn p (List.mem_filter.mpr ⟨m,by simp [he]⟩)

-- A quotient stores one adjacency bit per pair of classes, including loops.
abbrev Graph (A : Type) := A → A → Bool
def models (g : Graph α) (c : α → β) (r : Graph β) :=
  ∀ i j, g i j = r (c i) (c j)

def branch (g : Graph α) (q : α → Bool) (b : Bool) : Graph α :=
  fun i j => g i j && ((q i && q j) == b)

def split (r : Graph β) (b : Bool) : Graph (β × Bool) :=
  fun i j => r i.1 j.1 && ((i.2 && j.2) == b)

theorem split_exact (g : Graph α) (c : α → β) (r : Graph β)
    (h : models g c r) (q : α → Bool) (b : Bool) :
    models (branch g q b) (fun i => (c i,q i)) (split r b) := by
  intro i j
  simp only [branch, split, h i j]

-- Merge by a representative map preserving rows on occupied classes.
theorem merge_exact (g : Graph α) (c : α → β) (r : Graph β)
    (h : models g c r) (sym : ∀ i j, r i j = r j i) (rep : β → β)
    (twins : ∀ i j, r (rep (c i)) j = r (c i) j) :
    models g (fun i => rep (c i)) r := by
  intro i j
  rw [h i j]
  have aux : ∀ a b, r a (rep (c b)) = r a (c b) := by
    intro a b
    rw [sym a, sym a (c b)]
    exact twins b a
  rw [aux, twins]

-- Resolve the two local bits after the occupied blocks have been decoded.
def refineLeaf [DecidableEq α] (a b : α) : Tree (α × Bool) :=
  if a = b then
    .ask (fun i => i.2) (.leaf ((a,true),(a,true)))
      (.ask (fun i => !i.2) (.leaf ((a,false),(a,false))) (.leaf ((a,false),(a,true))))
  else
    let finish (x : Bool) : Tree (α × Bool) :=
      .ask (fun i => decide (i.1 ≠ b) || i.2)
        (.leaf ((a,x),(b,true))) (.leaf ((a,x),(b,false)))
    .ask (fun i => decide (i.1 ≠ a) || i.2) (finish true) (finish false)

def lift [DecidableEq α] : Tree α → Tree (α × Bool)
  | .leaf p => refineLeaf p.1 p.2
  | .ask q y n => .ask (fun i => q i.1) (lift y) (lift n)

def same (x y : Edge α) := x = y ∨ x = y.swap

theorem refine_correct [DecidableEq α] (a b : α) (x y : Bool) :
    same (read (refineLeaf a b) ((a,x),(b,y))) ((a,x),(b,y)) := by
  by_cases e : a = b
  · subst b
    cases x <;> cases y <;> simp [same, refineLeaf, read, hit, Prod.swap]
  · cases x <;> cases y <;> simp [same, refineLeaf, read, hit, e, Ne.symm e]

theorem symmetric (t : Tree α) (u v : α) : read t (u,v) = read t (v,u) := by
  induction t with
  | leaf => rfl
  | ask q y n ih jh => simp only [read, hit, ih, jh, Bool.and_comm (q u) (q v)]

theorem lift_correct [DecidableEq α] (t : Tree α) (a b : α) (x y : Bool)
    (h : same (read t (a,b)) (a,b)) :
    same (read (lift t) ((a,x),(b,y))) ((a,x),(b,y)) := by
  induction t with
  | leaf p =>
    change p = (a,b) ∨ p = (b,a) at h
    rcases h with e|e <;> subst p
    · exact refine_correct a b x y
    · rw [symmetric]
      exact Or.symm (refine_correct b a y x)
  | ask q l r il ir =>
    simp only [read, hit, lift] at h ⊢
    cases e : q a && q b <;> rw [e] at h
    · exact ir h
    · exact il h

theorem lift_height [DecidableEq α] (t : Tree α) : height (lift t) = height t + 2 := by
  induction t with
  | leaf p =>
    rw [lift, refineLeaf]
    split <;> rfl
  | ask q l r il ir =>
    simp only [height, lift, il, ir]
    omega

-- A residual with five universal looped sites and 24r independent sites.
-- At budget h=4(k+2), there is no split into two halves of size at most 2^(h-1).
theorem powers (k : Nat) : ∃ r : Nat, 1 ≤ r ∧ 2^(4*(k+2)) = 120*r+16 := by
  induction k with
  | zero => exact ⟨2,by decide,rfl⟩
  | succ k ih =>
    obtain ⟨r, hr, h⟩ := ih
    refine ⟨16*r+2,by omega,?_⟩
    rw [show 4*(k+1+2) = 4*(k+2)+4 by omega, Nat.pow_add, h]
    omega

theorem noSplit (k : Nat) :
    ∃ b : Nat, 15+5*b+1 = 2^(4*(k+2)) ∧
      ∀ x y : Nat, x ≤ 5 → y ≤ b →
        ¬(2^(4*(k+2)) ≤ x*(x+1+2*y)+2 ∧ x*(x+1+2*y) ≤ 2^(4*(k+2))) := by
  obtain ⟨r,hr,h⟩ := powers k
  refine ⟨24*r,by omega,?_⟩
  intro x y hx hy
  have casesX : x=0 ∨ x=1 ∨ x=2 ∨ x=3 ∨ x=4 ∨ x=5 := by omega
  rcases casesX with a|a|a|a|a|a <;> subst x <;> omega

end QuantAge.Six
#print axioms QuantAge.Six.noSplit
#print axioms QuantAge.Six.generated
#print axioms QuantAge.Six.split_exact
#print axioms QuantAge.Six.merge_exact
#print axioms QuantAge.Six.lift_correct
#print axioms QuantAge.Six.lift_height
