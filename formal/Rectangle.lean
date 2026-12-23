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
    simp only [inside]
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
    | succ h =>
      let B := (2:Nat)^h
      have pw : 2^(h+1) = B+B := by unfold B; rw [Nat.pow_succ]; omega
      have db : B ∣ b := Nat.dvd_trans (multiple ⟨h,rfl⟩ ⟨h+1,rfl⟩ (by rw [pw]; omega)) bd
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
        exact gap (Nat.dvd_trans (multiple dy ⟨h,rfl⟩ small) dm) (valid e he).2.1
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
    · exact ⟨hD,Nat.dvd_add (Nat.dvd_trans (multiple hD hd le) (Nat.dvd_mul_left _ _))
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

theorem unitBound {a b : Nat} (ha : 0 < a) : b ≤ a*b := by
  simpa using Nat.mul_le_mul_right b (show 1≤a from ha)

theorem halfBound {x h : Nat} (dy : Dy x) (lt : x < 2^(h+1)) : x ≤ 2^h := by
  obtain ⟨k,rfl⟩ := dy
  have le : k≤h := by
    by_cases v : h+1≤k
    · have a : (2:Nat)^(h+1) ≤ 2^k := Nat.pow_le_pow_right (by decide) v
      omega
    omega
  exact Nat.pow_le_pow_right (by decide) le

theorem block (n h : Nat) (hn : 0<n) (le : n < 2^(h+1)) :
    ∃ D, Dy D ∧ D ≤ n ∧ n < D+D ∧ D ≤ 2^h := by
  induction h with
  | zero => exact ⟨1,⟨0,rfl⟩,hn,by omega,by decide⟩
  | succ h ih =>
    by_cases f : 2^(h+1) ≤ n
    · exact ⟨2^(h+1),⟨h+1,rfl⟩,f,by rw [Nat.pow_succ _ (h+1)] at le; omega,Nat.le_refl _⟩
    obtain ⟨D,a,b,c,d⟩ := ih (by omega)
    exact ⟨D,a,b,c,by rw [Nat.pow_succ]; omega⟩

theorem allocation (q d m n B D : Nat) (qd : q*d ≤ B) (qm : q≤m)
    (divB : D ∣ B) (divd : D ∣ d) (le : D+D≤d) (lo : D≤n) (hi : n≤D+D)
    (budget : q*d+m*n ≤ B+B) :
    ∃ k, q+k≤m ∧ q*d+k*D ≤ B ∧ (m-k)*D+m*(n-D) ≤ B := by
  have dv : D ∣ B-q*d := Nat.dvd_sub divB (Nat.dvd_trans divd (Nat.dvd_mul_left _ _))
  obtain ⟨i,hi'⟩ := dv
  rw [Nat.mul_comm D i] at hi'
  let k := min i (m-q)
  have km : q+k≤m := by unfold k; omega
  have mul := Nat.mul_le_mul_right D (show k≤i by unfold k; omega)
  refine ⟨k,km,by omega,?_⟩
  have eq1 : (m-k)*D + k*D = m*D := by
    rw [← Nat.add_mul,Nat.sub_add_cancel (by omega)]
  have eq2 : m*(n-D)+m*D = m*n := by
    rw [← Nat.mul_add,Nat.sub_add_cancel lo]
  by_cases a : k=i
  · rw [← a] at hi'; omega
  · have eq3 : q*D+k*D=m*D := by
      rw [← Nat.add_mul,show q+k=m by unfold k at *; omega]
    have h1 := Nat.mul_le_mul_left q le
    have h2 := Nat.mul_le_mul_left m hi
    rw [Nat.mul_add] at h1 h2
    omega

def Frame (F : Family Nat) (r c : Nat → Nat) (q d m n : Nat) :=
  ∀ e, F e → r e.1 < m ∧ c e.2 < d+n ∧ (c e.2 < d → r e.1 < q)

