import Hook
set_option maxHeartbeats 3000000
namespace QuantAge.SixSite
open QuantAge.Protected QuantAge.Residual QuantAge.Growing QuantAge.Counting
open QuantAge.Geometry QuantAge.HookProof
open Classical

/- Generalize the labelled count to every number of looped sites.
   Only nontrivial inputs are required to ask a first question. -/
section Count


noncomputable def cardA (a : Nat) (F : Family Nat) (b : Nat) :=
  total (fun j => total (fun i => val F i j) (min a (j+1))) (a+b)

theorem boundSingleA (a : Nat) (F : Family Nat) (b : Nat) (hs : Single F) : cardA a F b ≤ 1 := by
  obtain ⟨p,hp⟩ : ∃ p : Nat × Nat, ∀ e, F e → e=p := by
    by_cases someE : ∃ e, F e
    · obtain ⟨p,h⟩ := someE
      exact ⟨p,fun e m => hs e p m h⟩
    · exact ⟨(0,0), fun e m => False.elim (someE ⟨e,m⟩)⟩
  unfold cardA
  apply Nat.le_trans (mono _ (fun j => if j=p.2 then 1 else 0) _ ?_) ?_
  · intro j _
    apply Nat.le_trans (mono _ (fun i => if i=p.1 then (if j=p.2 then 1 else 0) else 0) _ ?_) ?_
    · intro i _
      unfold val
      split
      · next h => have e := hp (i,j) h; subst p; simp
      · exact Nat.zero_le _
    · rw [point]; split <;> simp
  · rw [point]; split <;> omega

theorem partitionA (a : Nat) (F : Family Nat) (Q : Mask Nat) (b : Nat) :
    cardA a F b = cardA a (cut F Q) b + cardA a (rest F (cut F Q)) b := by
  unfold cardA
  apply add
  intro j _
  apply add
  intro i _
  by_cases memF : F (i,j) <;> by_cases q : inside Q (i,j) <;>
    simp [val,cut,rest,memF,q]

theorem boundA (a : Nat) (t : Tree Nat) (F : Family Nat) (b : Nat) (ok : works none t F) :
    cardA a F b ≤ 2^height t := by
  induction t generalizing F with
  | leaf => exact boundSingleA a F b ok
  | ask Q y n iy inn =>
    rw [works] at ok
    rw [partitionA a F Q, height, Nat.pow_succ]
    have up (u v : Nat) (hle : u ≤ v) : (2:Nat)^u ≤ 2^v :=
      Nat.pow_le_pow_right (by decide) hle
    have yl := Nat.le_trans (iy _ ok.2.1) (up _ _ (Nat.le_max_left (height y) (height n)))
    have nl := Nat.le_trans (inn _ ok.2.2) (up _ _ (Nat.le_max_right (height y) (height n)))
    omega

theorem inducedA (a : Nat) (Q : Mask Nat) (b : Nat) :
    cardA a (cut (R 0 a b) Q) b =
      tri (selected Q a) + selected Q a * (selected Q (a+b)-selected Q a) := by
  let f := fun j => if Q j then selected Q (min a (j+1)) else 0
  have he : cardA a (cut (R 0 a b) Q) b = total f (a+b) := by
    unfold cardA
    have eq (j : Nat) (hj : j<a+b) :
        total (fun i => val (cut (R 0 a b) Q) i j) (min a (j+1)) = f j := by
      by_cases q : Q j
      · simp only [f,q,if_true,selected]
        apply Nat.le_antisymm <;> apply mono <;> intro i hi <;>
          simp [val,cut,R,inside,q,show i<a by omega,show i≤j by omega,hj]
      · simp [f,q,val,cut,inside]
        generalize min a (j+1) = k
        induction k with
        | zero => rfl
        | succ k ih => rw [total,ih]
    apply Nat.le_antisymm <;> apply mono <;> intro j hj <;> rw [eq j hj] <;> exact Nat.le_refl _
  rw [he]
  clear he
  induction b with
  | zero =>
    rw [Nat.add_zero,Nat.sub_self,Nat.mul_zero,Nat.add_zero,← triangularCount]
    apply Nat.le_antisymm <;> apply mono <;> intro j hj <;>
      simp [f,Nat.min_eq_right (show j+1≤a by omega)]
  | succ b ih =>
    rw [Nat.add_succ,total,ih,stepQ Q (a+b)]
    have hl := limits Q a b
    by_cases q : Q (a+b)
    · simp only [f,q,if_true,Nat.min_eq_left (show a≤a+b+1 by omega)]
      rw [show selected Q (a+b)+1-selected Q a = (selected Q (a+b)-selected Q a)+1 by omega,
          Nat.mul_succ (selected Q a) (selected Q (a+b)-selected Q a)]
      omega
    · simp [f,q]

