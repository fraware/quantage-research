import Std
namespace QuantAge.AllCopies
set_option maxHeartbeats 4000000
structure E where
  p : Nat
  l : Nat
  c : Nat
  d : Nat
inductive Setting where
  | XXX
  | XXZ
  | XZX
  | XZZ
  | ZXX
  | ZXZ
  | ZZX
  | ZZZ
def mix : Setting → (Fin 8 → E) → E
  | .XXX, f => ⟨2 * (f 0).p + 2 * (f 1).p + 2 * (f 2).p + 2 * (f 3).p, 1 * (f 0).l + 1 * (f 1).l + 1 * (f 2).l + 1 * (f 3).l + 1 * (f 4).l + 1 * (f 5).l + 1 * (f 6).l + 1 * (f 7).l, 2 * (f 0).c + 2 * (f 3).c + 2 * (f 5).c + 2 * (f 6).c, 1 * (f 0).d + 1 * (f 1).d + 1 * (f 2).d + 1 * (f 3).d + 1 * (f 4).d + 1 * (f 5).d + 1 * (f 6).d + 1 * (f 7).d⟩
  | .XXZ, f => ⟨4 * (f 0).p + 4 * (f 2).p, 2 * (f 0).l + 2 * (f 2).l + 2 * (f 4).l + 2 * (f 6).l, 1 * (f 0).c + 1 * (f 1).c + 1 * (f 2).c + 1 * (f 3).c + 1 * (f 4).c + 1 * (f 5).c + 1 * (f 6).c + 1 * (f 7).c, 1 * (f 0).d + 1 * (f 1).d + 1 * (f 2).d + 1 * (f 3).d + 1 * (f 4).d + 1 * (f 5).d + 1 * (f 6).d + 1 * (f 7).d⟩
  | .XZX, f => ⟨4 * (f 0).p + 4 * (f 1).p, 2 * (f 0).l + 2 * (f 1).l + 2 * (f 6).l + 2 * (f 7).l, 1 * (f 0).c + 1 * (f 1).c + 1 * (f 2).c + 1 * (f 3).c + 1 * (f 4).c + 1 * (f 5).c + 1 * (f 6).c + 1 * (f 7).c, 1 * (f 0).d + 1 * (f 1).d + 1 * (f 2).d + 1 * (f 3).d + 1 * (f 4).d + 1 * (f 5).d + 1 * (f 6).d + 1 * (f 7).d⟩
  | .XZZ, f => ⟨8 * (f 0).p, 4 * (f 0).l + 4 * (f 6).l, 2 * (f 0).c + 2 * (f 3).c + 2 * (f 4).c + 2 * (f 7).c, 2 * (f 0).d + 2 * (f 3).d + 2 * (f 4).d + 2 * (f 7).d⟩
  | .ZXX, f => ⟨1 * (f 0).p + 1 * (f 1).p + 1 * (f 2).p + 1 * (f 3).p + 1 * (f 4).p + 1 * (f 5).p + 1 * (f 6).p + 1 * (f 7).p, 2 * (f 0).l + 2 * (f 1).l + 2 * (f 6).l + 2 * (f 7).l, 1 * (f 0).c + 1 * (f 1).c + 1 * (f 2).c + 1 * (f 3).c + 1 * (f 4).c + 1 * (f 5).c + 1 * (f 6).c + 1 * (f 7).c, 1 * (f 0).d + 1 * (f 1).d + 1 * (f 2).d + 1 * (f 3).d + 1 * (f 4).d + 1 * (f 5).d + 1 * (f 6).d + 1 * (f 7).d⟩
  | .ZXZ, f => ⟨2 * (f 0).p + 2 * (f 2).p + 2 * (f 4).p + 2 * (f 6).p, 4 * (f 0).l + 4 * (f 6).l, 2 * (f 0).c + 2 * (f 2).c + 2 * (f 5).c + 2 * (f 7).c, 2 * (f 0).d + 2 * (f 2).d + 2 * (f 5).d + 2 * (f 7).d⟩
  | .ZZX, f => ⟨2 * (f 0).p + 2 * (f 1).p + 2 * (f 4).p + 2 * (f 5).p, 1 * (f 0).l + 1 * (f 1).l + 1 * (f 2).l + 1 * (f 3).l + 1 * (f 4).l + 1 * (f 5).l + 1 * (f 6).l + 1 * (f 7).l, 2 * (f 0).c + 2 * (f 1).c + 2 * (f 6).c + 2 * (f 7).c, 2 * (f 0).d + 2 * (f 1).d + 2 * (f 6).d + 2 * (f 7).d⟩
  | .ZZZ, f => ⟨4 * (f 0).p + 4 * (f 4).p, 2 * (f 0).l + 2 * (f 2).l + 2 * (f 4).l + 2 * (f 6).l, 4 * (f 0).c + 4 * (f 7).c, 4 * (f 0).d + 4 * (f 7).d⟩

