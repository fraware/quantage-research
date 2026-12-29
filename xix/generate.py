"""Generate linear Lean obligations from the exact per-outcome certificate."""
import json
from pathlib import Path
from core.decision import TABLE
from core.horizons import ANCHORS

cert = json.loads(Path('core/horizons.json').read_text())['certificate']
fields='plcd'
print("""import Std
namespace QuantAge.AllCopies
set_option maxHeartbeats 4000000
structure E where
  p : Nat
  l : Nat
  c : Nat
  d : Nat
inductive Setting where""")
for s in TABLE:
    print('  | '+s)
print('def mix : Setting → (Fin 8 → E) → E')
for s,rows in TABLE.items():
    comp=[' + '.join(f'{r[j]} * (f {i}).{v}' for i,r in enumerate(rows) if r[j])
          for j,v in enumerate(fields)]
    print(f'  | .{s}, f => ⟨'+', '.join(comp)+'⟩')
print("""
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

structure Bounds (x y : Nat) (e : E) : Prop where""")
for name,(p,a,b) in ANCHORS.items():
    rhs=' + '.join(f'{c} * e.{v}' for c,v in zip(p,fields) if c)
    print(f'  b{name} : {a} * x + {max(b,0)} * y ≤ {rhs} + {max(-b,0)} * y')
for s in TABLE:
    print(f"""
theorem step{s} (x y : Nat) (hy : y ≤ x) (f : Fin 8 → E)
    (ih : ∀ i, Bounds x y (f i)) : Bounds (x*4) (y*2) (mix .{s} f) := by
  constructor""")
    for name in ANCHORS:
        terms=[f'((ih {i}).b{key})' for i,w in enumerate(cert[name][s]) for key in w]
        while len(terms)>1:
            terms=[f'(Nat.add_le_add {l} {r})' for l,r in zip(terms[::2],terms[1::2])] + (terms[-1:] if len(terms)%2 else [])
        print(f'  · have combined := {terms[0]}\n    simp only [mix]\n    omega')
print("""
theorem lower {h : Nat} (p : Policy h) : Bounds (4^h) (2^h) (err p) := by
  induction p with
  | P | L | C | D => constructor <;> decide
  | @ask h s f ih =>
    rw [Nat.pow_succ, Nat.pow_succ, err]
    have hy : 2^h ≤ 4^h := Nat.pow_le_pow_left (by decide) h
    cases s with""")
for s in TABLE:
    print(f'    | {s} => exact step{s} _ _ hy _ ih')
print("""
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
end QuantAge.AllCopies""")
