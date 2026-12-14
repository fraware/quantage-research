import HistogramRepresentation

namespace QuantAge.MeasurementDecoder

open QuantAge.RegisterPermutation

universe u

/-- The supported input alphabet is precisely the ASCII characters 0 and 1. -/
def parseBit (c : Char) : Option Bool :=
  if c = '0' then some false else if c = '1' then some true else none

def encodeBit (b : Bool) : Char := if b then '1' else '0'

theorem parse_encode_bit (b : Bool) : parseBit (encodeBit b) = some b := by
  cases b <;> rfl

theorem encode_parse_bit (c : Char) (b : Bool) (h : parseBit c = some b) :
    encodeBit b = c := by
  by_cases h0 : c = '0'
  · rw [parseBit, if_pos h0] at h
    cases h
    exact h0.symm
  · by_cases h1 : c = '1'
    · rw [parseBit, if_neg h0, if_pos h1] at h
      cases h
      exact h1.symm
    · rw [parseBit, if_neg h0, if_neg h1] at h
      cases h

/-- Decode a character sequence in declared register order. Reject extra or
missing characters and any nonbinary character. Site validity is separate:
this function does not certify that identifiers are unique or hardware order
is correct. -/
def decode {Site : Type u} : List Site → List Char → Option (Outcome Site)
  | [], [] => some []
  | site :: rest, c :: cs =>
    match parseBit c, decode rest cs with
    | some b, some tail => some ((site, b) :: tail)
    | _, _ => none
  | _, _ => none

def encodeBits {Site : Type u} (rows : Outcome Site) : List Char :=
  rows.map (fun row => encodeBit row.2)

/-- A successful decoding preserves the declared ordered site identifiers
and reconstructs every input character exactly. -/
theorem decode_sound {Site : Type u} (sites : List Site) (chars : List Char)
    (rows : Outcome Site) (h : decode sites chars = some rows) :
    rows.map Prod.fst = sites ∧ encodeBits rows = chars := by
  induction sites generalizing chars rows with
  | nil =>
    cases chars with
    | nil =>
      change some [] = some rows at h
      cases h
      exact ⟨rfl, rfl⟩
    | cons c cs =>
      change none = some rows at h
      cases h
  | cons site rest ih =>
    cases chars with
    | nil =>
      change none = some rows at h
      cases h
    | cons c cs =>
      change (match parseBit c, decode rest cs with
        | some b, some tail => some ((site, b) :: tail)
        | _, _ => none) = some rows at h
      cases hp : parseBit c with
      | none =>
        rw [hp] at h
        cases h
      | some b =>
        cases hd : decode rest cs with
        | none =>
          rw [hp, hd] at h
          cases h
        | some tail =>
          rw [hp, hd] at h
          cases h
          have sound := ih cs tail hd
          constructor
          · exact congrArg (List.cons site) sound.1
          · change encodeBit b :: encodeBits tail = c :: cs
            rw [encode_parse_bit c b hp, sound.2]

/-- Every named-bit outcome round-trips through its ordered site identities
and canonical character encoding. -/
theorem decode_complete {Site : Type u} (rows : Outcome Site) :
    decode (rows.map Prod.fst) (encodeBits rows) = some rows := by
  induction rows with
  | nil => rfl
  | cons row rest ih =>
    change (match parseBit (encodeBit row.2),
      decode (rest.map Prod.fst) (encodeBits rest) with
      | some b, some tail => some ((row.1, b) :: tail)
      | _, _ => none) = some (row :: rest)
    rw [parse_encode_bit, ih]
    cases row
    rfl

/-- Exact graph characterization: success iff both ordered identities and
canonical binary characters agree. No parser, SDK or hardware assumption
is hidden in this theorem. -/
theorem decode_iff {Site : Type u} (sites : List Site) (chars : List Char)
    (rows : Outcome Site) : decode sites chars = some rows ↔
      rows.map Prod.fst = sites ∧ encodeBits rows = chars := by
  constructor
  · exact decode_sound sites chars rows
  · intro h
    rw [← h.1, ← h.2]
    exact decode_complete rows

end QuantAge.MeasurementDecoder

#print axioms QuantAge.MeasurementDecoder.parse_encode_bit
#print axioms QuantAge.MeasurementDecoder.encode_parse_bit
#print axioms QuantAge.MeasurementDecoder.decode_sound
#print axioms QuantAge.MeasurementDecoder.decode_complete
#print axioms QuantAge.MeasurementDecoder.decode_iff