-- Conditional error numerators in units of 8^(-h).
inductive Policy : Nat → Type where
  | P : Policy 0
  | L : Policy 0
  | C : Policy 0
  | D : Policy 0
  | ask {h : Nat} (s : Setting) (f : Fin 8 → Policy h) : Policy (h+1)

def err : {h : Nat} → Policy h → E
  | _, .P => ⟨0,1,1,1⟩
  | _, .L => ⟨1,0,1,1⟩
  | _, .C => ⟨1,1,0,1⟩
  | _, .D => ⟨1,1,1,0⟩
  | _, .ask s f => mix s (fun i => err (f i))

structure Bounds (x y : Nat) (e : E) : Prop where
  bO : 4 * x + 0 * y ≤ 1 * e.p + 1 * e.l + 1 * e.c + 1 * e.d + 1 * y
  bK : 3 * x + 0 * y ≤ 1 * e.l + 2 * e.c + 1 * e.d + 1 * y
  bB : 4 * x + 0 * y ≤ 2 * e.p + 1 * e.l + 2 * e.c + 1 * e.d + 0 * y
  bT : 5 * x + 0 * y ≤ 2 * e.p + 1 * e.l + 2 * e.c + 2 * e.d + 0 * y
  bR : 1 * x + 0 * y ≤ 1 * e.p + 1 * e.l + 0 * y
  bS : 1 * x + 0 * y ≤ 1 * e.c + 1 * e.d + 0 * y
  bD : 0 * x + 1 * y ≤ 1 * e.l + 1 * e.d + 0 * y

theorem stepXXX (x y : Nat) (hy : y ≤ x) (f : Fin 8 → E)
    (ih : ∀ i, Bounds x y (f i)) : Bounds (x*4) (y*2) (mix .XXX f) := by
  constructor
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bB) ((ih 1).bR)) (Nat.add_le_add ((ih 2).bR) ((ih 3).bB))) (Nat.add_le_add (Nat.add_le_add ((ih 4).bD) ((ih 5).bK)) (Nat.add_le_add ((ih 6).bK) ((ih 7).bD))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bK) ((ih 1).bD)) (Nat.add_le_add ((ih 2).bD) ((ih 3).bK))) (Nat.add_le_add (Nat.add_le_add ((ih 4).bD) ((ih 5).bK)) (Nat.add_le_add ((ih 6).bK) ((ih 7).bD))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bB) ((ih 1).bR)) (Nat.add_le_add ((ih 2).bR) ((ih 3).bB))) (Nat.add_le_add (Nat.add_le_add ((ih 4).bD) ((ih 5).bK)) (Nat.add_le_add ((ih 6).bK) ((ih 7).bD))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bT) ((ih 1).bR)) (Nat.add_le_add ((ih 2).bR) ((ih 3).bT))) (Nat.add_le_add (Nat.add_le_add ((ih 4).bD) ((ih 5).bS)) (Nat.add_le_add ((ih 5).bK) ((ih 6).bS)))) (Nat.add_le_add ((ih 6).bK) ((ih 7).bD)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 1).bR)) (Nat.add_le_add ((ih 2).bR) ((ih 3).bR)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add ((ih 0).bS) ((ih 3).bS)) (Nat.add_le_add ((ih 5).bS) ((ih 6).bS)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bD) ((ih 1).bD)) (Nat.add_le_add ((ih 2).bD) ((ih 3).bD))) (Nat.add_le_add (Nat.add_le_add ((ih 4).bD) ((ih 5).bD)) (Nat.add_le_add ((ih 6).bD) ((ih 7).bD))))
    simp only [mix]
    omega

