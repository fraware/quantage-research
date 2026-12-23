import Std
namespace QuantAge.Columns

-- A column is a bitset of preparation indices at which its site is zero.
-- Signatures appear in order of column insertion. Include the empty union.
def fresh (x : Nat) (cols : List Nat) : List Nat :=
  x :: cols.map (fun y => x ||| y)

def distinct : List Nat → Bool
  | [] => true
  | x :: xs => !(xs.contains x) && distinct xs

def signatures : List Nat → List Nat
  | [] => [0]
  | x :: xs => fresh x xs ++ signatures xs

-- A successful search chooses k additional columns in increasing order.
def possible : List Nat → List Nat → Nat → Bool
  | _, _, 0 => true
  | [], _, _+1 => false
  | x :: rest, cols, k+1 =>
      (distinct (signatures (x::cols)) && possible rest (x::cols) k) ||
        possible rest cols (k+1)

theorem tailDistinct (a b : List Nat) (h : distinct (a ++ b) = true) :
    distinct b = true := by
  induction a with
  | nil => exact h
  | cons x xs ih =>
    rw [List.cons_append, distinct, Bool.and_eq_true] at h
    exact ih h.2

theorem suffix (a b : List Nat) (h : distinct (signatures (a ++ b)) = true) :
    distinct (signatures b) = true := by
  induction a with
  | nil => exact h
  | cons x xs ih =>
    rw [List.cons_append, signatures] at h
    exact ih (tailDistinct _ _ h)

theorem complete {chosen domain : List Nat} (sub : chosen.Sublist domain)
    (cols : List Nat) (ok : distinct (signatures (chosen.reverse ++ cols)) = true) :
    possible domain cols chosen.length = true := by
  induction sub generalizing cols with
  | slnil => rfl
  | @cons l r a _ ih =>
    have good := ih cols ok
    cases l with
    | nil => rfl
    | cons x xs =>
      rw [List.length_cons, possible, Bool.or_eq_true]
      exact Or.inr good
  | @cons_cons l r a _ ih =>
    rw [List.reverse_cons, List.append_assoc, List.singleton_append] at ok
    rw [List.length_cons, possible, Bool.or_eq_true]
    exact Or.inl (Bool.and_eq_true.mpr ⟨suffix _ _ ok, ih (a::cols) ok⟩)

set_option maxHeartbeats 8000000
set_option maxRecDepth 8192
-- Canonical order quotients out site permutations.
theorem impossible {m n : Nat} (checked : possible (List.range (2^m)) [] n = false)
    (xs : List Nat) (sub : xs.Sublist (List.range (2^m))) (len : xs.length = n) :
    distinct (signatures xs.reverse) = false := by
  cases h : distinct (signatures xs.reverse) with
  | false => rfl
  | true =>
    have e := complete sub [] (by rw [List.append_nil]; exact h)
    rw [len, checked] at e
    contradiction

theorem fourRows : possible (List.range 16) [] 5 = false := by decide +kernel
theorem fiveRows : possible (List.range 32) [] 6 = false := by decide +kernel

-- After a permutation the two lightest columns have this canonical form.
def domain_six_220 := [5, 6, 9, 10, 17, 18, 20, 21, 22, 24, 25, 26, 33, 34, 36, 37, 38, 40, 41, 42, 48, 49, 50, 52, 56]
theorem six_220 : possible domain_six_220 [12,3] 6 = false := by decide +kernel
#print axioms six_220
def domain_six_221 := [9, 10, 12, 17, 18, 20, 24, 25, 26, 28, 33, 34, 36, 40, 41, 42, 44, 48, 49, 50, 52, 56]
theorem six_221 : possible domain_six_221 [5,3] 6 = false := by decide +kernel
#print axioms six_221
def domain_six_230 := [13, 14, 21, 22, 25, 26, 37, 38, 41, 42, 44, 49, 50, 52, 56]
theorem six_230 : possible domain_six_230 [28,3] 6 = false := by decide +kernel
#print axioms six_230
def domain_six_231 := [21, 22, 25, 26, 28, 37, 38, 41, 42, 44, 49, 50, 52, 56]
theorem six_231 : possible domain_six_231 [13,3] 6 = false := by decide +kernel
#print axioms six_231
def domain_six_330 := [11, 13, 14, 19, 21, 22, 25, 26, 28, 35, 37, 38, 41, 42, 44, 49, 50, 52]
theorem six_330 : possible domain_six_330 [56,7] 6 = false := by decide +kernel
#print axioms six_330
def domain_six_331 := [11, 13, 19, 21, 35, 37, 38, 41, 42, 44, 49, 50, 52, 56]
theorem six_331 : possible domain_six_331 [25,7] 6 = false := by decide +kernel
#print axioms six_331
def domain_six_332 := [19, 21, 22, 25, 26, 35, 37, 38, 41, 42, 49, 50, 52, 56]
theorem six_332 : possible domain_six_332 [11,7] 6 = false := by decide +kernel
#print axioms six_332

end QuantAge.Columns
#print axioms QuantAge.Columns.impossible
#print axioms QuantAge.Columns.fiveRows
