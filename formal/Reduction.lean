import AllCopies
namespace QuantAge.AllCopies

-- A true basis bit denotes Z, false denotes X. Numerators are in eighths.
def zfactor (z bit : Bool) : Nat := if z then (if bit then 0 else 2) else 1
def compatibleBit (z bit latent : Bool) : Nat :=
  if z then (if bit == latent then 2 else 0) else 1

def law (a b z i j k : Bool) : E :=
  let p := (if a then 1 else if i then 0 else 2) * zfactor b j * zfactor z k
  let l := (if a == b then 1 else if i == j then 2 else 0) * zfactor z k
  let branch := fun t => compatibleBit a i t * compatibleBit b j t * compatibleBit z k t
  let d := (branch false + branch true) / 2
  let c := if a || b || z then d else if (i ^^ j ^^ k) then 0 else 2
  ⟨p,l,c,d⟩

def menu : Bool → Bool → Bool → Setting
  | false,false,false => .XXX
  | false,false,true => .XXZ
  | false,true,false => .XZX
  | false,true,true => .XZZ
  | true,false,false => .ZXX
  | true,false,true => .ZXZ
  | true,true,false => .ZZX
  | true,true,true => .ZZZ

def row (a b z : Bool) (n : Nat) :=
  law a b z (decide (n ≥ 4)) (decide (n % 4 ≥ 2)) (decide (n % 2 = 1))

def eval8 (a b z : Bool) (f : Fin 8 → E) : E :=
  ⟨(row a b z 0).p * (f 0).p + (row a b z 1).p * (f 1).p + (row a b z 2).p * (f 2).p + (row a b z 3).p * (f 3).p + (row a b z 4).p * (f 4).p + (row a b z 5).p * (f 5).p + (row a b z 6).p * (f 6).p + (row a b z 7).p * (f 7).p,
   (row a b z 0).l * (f 0).l + (row a b z 1).l * (f 1).l + (row a b z 2).l * (f 2).l + (row a b z 3).l * (f 3).l + (row a b z 4).l * (f 4).l + (row a b z 5).l * (f 5).l + (row a b z 6).l * (f 6).l + (row a b z 7).l * (f 7).l,
   (row a b z 0).c * (f 0).c + (row a b z 1).c * (f 1).c + (row a b z 2).c * (f 2).c + (row a b z 3).c * (f 3).c + (row a b z 4).c * (f 4).c + (row a b z 5).c * (f 5).c + (row a b z 6).c * (f 6).c + (row a b z 7).c * (f 7).c,
   (row a b z 0).d * (f 0).d + (row a b z 1).d * (f 1).d + (row a b z 2).d * (f 2).d + (row a b z 3).d * (f 3).d + (row a b z 4).d * (f 4).d + (row a b z 5).d * (f 5).d + (row a b z 6).d * (f 6).d + (row a b z 7).d * (f 7).d⟩

set_option maxHeartbeats 2000000
theorem tableCorrect (a b z : Bool) (f : Fin 8 → E) :
    eval8 a b z f = mix (menu a b z) f := by
  cases a <;> cases b <;> cases z <;>
    simp +decide [eval8,row,law,zfactor,compatibleBit,menu,mix]

def parityBits : List Bool → Bool
  | [] => false
  | b::bs => b ^^ parityBits bs

-- Among spectator sites retain a Z bit if present, else total X parity.
-- xs lists extra X outcomes. In the Z case ds lists extra Z outcomes.
def compress (z k : Bool) (xs : List Bool) := if z then k else k ^^ parityBits xs

theorem inverse (z k : Bool) (xs : List Bool) :
    compress z (compress z k xs) xs = k := by
  unfold compress
  cases z <;> cases k <;> cases parityBits xs <;> decide

-- Each full word uses denominator 8 * 2^xs.length. With no Z spectator ds is empty.
def wide (a b z i j k : Bool) (xs ds : List Bool) : E :=
  if ds.all (fun t => t == k) then
    let r := law a b z i j k
    let c := if a || b || z then r.d else
      if (i ^^ j ^^ k ^^ parityBits xs) then 0 else 2
    ⟨r.p,r.l,c,r.d⟩
  else ⟨0,0,0,0⟩

theorem fibers (a b z i j k : Bool) (xs ds : List Bool)
    (ok : ds.all (fun t => t == k) = true) :
    wide a b z i j (compress z k xs) xs (if z then ds else []) = law a b z i j k := by
  cases z
  · simp [wide,compress,law,zfactor,compatibleBit]
    cases a <;> cases b <;> cases i <;> cases j <;> cases k <;> cases parityBits xs <;> rfl
  · simp [wide,compress,ok,law]

theorem impossible (a b i j k : Bool) (xs ds : List Bool)
    (bad : ds.all (fun t => t == k) = false) :
    wide a b true i j k xs ds = ⟨0,0,0,0⟩ := by simp [wide,bad]

-- Pre-sampling independent discarded bits yields a finite mixture of reduced trees.
theorem mixture (h : Nat) (ps : List (Policy h)) :
    ps.length * total (err (optimal h)) ≤ (ps.map (fun p => total (err p))).sum := by
  induction ps with
  | nil => simp
  | cons p ps ih =>
    have := (exactCausal h p).2
    simp only [List.length_cons,List.map_cons,List.sum_cons,Nat.add_mul,Nat.one_mul]
    omega

#print axioms tableCorrect
#print axioms fibers
#print axioms mixture
end QuantAge.AllCopies