theorem stepXXZ (x y : Nat) (hy : y ≤ x) (f : Fin 8 → E)
    (ih : ∀ i, Bounds x y (f i)) : Bounds (x*4) (y*2) (mix .XXZ f) := by
  constructor
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 0).bO)) (Nat.add_le_add ((ih 1).bS) ((ih 2).bR))) (Nat.add_le_add (Nat.add_le_add ((ih 2).bO) ((ih 3).bS)) (Nat.add_le_add ((ih 4).bS) ((ih 5).bS)))) (Nat.add_le_add ((ih 6).bS) ((ih 7).bS)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bK) ((ih 1).bS)) (Nat.add_le_add ((ih 2).bK) ((ih 3).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 4).bK) ((ih 5).bS)) (Nat.add_le_add ((ih 6).bK) ((ih 7).bS))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 0).bB)) (Nat.add_le_add ((ih 1).bS) ((ih 2).bR))) (Nat.add_le_add (Nat.add_le_add ((ih 2).bB) ((ih 3).bS)) (Nat.add_le_add ((ih 4).bK) ((ih 5).bS)))) (Nat.add_le_add ((ih 6).bK) ((ih 7).bS)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bO) ((ih 0).bO)) (Nat.add_le_add ((ih 1).bS) ((ih 1).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 2).bO) ((ih 2).bO)) (Nat.add_le_add ((ih 3).bS) ((ih 3).bS)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 4).bK) ((ih 4).bD)) (Nat.add_le_add ((ih 5).bS) ((ih 5).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 6).bK) ((ih 6).bD)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS)))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 0).bR)) (Nat.add_le_add ((ih 2).bR) ((ih 2).bR)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bS) ((ih 1).bS)) (Nat.add_le_add ((ih 2).bS) ((ih 3).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 4).bS) ((ih 5).bS)) (Nat.add_le_add ((ih 6).bS) ((ih 7).bS))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add ((ih 0).bD) ((ih 2).bD)) (Nat.add_le_add ((ih 4).bD) ((ih 6).bD)))
    simp only [mix]
    omega

theorem stepXZX (x y : Nat) (hy : y ≤ x) (f : Fin 8 → E)
    (ih : ∀ i, Bounds x y (f i)) : Bounds (x*4) (y*2) (mix .XZX f) := by
  constructor
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 0).bO)) (Nat.add_le_add ((ih 1).bR) ((ih 1).bO))) (Nat.add_le_add (Nat.add_le_add ((ih 2).bS) ((ih 3).bS)) (Nat.add_le_add ((ih 4).bS) ((ih 5).bS)))) (Nat.add_le_add ((ih 6).bS) ((ih 7).bS)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bK) ((ih 1).bK)) (Nat.add_le_add ((ih 2).bS) ((ih 3).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 4).bS) ((ih 5).bS)) (Nat.add_le_add ((ih 6).bK) ((ih 7).bK))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 0).bB)) (Nat.add_le_add ((ih 1).bR) ((ih 1).bB))) (Nat.add_le_add (Nat.add_le_add ((ih 2).bS) ((ih 3).bS)) (Nat.add_le_add ((ih 4).bS) ((ih 5).bS)))) (Nat.add_le_add ((ih 6).bK) ((ih 7).bK)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bO) ((ih 0).bO)) (Nat.add_le_add ((ih 1).bO) ((ih 1).bO))) (Nat.add_le_add (Nat.add_le_add ((ih 2).bS) ((ih 2).bS)) (Nat.add_le_add ((ih 3).bS) ((ih 3).bS)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 4).bS) ((ih 4).bS)) (Nat.add_le_add ((ih 5).bS) ((ih 5).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 6).bK) ((ih 6).bD)) (Nat.add_le_add ((ih 7).bK) ((ih 7).bD)))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 0).bR)) (Nat.add_le_add ((ih 1).bR) ((ih 1).bR)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bS) ((ih 1).bS)) (Nat.add_le_add ((ih 2).bS) ((ih 3).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 4).bS) ((ih 5).bS)) (Nat.add_le_add ((ih 6).bS) ((ih 7).bS))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add ((ih 0).bD) ((ih 1).bD)) (Nat.add_le_add ((ih 6).bD) ((ih 7).bD)))
    simp only [mix]
    omega