theorem frame (h m L : Nat) (hm : 0<m) (F : Family Nat) (r c : Nat → Nat)
    (q d n : Nat) (enc : Encoding F L r c) (ok : Frame F r c q d m n)
    (qm : q≤m) (dy : Dy d) (nd : n<d) (budget : q*d+m*n≤2^h) :
    feasible none h F := by
  induction h using Nat.strongRecOn generalizing F r c q d n with
  | ind h ih =>
    by_cases zero : n=0
    · subst n
      apply pack enc q d 0 d h dy dy (Nat.le_refl _) (by simp at budget ⊢; exact budget)
      intro e he
      have := ok e he
      omega
    have mn := unitBound (b:=n) hm
    cases h with
    | zero =>
      rw [Nat.pow_zero] at budget
      have hm1 : m≤1 := by
        have hp := Nat.mul_le_mul_left m (show 1≤n by omega)
        rw [Nat.mul_one] at hp
        omega
      have q0 : q=0 := by
        by_cases f : 0<q
        · have := unitBound (b:=d) f; omega
        omega
      refine ⟨.leaf,Nat.le_refl _,?_⟩
      rw [works]
      intro e f he hf
      have := ok e he
      have := ok f hf
      apply enc.inj e f he hf <;> omega
    | succ h =>
      let B := (2:Nat)^h
      have bdy : Dy B := ⟨h,rfl⟩
      have eq : 2^(h+1)=B+B := by unfold B; rw [Nat.pow_succ]; omega
      rw [eq] at budget
      by_cases heavy : B < q*d
      · have qp : 0<q := by
          by_cases v : q=0
          · rw [v,Nat.zero_mul] at heavy; omega
          omega
        have db : d≤B := by
          have := unitBound (b:=d) qp
          exact halfBound dy (by rw [eq]; omega)
        obtain ⟨x,hx⟩ := multiple dy bdy db
        rw [Nat.mul_comm d x] at hx
        have xq : x≤q := by
          by_cases v : q≤x
          · have := Nat.mul_le_mul_right d v; omega
          omega
        let Q : Mask Nat := fun i => (i<L ∧ q-x≤r i) ∨ (L≤i ∧ c i<d)
        let r' := fun i => r i-(q-x)
        have hi (e) (he : cut F Q e) : q-x≤r e.1 ∧ r e.1<q ∧ c e.2<d := by
          have := enc.sep e he.1
          have := ok e he.1
          have s := he.2
          unfold inside Q at s
          omega
        have ey : Encoding (cut F Q) L r' c := by
          refine ⟨fun e he => enc.sep e he.1,?_⟩
          intro e f he hf eqr eqc
          have := hi e he
          have := hi f hf
          unfold r' at eqr
          exact enc.inj e f he.1 hf.1 (by omega) eqc
        have y : feasible none h (cut F Q) := by
          apply pack ey x d 0 d h dy dy (Nat.le_refl _) (by change _ ≤ B; simp [hx])
          intro e he
          have := hi e he
          unfold r'
          omega
        have out : feasible none h (rest F (cut F Q)) := by
          refine ih h (by omega) _ r c (q-x) d n (mono enc (fun e he => he.1)) ?_
              (by omega) dy nd ?_
          · intro e he
            have := enc.sep e he.1
            have := ok e he.1
            have v : ¬ inside Q e := fun g => he.2 ⟨he.1,g⟩
            unfold inside Q at v
            omega
          · have sub : (q-x)*d + x*d = q*d := by rw [← Nat.add_mul,Nat.sub_add_cancel xq]
            change _ ≤ B
            omega
        exact join Q y out (fun _ x z => ⟨x,z⟩) (fun _ x z => ⟨x, fun p => z p.2⟩)
      · by_cases allCols : n=B+B
        · have q0 : q=0 := by
            by_cases v : 0<q
            · have := unitBound (b:=d) v; omega
            omega
          have m1 : m≤1 := by
            by_cases v : 2≤m
            · have := Nat.mul_le_mul_right n v; omega
            omega
          have e0 : Encoding F L r (fun i => c i-d) := by
            refine ⟨enc.sep,?_⟩
            intro e f he hf hr hc
            have := ok e he
            have := ok f hf
            change c e.2-d = c f.2-d at hc
            exact enc.inj e f he hf hr (by omega)
          apply byColumn e0
          · intro e f he hf
            have := ok e he
            have := ok f hf
            omega
          · intro e he
            change c e.2-d < 2^(h+1)
            have := ok e he
            omega
        obtain ⟨D,hD,lo,hi,db⟩ := block n h (by omega) (by rw [eq]; omega)
        have le : D≤d := by omega
        have dd := multiple hD dy le
        have twiceD := gap dd (Nat.dvd_refl D) (by omega)
        obtain ⟨k,km,fit,restFit⟩ :=
          allocation q d m n B D (by omega) qm (multiple hD bdy db) dd twiceD lo (by omega) budget
        let Q : Mask Nat := fun i =>
          (i<L ∧ (r i<q ∨ m-k≤r i)) ∨ (L≤i ∧ D≤c i ∧ c i<d+D)
        let r' := fun i => if r i<q then r i else q+(r i-(m-k))
        let c' := fun i => if c i<d then c i else c i-d
        have hy (e) (he : cut F Q e) :
            (r e.1 < q ∨ m-k ≤ r e.1) ∧ r e.1<m ∧ D≤c e.2 ∧ c e.2<d+D ∧
            (c e.2<d → r e.1<q) := by
          have := enc.sep e he.1
          have := ok e he.1
          have hq := he.2
          unfold inside Q at hq
          omega
        have ey : Encoding (cut F Q) L r' c' := by
          refine ⟨fun e he => enc.sep e he.1,?_⟩
          intro e f he hf eqr eqc
          have := hy e he
          have := hy f hf
          apply enc.inj e f he.1 hf.1
          · unfold r' at eqr
            split at eqr <;> (try split at eqr) <;> omega
          · unfold c' at eqc
            split at eqc <;> (try split at eqc) <;> omega
        have y : feasible none h (cut F Q) := by
          apply pack ey q d k D h dy hD le fit
          intro e he
          have := hy e he
          unfold r' c'
          split <;> (try split) <;> omega
        have hn (e) (he : rest F (cut F Q) e) :
            r e.1<m ∧ c e.2<d+n ∧
            (c e.2<d → r e.1<q ∧ c e.2<D) ∧
            (d≤c e.2 → c e.2<d+D → q ≤ r e.1 ∧ r e.1<m-k) := by
          have := enc.sep e he.1
          have := ok e he.1
          have v : ¬ inside Q e := fun g => he.2 ⟨he.1,g⟩
          unfold inside Q at v
          omega
        have en : Encoding (rest F (cut F Q)) L r c' := by
          refine ⟨fun e he => enc.sep e he.1,?_⟩
          intro e f he hf eqr eqc
          have := hn e he
          have := hn f hf
          apply enc.inj e f he.1 hf.1 eqr
          unfold c' at eqc
          split at eqc <;> (try split at eqc) <;> omega
        have out : feasible none h (rest F (cut F Q)) := by
          refine ih h (by omega) _ r c' (m-k) D (n-D) en ?_ (by omega) hD (by omega) restFit
          intro e he
          have := hn e he
          unfold c'
          split <;> omega
        exact join Q y out (fun _ x z => ⟨x,z⟩) (fun _ x z => ⟨x, fun p => z p.2⟩)

