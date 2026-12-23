import Clique
import Rows
set_option maxHeartbeats 4000000
namespace QuantAge.Rectangle
open QuantAge.Protected QuantAge.Residual QuantAge.Rows QuantAge.Growing

def Dy (d : Nat) := ∃ k : Nat, d = 2^k

theorem pos {d} (p : Dy d) : 0 < d := by
  obtain ⟨k,rfl⟩ := p
  exact Nat.pow_pos (by decide)

theorem multiple {d D} (hd : Dy d) (hD : Dy D) (le : d ≤ D) : d ∣ D := by
  obtain ⟨k,rfl⟩ := hd
  obtain ⟨j,rfl⟩ := hD
  have kj : k≤j := by
    by_cases h : k≤j
    · exact h
    have hh : (2:Nat)^j < 2^k := Nat.pow_lt_pow_right (by decide) (by omega)
    omega
  refine ⟨2^(j-k),?_⟩
  rw [← Nat.pow_add, Nat.add_sub_of_le kj]

theorem gap {d b x : Nat} (db : d ∣ b) (dx : d ∣ x) (lt : x < b) : x+d ≤ b := by
  obtain ⟨i,rfl⟩ := db
  obtain ⟨j,rfl⟩ := dx
  have ji : j+1 ≤ i := by
    by_cases h : i ≤ j
    · have := Nat.mul_le_mul_left d h
      omega
    omega
  simpa only [Nat.mul_succ] using Nat.mul_le_mul_left d ji

structure Encoding (F : Family Nat) (L : Nat) (r c : Nat → Nat) : Prop where
  sep : ∀ e, F e → e.1 < L ∧ L ≤ e.2
  inj : ∀ e f, F e → F f → r e.1 = r f.1 → c e.2 = c f.2 → e=f

theorem mono {F G : Family Nat} {L r c} (enc : Encoding F L r c)
    (sub : ∀ e, G e → F e) : Encoding G L r c :=
  ⟨fun e h => enc.sep e (sub e h), fun e f h g => enc.inj e f (sub e h) (sub f g)⟩

theorem byColumn {F : Family Nat} {L r c} (enc : Encoding F L r c) (h : Nat)
    (same : ∀ e f, F e → F f → r e.1 = r f.1)
    (sz : ∀ e, F e → c e.2 < 2^h) : feasible none h F := by
  refine locate F (fun e => c e.2) (fun e f a b => enc.inj e f a b (same e f a b))
    ?_ h 0 F (fun _ m => m) ?_
  · intro k _
    refine ⟨fun i => i < L ∨ c i < k, ?_⟩
    intro e he
    have := enc.sep e he
    unfold inside
    omega
  · intro e he
    exact ⟨Nat.zero_le _,by simpa using sz e he⟩