theorem fullA (a : Nat) (b : Nat) : cardA a (R 0 a b) b = tri a+a*b := by
  let Q : Mask Nat := fun _ => True
  have eq : cut (R 0 a b) Q = R 0 a b := by
    funext e
    simp [cut,Q,inside]
  have allQ (n : Nat) : selected Q n = n := by
    induction n with
    | zero => rfl
    | succ n ih => simp [stepQ,ih,Q]
  have m := inducedA a Q b
  rw [eq,allQ,allQ,show a+b-a=b by omega] at m
  exact m

theorem firstA (a : Nat) (b h : Nat) (many : 1 < tri a + a*b) (ok : Sol a b h) :
    ∃ x y : Nat, x ≤ a ∧ y ≤ b ∧ x*(x+1+2*y) ≤ 2^h ∧
        2*(tri a+a*b) ≤ 2^h+x*(x+1+2*y) := by
  obtain ⟨t,ht,worksT⟩ := ok 0
  cases t with
  | leaf =>
    have small := boundSingleA a _ b worksT
    rw [fullA] at small
    omega
  | ask Q y n =>
    rw [height] at ht
    rw [works] at worksT
    have mass := partitionA a (R 0 a b) Q b
    have yes := boundA a y _ b worksT.2.1
    have no := boundA a n _ b worksT.2.2
    have double (k : Nat) (hk : k+1≤h) : 2*2^k ≤ 2^h := by
      rw [Nat.mul_comm,← Nat.pow_succ]
      exact Nat.pow_le_pow_right (by decide) hk
    have hy := double (height y) (by omega)
    have hn := double (height n) (by omega)
    rw [fullA,inducedA] at mass
    rw [inducedA] at yes
    have l := limits Q a b
    have u := limits Q 0 a
    rw [Nat.zero_add,show selected Q 0 = 0 by rfl] at u
    refine ⟨selected Q a, selected Q (a+b)-selected Q a,by omega,by omega,?_⟩
    rw [Nat.mul_add,← twice,Nat.mul_left_comm (selected Q a) 2]
    omega

end Count

theorem atLeastFive (b h : Nat) (cap : 21+6*b ≤ 2^h) : 5 ≤ h := by
  by_cases ok : 5 ≤ h
  · exact ok
  have small : h=0 ∨ h=1 ∨ h=2 ∨ h=3 ∨ h=4 := by omega
  rcases small with e|e|e|e|e <;> subst h <;> simp [Nat.pow_succ] at cap <;> omega

theorem excludeSix (b h : Nat) (eq : 21+6*b+1 = 2^h) : ¬ Sol 6 b h := by
  intro ok
  have hh := atLeastFive b h (by omega)
  obtain ⟨n,hn⟩ : ∃ n, h=n+4 := ⟨h-4,by omega⟩
  subst h
  have mods := QuantAge.Five.residues n
  dsimp only at mods
  have ht : tri 6 = 21 := by decide
  obtain ⟨x,y,hx,hy,u,v⟩ := firstA 6 b (n+4) (by omega) ok
  rw [ht] at v
  have opts : x=0 ∨ x=1 ∨ x=2 ∨ x=3 ∨ x=4 ∨ x=5 ∨ x=6 := by omega
  rcases opts with a|a|a|a|a|a|a <;> subst x <;> omega

/- Pull back a decision tree along an injective relabelling. The ordered
   pairs need only stay ordered on the chosen input family. -/
def pull (f : Nat → Nat) : Tree Nat → Tree Nat
  | .leaf => .leaf
  | .ask Q y n => .ask (fun i => Q (f i)) (pull f y) (pull f n)

