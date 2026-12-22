import CheckedMeasurement

open QuantAge.CheckedMeasurement QuantAge.RegisterPermutation

-- Test transport only. Fields use whitespace, commas and colons as separators.
def parseRow (s : String) : Option (List Char × Nat) := do
  let [bits, n] := s.splitOn ":" | none
  return (bits.toList, ← n.toNat?)

def evaluateLine (s : String) : Option (Nat × Nat) := do
  let sites :: kind :: data := s.splitOn " " | none
  let obs : Observable String ← match kind.splitOn "," with
    | ["d"] => some .density
    | ["s", a] => some (.population a)
    | ["p", a, b] => some (.coexcitation a b)
    | _ => none
  estimate (if sites == "-" then [] else sites.splitOn ",") obs (← data.mapM parseRow)

def main : IO Unit := do
  let input ← IO.getStdin
  repeat
    let line ← input.getLine
    if line.isEmpty then break
    match evaluateLine line.trimAscii.toString with
    | none => IO.println "reject"
    | some (n, d) => IO.println s!"{n}/{d}"