theorem stepXZZ (x y : Nat) (hy : y ≤ x) (f : Fin 8 → E)
    (ih : ∀ i, Bounds x y (f i)) : Bounds (x*4) (y*2) (mix .XZZ f) := by
  constructor
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 0).bR)) (Nat.add_le_add ((ih 0).bO) ((ih 0).bO))) (Nat.add_le_add (Nat.add_le_add ((ih 3).bS) ((ih 3).bS)) (Nat.add_le_add ((ih 4).bS) ((ih 4).bS)))) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bK) ((ih 0).bK)) (Nat.add_le_add ((ih 3).bS) ((ih 3).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 4).bS) ((ih 4).bS)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 0).bR)) (Nat.add_le_add ((ih 0).bB) ((ih 0).bB))) (Nat.add_le_add (Nat.add_le_add ((ih 3).bS) ((ih 3).bS)) (Nat.add_le_add ((ih 4).bS) ((ih 4).bS)))) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bO) ((ih 0).bO)) (Nat.add_le_add ((ih 0).bO) ((ih 0).bO))) (Nat.add_le_add (Nat.add_le_add ((ih 3).bS) ((ih 3).bS)) (Nat.add_le_add ((ih 3).bS) ((ih 3).bS)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 4).bS) ((ih 4).bS)) (Nat.add_le_add ((ih 4).bS) ((ih 4).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 7).bS) ((ih 7).bS)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS)))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 0).bR)) (Nat.add_le_add ((ih 0).bR) ((ih 0).bR)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bS) ((ih 0).bS)) (Nat.add_le_add ((ih 3).bS) ((ih 3).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 4).bS) ((ih 4).bS)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add ((ih 0).bD) ((ih 0).bD))
    simp only [mix]
    omega

theorem stepZXX (x y : Nat) (hy : y ≤ x) (f : Fin 8 → E)
    (ih : ∀ i, Bounds x y (f i)) : Bounds (x*4) (y*2) (mix .ZXX f) := by
  constructor
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bO) ((ih 1).bO)) (Nat.add_le_add ((ih 2).bS) ((ih 3).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 4).bS) ((ih 5).bS)) (Nat.add_le_add ((ih 6).bO) ((ih 7).bO))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bK) ((ih 1).bK)) (Nat.add_le_add ((ih 2).bS) ((ih 3).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 4).bS) ((ih 5).bS)) (Nat.add_le_add ((ih 6).bK) ((ih 7).bK))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 0).bO)) (Nat.add_le_add ((ih 1).bR) ((ih 1).bO))) (Nat.add_le_add (Nat.add_le_add ((ih 2).bS) ((ih 3).bS)) (Nat.add_le_add ((ih 4).bS) ((ih 5).bS)))) (Nat.add_le_add (Nat.add_le_add ((ih 6).bR) ((ih 6).bO)) (Nat.add_le_add ((ih 7).bR) ((ih 7).bO))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bO) ((ih 0).bO)) (Nat.add_le_add ((ih 1).bO) ((ih 1).bO))) (Nat.add_le_add (Nat.add_le_add ((ih 2).bS) ((ih 2).bS)) (Nat.add_le_add ((ih 3).bS) ((ih 3).bS)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 4).bS) ((ih 4).bS)) (Nat.add_le_add ((ih 5).bS) ((ih 5).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 6).bO) ((ih 6).bO)) (Nat.add_le_add ((ih 7).bO) ((ih 7).bO)))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 1).bR)) (Nat.add_le_add ((ih 6).bR) ((ih 7).bR)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bS) ((ih 1).bS)) (Nat.add_le_add ((ih 2).bS) ((ih 3).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 4).bS) ((ih 5).bS)) (Nat.add_le_add ((ih 6).bS) ((ih 7).bS))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add ((ih 0).bD) ((ih 1).bD)) (Nat.add_le_add ((ih 6).bD) ((ih 7).bD)))
    simp only [mix]
    omega