theorem pullHeight (f : Nat → Nat) (t : Tree Nat) : height (pull f t) = height t := by
  induction t with
  | leaf => rfl
  | ask Q y n iy inn => simp only [pull,height,iy,inn]

theorem pullWorks (f : Nat → Nat) (inj : ∀ i j, f i = f j → i=j)
    (t : Tree Nat) (F G : Family Nat) (sub : ∀ e, F e → G (f e.1,f e.2))
    (ok : works none t G) : works none (pull f t) F := by
  induction t generalizing F G with
  | leaf =>
    rw [pull,works]
    rw [works] at ok
    intro e g he hg
    have eq := ok _ _ (sub e he) (sub g hg)
    exact Prod.ext (inj _ _ (congrArg Prod.fst eq)) (inj _ _ (congrArg Prod.snd eq))
  | ask Q y n iy inn =>
    rw [pull,works]
    rw [works] at ok
    refine ⟨by intro v hv; contradiction, iy _ _ ?_ ok.2.1, inn _ _ ?_ ok.2.2⟩
    · exact fun e he => ⟨sub e he.1,he.2⟩
    · exact fun e he => ⟨sub e he.1,fun k => he.2 ⟨he.1,k.2⟩⟩

/- Label order before the two cuts is hub v, hub u, four ordinary rows,
   y independent sites Y and m independent sites M. In the last child,
   v is the hub, u the row, and Y without its first k labels are columns.
   Put M before those columns so the new private block is contiguous. -/
def lastChild (l y m k : Nat) : Family Nat := fun e =>
  (e.1=l ∧ l ≤ e.2 ∧ e.2<l+6+y+m) ∨ (e.1=l+1 ∧ l+6+k ≤ e.2 ∧ e.2<l+6+y)

theorem lastFits (l y m k h : Nat) (le : k ≤ y)
    (last : Cone 2 (y-k+1) (4+m+k) h) : feasible none h (lastChild l y m k) := by
  let f := fun i : Nat => if i<l+6+k then i else if i<l+6+y then i+m else if i<l+6+y+m then i-(y-k) else i
  have inj : ∀ i j, f i = f j → i=j := by
    intro i j eq
    unfold f at eq
    by_cases ia : i<l+6+k <;> by_cases ib : i<l+6+y <;>
      by_cases ja : j<l+6+k <;> by_cases jb : j<l+6+y <;>
      by_cases ic : i<l+6+y+m <;> by_cases jc : j<l+6+y+m <;>
      simp only [ia,ib,ja,jb,ic,jc,if_true,if_false] at eq <;> omega
  obtain ⟨tree,ht,ok⟩ := last l (l+2) (l+6+m+k) (by omega) (by omega)
  refine ⟨pull f tree,by rw [pullHeight]; exact ht, pullWorks f inj tree _ _ ?_ ok⟩
  intro e he
  simp only [lastChild] at he
  have first : f e.1 = e.1 := by
    simp [f,show e.1<l+6+k by omega]
  simp only [coneGraph,interval,first]
  unfold f
  by_cases a : e.2<l+6+k <;> by_cases b : e.2<l+6+y <;>
    by_cases c : e.2<l+6+y+m <;>
    simp only [a,b,c,if_true,if_false] <;> omega

theorem assemble (y m k h : Nat) (le : k ≤ y)
    (yes : Sol 4 y (h+1))
    (mid : Cone 5 (m+1) k h)
    (last : Cone 2 (y-k+1) (4+m+k) h) : Sol 6 (y+m) (h+2) := by
  intro l
  let A : Mask Nat := interval (l+2) (4+y)
  let B : Mask Nat := fun i => interval (l+1) (5+k) i ∨ l+6+y≤i
  let F := R l 6 (y+m)
  have no : feasible none (h+1) (rest F (cut F A)) := by
    apply join B (mid (l+1) (l+6) (l+6+y) (by omega) (by omega)) (lastFits l y m k h le last)
    all_goals
      intro e he hm
      simp only [rest,cut,F,A,B,R,inside,coneGraph,lastChild,interval] at he hm ⊢
      omega
  apply join A (yes (l+2)) no
  · intro e he hm
    simp only [R,A,inside,interval] at he hm ⊢
    omega
  · exact fun _ a b => ⟨a,fun e => b e.2⟩