theorem code (h : Nat) (F : Family Nat) (L : Nat) (r c a w : Nat → Nat)
    (enc : Encoding F L r c)
    (valid : ∀ e, F e → Dy (w (r e.1)) ∧ w (r e.1) ∣ a (r e.1) ∧ c e.2 < w (r e.1))
    (ord : ∀ i j, i<j → a i + w i ≤ a j)
    (b : Nat) (bd : 2^h ∣ b)
    (fit : ∀ e, F e → b ≤ a (r e.1) ∧ a (r e.1) + w (r e.1) ≤ b+2^h) :
    feasible none h F := by
  induction h using Nat.strongRecOn generalizing F b with
  | ind h ih =>
    by_cases full : ∃ e, F e ∧ w (r e.1) = 2^h
    · obtain ⟨e,he,eq⟩ := full
      have same (f : Nat × Nat) (hf : F f) : r f.1 = r e.1 := by
        have := fit e he
        have := fit f hf
        have := pos (valid f hf).1
        rcases Nat.lt_trichotomy (r f.1) (r e.1) with lt|s|gt
        · have := ord _ _ lt; omega
        · exact s
        · have := ord _ _ gt; omega
      apply byColumn enc h (fun u v hu hv => (same u hu).trans (same v hv).symm)
      intro f hf
      have t := (valid f hf).2.2
      rw [same f hf, eq] at t
      exact t
    cases h with
    | zero =>
      apply byColumn enc 0
      all_goals
        first | intro e f he hf | intro e he
        have := fit e he
        have := pos (valid e he).1
        have out : w (r e.1) ≠ 2^0 := fun p => full ⟨e,he,p⟩
        omega
    | succ h ih =>
      let B := (2:Nat)^h
      have pw : 2^(h+1) = B+B := by unfold B; rw [Nat.pow_succ]; omega
      have db : B ∣ b := dvd_trans (multiple ⟨h,rfl⟩ ⟨h+1,rfl⟩ (by rw [pw]; omega)) bd
      have dm : B ∣ b+B := Nat.dvd_add db (Nat.dvd_refl _)
      let Q : Mask Nat := fun i => L ≤ i ∨ a (r i) < b+B
      have cover (e) (he : F e) : a (r e.1) < b+B → a (r e.1)+w (r e.1) ≤ b+B := by
        have bound := fit e he
        rw [pw] at bound
        have ne : w (r e.1) ≠ 2^(h+1) := fun p => full ⟨e,he,p⟩
        rw [pw] at ne
        have dy := (valid e he).1
        have small : w (r e.1) ≤ B := by
          by_cases le : w (r e.1) ≤ B
          · exact le
          have := gap (multiple ⟨h,rfl⟩ dy (by omega)) (Nat.dvd_refl B) (by omega)
          omega
        exact gap (dvd_trans (multiple dy ⟨h,rfl⟩ small) dm) (valid e he).2.1
      have y : feasible none h (cut F Q) := by
        refine ih h (by omega) _ (mono enc (fun e he => he.1)) (fun e he => valid e he.1) b db ?_
        intro e he
        have s := enc.sep e he.1
        have q := he.2
        unfold inside Q at q
        exact ⟨(fit e he.1).1,cover e he.1 (by omega)⟩
      have n : feasible none h (rest F (cut F Q)) := by
        refine ih h (by omega) _ (mono enc (fun e he => he.1)) (fun e he => valid e he.1) (b+B) dm ?_
        intro e he
        have q : ¬ inside Q e := fun v => he.2 ⟨he.1,v⟩
        have s := enc.sep e he.1
        have bound := fit e he.1
        rw [pw] at bound
        unfold inside Q at q
        change b+B ≤ _ ∧ _ ≤ b+B+B
        omega
      exact join Q y n (fun _ x z => ⟨x,z⟩) (fun _ x z => ⟨x, fun p => z p.2⟩)
  
theorem pack {F : Family Nat} {L r c} (enc : Encoding F L r c)
    (q d k D h : Nat) (hd : Dy d) (hD : Dy D) (le : D ≤ d)
    (mass : q*d+k*D ≤ 2^h)
    (ok : ∀ e, F e → (r e.1 < q ∧ c e.2 < d) ∨ (r e.1 < q+k ∧ c e.2 < D)) :
    feasible none h F := by
  let a := fun i : Nat => if i<q then i*d else q*d+(i-q)*D
  let w := fun i : Nat => if i<q then d else D
  refine code h F L r c a w enc ?_ ?_ 0 (Nat.dvd_zero _) ?_
  · intro e he
    have hp := ok e he
    unfold a w
    split
    · exact ⟨hd,Nat.dvd_mul_left _ _,by omega⟩
    · exact ⟨hD,Nat.dvd_add (dvd_trans (multiple hD hd le) (Nat.dvd_mul_left _ _))
        (Nat.dvd_mul_left _ _),by omega⟩
  · intro i j ij
    have f (i j k : Nat) (lt : i<j) : i*k+k ≤ j*k := by
      simpa only [Nat.succ_mul] using Nat.mul_le_mul_right k (show i+1≤j from lt)
    unfold a w
    by_cases h : i<q
    · by_cases s : j<q
      · simp only [h,s,if_true]; exact f i j d ij
      · simp only [h,s,if_true,if_false]
        have := f i q d h
        omega
    · have s : ¬j<q := by omega
      simp only [h,s,if_false]
      have := f (i-q) (j-q) D (by omega)
      omega
  · intro e he
    have hp := ok e he
    unfold a w
    split
    · next hz =>
      have t := Nat.mul_le_mul_right d (show r e.1+1 ≤ q from hz)
      rw [Nat.succ_mul] at t
      omega
    · have t := Nat.mul_le_mul_right D (show r e.1-q+1≤k by omega)
      rw [Nat.succ_mul] at t
      omega

#print axioms pack
end QuantAge.Rectangle
