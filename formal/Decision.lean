import Std
namespace QuantAge.Decision

-- Four hypothesis masses. All grouped rows except ZXZ use denominator 4 before rescaling.
structure Mass where
  p : Nat
  l : Nat
  c : Nat
  d : Nat

def prior : Mass := ⟨1,1,1,1⟩
def update (x y : Mass) : Mass := ⟨x.p*y.p,x.l*y.l,x.c*y.c,x.d*y.d⟩
def risk (x : Mass) : Nat := x.p+x.l+x.c+x.d - max (max x.p x.l) (max x.c x.d)

-- Wire order 0,1,representative spectator. XXZ and XZX coincide.
def xxx : List Mass := [⟨2,1,2,1⟩,⟨2,1,0,1⟩,⟨0,1,0,1⟩,⟨0,1,2,1⟩]
def xxz : List Mass := [⟨4,2,1,1⟩,⟨0,2,1,1⟩,⟨0,0,2,2⟩]
def xzz : List Mass := [⟨4,2,1,1⟩,⟨0,2,0,0⟩,⟨0,0,3,3⟩]
def zxx : List Mass := [⟨2,4,2,2⟩,⟨2,0,2,2⟩]
def zxz : List Mass := [⟨2,4,2,2⟩,⟨2,0,2,2⟩,⟨2,0,0,0⟩,⟨2,4,0,0⟩,⟨0,0,4,4⟩]
def zzx : List Mass := [⟨2,1,2,2⟩,⟨0,1,0,0⟩,⟨2,1,0,0⟩,⟨0,1,2,2⟩]
def zzz : List Mass := [⟨0,2,0,0⟩,⟨2,1,2,2⟩,⟨2,1,0,0⟩,⟨0,0,2,2⟩]

-- Keep all actions in the same denominator 8, including the finer ZXZ rows.
def twice (x : Mass) : Mass := update x ⟨2,2,2,2⟩
def menu := zxz :: [xxx,xxz,xzz,zxx,zzx,zzz].map (List.map twice)

def future (x : Mass) (next : Mass → Nat) (a : List Mass) : Nat :=
  (a.map fun y => next (update x y)).sum

def best (choices : List Nat) : Nat := (choices.min?).getD 0

def adaptive : Nat → Mass → Nat
  | 0, x => risk x
  | n+1, x => best (menu.map (future x (adaptive n)))

def fixed : List (List Mass) → Mass → Nat
  | [], x => risk x
  | a :: rest, x => future x (fixed rest) a

def schedules : Nat → List (List (List Mass))
  | 0 => [[]]
  | n+1 => menu.flatMap fun a => (schedules n).map (List.cons a)

-- Both errors have denominator 4 * 8^4. Computation trusts Lean's compiler.
theorem fourAdaptive : adaptive 4 prior = 1008 := by native_decide
theorem fourFixed : best ((schedules 4).map fun s => fixed s prior) = 1728 := by native_decide

#print axioms fourAdaptive
#print axioms fourFixed
end QuantAge.Decision