theorem rectangles : Rectangles := by
  intro l a y q h cap
  by_cases zero : a=0
  · refine ⟨.leaf,Nat.zero_le _,?_⟩
    rw [works]
    intro e f he _
    unfold Rect at he
    omega
  let d := (2:Nat)^(h+1)
  have dn : q < d := by
    have := unitBound (a:=a) (b:=q) (by omega)
    have hp : 0<(2:Nat)^h := Nat.pow_pos (by decide)
    unfold d
    rw [Nat.pow_succ]
    omega
  apply frame h a (l+a) (by omega) _ (fun i => i-l) (fun i => i-(l+a+y)+d)
    0 d q _ _ (Nat.zero_le _) ⟨h+1,rfl⟩ dn (by simpa using cap)
  · constructor
    · intro e he
      unfold Rect at he
      omega
    · intro e f he hf eqr eqc
      unfold Rect at he hf
      change e.1-l = f.1-l at eqr
      change e.2-(l+a+y)+d = f.2-(l+a+y)+d at eqc
      apply Prod.ext <;> omega
  · intro e he
    unfold Rect at he
    change e.1-l < a ∧ e.2-(l+a+y)+d < d+q ∧ (e.2-(l+a+y)+d<d → e.1-l<0)
    omega

theorem completion (a b h : Nat) (budget : mass a b + 3*a*h ≤ 2^h) :
    Sol a b h := QuantAge.Clique.completion rectangles a b h budget

#print axioms rectangles
#print axioms completion
end QuantAge.Rectangle