def terminals : Terminals := ⟨coneRows,binaryRows,hookRows⟩

theorem fourFits (n : Nat) : Sol 4 (4*2^n-3) (n+4) := by
  cases n with
  | zero =>
    exact peelCut 3 1 0 3 (by decide)
      (split 2 1 0 2 (twoRows 0 2 (by decide)) (oneRow 2 2 (by decide)))
      (coneRows 4 2 0 3 (by decide) (by decide) (by decide) (by decide) (by decide))
  | succ n =>
    obtain ⟨pos,hm⟩ := QuantAge.Five.power n
    have w : budget (Sol 4 (4*2^(n+1)-3)) (32*2^n) :=
      QuantAge.Five.four (rules terminals) _ _ pos hm (by rw [Nat.pow_succ]; omega)
    exact w (n+1+4) (by rw [show n+1+4=n+5 by omega,Nat.pow_add,show (2:Nat)^5=32 by decide,Nat.mul_comm 32])

theorem construct (b n : Nat) (cap : 23+6*b ≤ 32*2^n) : Sol 6 b (n+5) := by
  let z := (2:Nat)^n
  let y := 4*z-3
  let m := (32*z-23)/6-y
  let k := min y (8*z-5*(m+1))
  have pos : 1 ≤ z := (QuantAge.Five.power n).1
  have low : 6*(m+1) ≤ 8*z := by unfold m y; omega
  have high : b ≤ y+m := by unfold m y z; omega
  have le : k ≤ y := by unfold k; omega
  have mid : budget (Cone 5 (m+1) k) (2*(4*z)) :=
    QuantAge.Five.cone (rules terminals) (m+1) k (4*z) (by omega)
      (by unfold k; omega) (by omega)
  have tail : 2*(y-k+1)+(4+m+k) ≤ 8*z := by
    unfold k m y
    omega
  have eq : 8*z=2^(n+3) := by unfold z; rw [Nat.pow_add,show (2:Nat)^3=8 by decide,Nat.mul_comm 8]
  apply restrictSol 6 b (y+m) _ high
  exact assemble y m k (n+3) le (fourFits n)
    (mid (n+3) (by omega))
    (binaryRows _ _ _ (by omega) (by omega))

theorem sufficient (b h : Nat) (cap : 23+6*b ≤ 2^h) : Sol 6 b h := by
  have hh := atLeastFive b h (by omega)
  obtain ⟨n,hn⟩ : ∃ n, h=n+5 := ⟨h-5,by omega⟩
  subst h
  rw [Nat.pow_add,Nat.mul_comm (2^n)] at cap
  exact construct b n cap

/-- Full attainable-depth criterion, including the counting lower bound. -/
theorem six (b h : Nat) :
    Sol 6 b h ↔ 21+6*b ≤ 2^h ∧ 21+6*b+1 ≠ 2^h := by
  constructor
  · intro ok
    obtain ⟨tree,ht,w⟩ := ok 0
    have bd := boundA 6 tree _ b w
    rw [fullA,show tri 6 = 21 by decide] at bd
    exact ⟨Nat.le_trans bd (Nat.pow_le_pow_right (by decide) ht),fun e => excludeSix b h e ok⟩
  · rintro ⟨cap,ne⟩
    have hh := atLeastFive b h cap
    obtain ⟨n,hn⟩ : ∃ n, h=n+4 := ⟨h-4,by omega⟩
    subst h
    have mods := QuantAge.Five.residues n
    dsimp only at mods
    exact sufficient b _ (by omega)

theorem sixSite (b h : Nat) (cap : 21+6*b ≤ 2^h) :
    (Sol 6 b h ↔ 21+6*b+1 ≠ 2^h) ∧ Sol 6 b (h+1) := by
  exact ⟨⟨fun ok => ((six b h).mp ok).2,fun ne => (six b h).mpr ⟨cap,ne⟩⟩, sufficient b (h+1) (by rw [Nat.pow_succ]; omega)⟩

#print axioms firstA
#print axioms six
#print axioms sixSite
end QuantAge.SixSite