theorem stepZXZ (x y : Nat) (hy : y ≤ x) (f : Fin 8 → E)
    (ih : ∀ i, Bounds x y (f i)) : Bounds (x*4) (y*2) (mix .ZXZ f) := by
  constructor
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bO) ((ih 0).bO)) (Nat.add_le_add ((ih 2).bS) ((ih 2).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 5).bS) ((ih 5).bS)) (Nat.add_le_add ((ih 6).bR) ((ih 6).bR)))) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bK) ((ih 0).bK)) (Nat.add_le_add ((ih 2).bS) ((ih 2).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 5).bS) ((ih 5).bS)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 0).bR)) (Nat.add_le_add ((ih 0).bO) ((ih 0).bO))) (Nat.add_le_add (Nat.add_le_add ((ih 2).bS) ((ih 2).bS)) (Nat.add_le_add ((ih 5).bS) ((ih 5).bS)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 6).bR) ((ih 6).bR)) (Nat.add_le_add ((ih 6).bR) ((ih 6).bR))) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bO) ((ih 0).bO)) (Nat.add_le_add ((ih 0).bO) ((ih 0).bO))) (Nat.add_le_add (Nat.add_le_add ((ih 2).bS) ((ih 2).bS)) (Nat.add_le_add ((ih 2).bS) ((ih 2).bS)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 5).bS) ((ih 5).bS)) (Nat.add_le_add ((ih 5).bS) ((ih 5).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 6).bR) ((ih 6).bR)) (Nat.add_le_add ((ih 6).bR) ((ih 6).bR))))) (Nat.add_le_add (Nat.add_le_add ((ih 7).bS) ((ih 7).bS)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 0).bR)) (Nat.add_le_add ((ih 6).bR) ((ih 6).bR)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bS) ((ih 0).bS)) (Nat.add_le_add ((ih 2).bS) ((ih 2).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 5).bS) ((ih 5).bS)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add ((ih 0).bD) ((ih 0).bD))
    simp only [mix]
    omega

theorem stepZZX (x y : Nat) (hy : y ≤ x) (f : Fin 8 → E)
    (ih : ∀ i, Bounds x y (f i)) : Bounds (x*4) (y*2) (mix .ZZX f) := by
  constructor
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bT) ((ih 1).bT)) (Nat.add_le_add ((ih 4).bR) ((ih 5).bR))) (Nat.add_le_add ((ih 6).bK) ((ih 7).bK)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bS) ((ih 0).bK)) (Nat.add_le_add ((ih 1).bS) ((ih 1).bK))) (Nat.add_le_add (Nat.add_le_add ((ih 6).bS) ((ih 6).bK)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bK))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bT) ((ih 1).bT)) (Nat.add_le_add ((ih 4).bR) ((ih 5).bR))) (Nat.add_le_add (Nat.add_le_add ((ih 6).bS) ((ih 6).bK)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bK))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bT) ((ih 0).bS)) (Nat.add_le_add ((ih 0).bS) ((ih 1).bT))) (Nat.add_le_add (Nat.add_le_add ((ih 1).bS) ((ih 1).bS)) (Nat.add_le_add ((ih 4).bR) ((ih 5).bR)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 6).bS) ((ih 6).bS)) (Nat.add_le_add ((ih 6).bK) ((ih 7).bS))) (Nat.add_le_add ((ih 7).bS) ((ih 7).bK))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 1).bR)) (Nat.add_le_add ((ih 4).bR) ((ih 5).bR)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bS) ((ih 0).bS)) (Nat.add_le_add ((ih 1).bS) ((ih 1).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 6).bS) ((ih 6).bS)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add ((ih 0).bD) ((ih 1).bD)) (Nat.add_le_add ((ih 6).bD) ((ih 7).bD)))
    simp only [mix]
    omega

theorem stepZZZ (x y : Nat) (hy : y ≤ x) (f : Fin 8 → E)
    (ih : ∀ i, Bounds x y (f i)) : Bounds (x*4) (y*2) (mix .ZZZ f) := by
  constructor
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bT) ((ih 0).bT)) (Nat.add_le_add ((ih 4).bR) ((ih 4).bR))) (Nat.add_le_add (Nat.add_le_add ((ih 7).bS) ((ih 7).bS)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bS) ((ih 0).bS)) (Nat.add_le_add ((ih 0).bK) ((ih 0).bK))) (Nat.add_le_add (Nat.add_le_add ((ih 7).bS) ((ih 7).bS)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bT) ((ih 0).bT)) (Nat.add_le_add ((ih 4).bR) ((ih 4).bR))) (Nat.add_le_add (Nat.add_le_add ((ih 7).bS) ((ih 7).bS)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bT) ((ih 0).bT)) (Nat.add_le_add ((ih 0).bS) ((ih 0).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 0).bS) ((ih 0).bS)) (Nat.add_le_add ((ih 4).bR) ((ih 4).bR)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 7).bS) ((ih 7).bS)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 7).bS) ((ih 7).bS)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS)))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add ((ih 0).bR) ((ih 0).bR)) (Nat.add_le_add ((ih 4).bR) ((ih 4).bR)))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add ((ih 0).bS) ((ih 0).bS)) (Nat.add_le_add ((ih 0).bS) ((ih 0).bS))) (Nat.add_le_add (Nat.add_le_add ((ih 7).bS) ((ih 7).bS)) (Nat.add_le_add ((ih 7).bS) ((ih 7).bS))))
    simp only [mix]
    omega
  · have combined := (Nat.add_le_add ((ih 0).bD) ((ih 0).bD))
    simp only [mix]
    omega

theorem lower {h : Nat} (p : Policy h) : Bounds (4^h) (2^h) (err p) := by
  induction p with
  | P | L | C | D => constructor <;> decide
  | @ask h s f ih =>
    rw [Nat.pow_succ, Nat.pow_succ, err]
    have hy : 2^h ≤ 4^h := Nat.pow_le_pow_left (by decide) h
    cases s with
    | XXX => exact stepXXX _ _ hy _ ih
    | XXZ => exact stepXXZ _ _ hy _ ih
    | XZX => exact stepXZX _ _ hy _ ih
    | XZZ => exact stepXZZ _ _ hy _ ih
    | ZXX => exact stepZXX _ _ hy _ ih
    | ZXZ => exact stepZXZ _ _ hy _ ih
    | ZZX => exact stepZZX _ _ hy _ ih
    | ZZZ => exact stepZZZ _ _ hy _ ih

def chooseL : (h : Nat) → Policy h
  | 0 => .L
  | h+1 => .ask .XXX (fun _ => chooseL h)
def chooseD : (h : Nat) → Policy h
  | 0 => .D
  | h+1 => .ask .XXX (fun _ => chooseD h)
def parity : (h : Nat) → Policy h
  | 0 => .C
  | h+1 => .ask .XXX (fun i =>
    if i = 0 ∨ i = 3 ∨ i = 5 ∨ i = 6 then parity h else chooseD h)
def optimal : (h : Nat) → Policy h
  | 0 => .P
  | h+1 => .ask .XZZ (fun i =>
    if i = 0 then optimal h else if i = 6 then chooseL h else parity h)

theorem constOk (h : Nat) : (err (chooseL h)).l = 0 ∧ (err (chooseD h)).d = 0 := by
  induction h with
  | zero => decide
  | succ h ih => simp [chooseL, chooseD, err, mix, ih.1, ih.2]

theorem parityOk (h : Nat) : (err (parity h)).c = 0 ∧ (err (parity h)).d = 4^h := by
  induction h with
  | zero => decide
  | succ h ih =>
    simp [parity, err, mix, (constOk h).2, ih.1, ih.2, Nat.pow_succ] <;> omega

theorem attained (h : Nat) :
    (err (optimal h)).p = 0 ∧ (err (optimal h)).l = 4^h ∧
    (err (optimal h)).c = 2^h ∧ (err (optimal h)).d + 2 * 2^h = 3 * 4^h := by
  induction h with
  | zero => decide
  | succ h ih =>
    simp [optimal, err, mix, (constOk h).1, (parityOk h).1, (parityOk h).2,
          ih.1, ih.2.1, ih.2.2.1, Nat.pow_succ] <;> omega

def total (e : E) := e.p + e.l + e.c + e.d

theorem exactCausal (h : Nat) (p : Policy h) :
    total (err (optimal h)) + 2^h = 4 * 4^h ∧
    total (err (optimal h)) ≤ total (err p) := by
  have ha := attained h
  have hb := (lower p).bO
  unfold total
  omega
#print axioms exactCausal
end QuantAge.AllCopies
