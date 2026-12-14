import Std

/- Integer representative calculations for B15 and B16.
   T and Y may be chosen modulo any sufficiently large power of two.
   The assumptions on the sums at T = 1 are the row-weight counts.
   No Fourier transform or enumeration of abstract Wick graphs is assumed proved. -/
namespace ATF.Round7C.Graphs

abbrev Terms := List (Nat × Nat)

def F (s : Terms) (T Y : Int) : Int :=
  (s.map (fun qr => T ^ qr.1 * Y ^ qr.2)).sum

def raw (s : Terms) (T Y : Int) := F s T Y - F s T 1

def cross (s z : Terms) (T Y : Int) :=
  F s T Y * F z T 1 - F s T 1 * F z T Y

def odd (x : Int) := ∃ w : Int, x = 2*w + 1
def exactAt (n : Nat) (x : Int) := ∃ w : Int, x = 2^n*w ∧ odd w

theorem exactAt_spec {n : Nat} {x : Int} (e : exactAt n x) :
    (2:Int)^n ∣ x ∧ ¬(2:Int)^(n+1) ∣ x := by
  obtain ⟨w,rfl,v,rfl⟩ := e
  refine ⟨⟨_,rfl⟩,?_⟩
  rintro ⟨b,h⟩
  rw [Int.pow_succ,Int.mul_assoc] at h
  have hp : (0:Int) < 2^n := Int.pow_pos (by decide)
  have := Int.eq_of_mul_eq_mul_left (by omega : (2:Int)^n ≠ 0) h
  omega

private theorem odd_mul {x y : Int} (a : odd x) (b : odd y) : odd (x*y) := by
  obtain ⟨u,rfl⟩ := a
  obtain ⟨v,rfl⟩ := b
  exact ⟨2*u*v+u+v, by grind only⟩

private theorem low_power {n m : Nat} (h : n ≤ m) : (2:Int)^n ∣ 2^m := by
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le h
  exact ⟨2^k,Int.pow_add _ _ _⟩

private theorem perturb {n m : Nat} {x y : Int} (e : exactAt n x)
    (lt : n < m) (corr : (2:Int)^m ∣ y - x) : exactAt n y := by
  obtain ⟨u,rfl,v,rfl⟩ := e
  obtain ⟨w,hw⟩ := Int.dvd_trans (low_power (n:=n+1) lt) corr
  rw [Int.pow_succ] at hw
  exact ⟨2*(v+w)+1, by grind only, v+w,rfl⟩

private theorem diff_pow (x : Int) (n : Nat) : x-1 ∣ x^n-1 := by
  induction n with
  | zero => exact ⟨0,by grind only⟩
  | succ n ih =>
    obtain ⟨t,ht⟩ := ih
    rw [Int.pow_succ]
    exact ⟨x*t+1, by grind only⟩

private theorem mixed (s : Terms) (T Y : Int) :
    (T-1)*(Y-1) ∣ raw s T Y - raw s 1 Y := by
  induction s with
  | nil => exact ⟨0,by simp [raw,F]⟩
  | cons a s ih =>
    obtain ⟨u,hu⟩ := diff_pow T a.1
    obtain ⟨v,hv⟩ := diff_pow Y a.2
    obtain ⟨w,hw⟩ := ih
    refine ⟨u*v+w,?_⟩
    simp only [raw,F,List.map_cons,List.sum_cons,Int.one_pow] at hw ⊢
    grind only

private theorem one_diff (s : Terms) (x : Int) :
    x-1 ∣ F s x 1 - F s 1 1 ∧ x-1 ∣ raw s 1 x := by
  induction s with
  | nil => simp [raw,F]
  | cons a s ih =>
    obtain ⟨⟨u,hu⟩,⟨v,hv⟩⟩ := ih
    obtain ⟨w,hw⟩ := diff_pow x a.1
    obtain ⟨r,hr⟩ := diff_pow x a.2
    refine ⟨⟨u+w,?_⟩,⟨v+r,?_⟩⟩ <;>
      simp only [raw,F,List.map_cons,List.sum_cons,Int.one_pow] at * <;> grind only

private theorem mixed_cross (s z : Terms) (T Y : Int) :
    (T-1)*(Y-1) ∣ cross s z T Y - cross s z 1 Y := by
  obtain ⟨u,hu⟩ := mixed s T Y
  obtain ⟨v,hv⟩ := mixed z T Y
  obtain ⟨a,ha⟩ := (one_diff s T).1
  obtain ⟨b,hb⟩ := (one_diff z T).1
  obtain ⟨c,hc⟩ := (one_diff s Y).2
  obtain ⟨d,hd⟩ := (one_diff z Y).2
  refine ⟨u*F z T 1-v*F s T 1+b*c-a*d,?_⟩
  unfold raw at hu hv hc hd
  unfold cross
  grind only

theorem corrections (s z : Terms) {h : Nat} {T Y : Int}
    (ht : 16 ∣ T-1) (hy : (2:Int)^h ∣ Y-1) :
    (2:Int)^(h+4) ∣ raw s T Y - raw s 1 Y ∧
    (2:Int)^(h+4) ∣ cross s z T Y - cross s z 1 Y := by
  have hh : (2:Int)^(h+4) ∣ (T-1)*(Y-1) := by
    rw [Int.pow_add,Int.mul_comm]
    exact Int.mul_dvd_mul ht hy
  exact ⟨Int.dvd_trans hh (mixed s T Y),Int.dvd_trans hh (mixed_cross s z T Y)⟩


private theorem odd_of_step {Y : Int} {h : Nat} (pos : 0 < h) (e : exactAt h (Y-1)) :
    odd Y := by
  have div := Int.dvd_trans (low_power (n:=1) pos) (exactAt_spec e).1
  change (2:Int) ∣ Y-1 at div
  obtain ⟨w,hw⟩ := div
  exact ⟨w,by omega⟩

theorem mode_unit (s : Terms) {T Y : Int} (ht : 16 ∣ T-1) (hy : odd Y)
    (count : odd (F s 1 1)) : odd (F s T 1) ∧ odd (F s T Y) := by
  obtain ⟨u,hu⟩ := (one_diff s T).1
  obtain ⟨v,hv⟩ := (one_diff s Y).2
  obtain ⟨w,hw⟩ := mixed s T Y
  obtain ⟨d,hd⟩ := count
  obtain ⟨t,ht⟩ := ht
  obtain ⟨y,hy⟩ := hy
  unfold raw at hv hw
  exact ⟨⟨d+8*t*u,by grind only⟩,⟨d+8*t*u+y*v+16*t*y*w,by grind only⟩⟩

theorem common_counts {s z : Terms} {h : Nat} {T Y : Int}
    (ht : 16 ∣ T-1) (hy : (2:Int)^h ∣ Y-1)
    (same : ∀ y : Int, F s 1 y = F z 1 y) :
    (2:Int)^(h+4) ∣ cross s z T Y := by
  have corr := (corrections s z ht hy).2
  have zero : cross s z 1 Y = 0 := by
    unfold cross
    rw [same Y,same 1]
    grind only
  rwa [zero,Int.sub_zero] at corr

def Plane (s : Terms) (N : Int) := ∀ y : Int, F s 1 y = N*(1+6*y^2+2*y^3)
def ThroughZero (s : Terms) (N : Int) := ∀ y : Int, F s 1 y = N*(1+2*y^3)
def Translated (s : Terms) (N : Int) := ∀ y : Int, F s 1 y = 3*N*y^2

theorem plane_bounds {s z : Terms} {h : Nat} {T Y N : Int}
    (ht : 16 ∣ T-1) (pos : 0 < h) (hy : exactAt h (Y-1)) (hn : odd N)
    (ps : Plane s N) (pz : Plane z N) :
    exactAt (h+1) (raw s T Y) ∧ (2:Int)^(h+4) ∣ cross s z T Y := by
  have div := (exactAt_spec hy).1
  obtain ⟨t,hty⟩ := odd_of_step pos hy
  refine ⟨perturb ?_ (by omega) (corrections s z ht div).1,
    common_counts ht div (fun y => (ps y).trans (pz y).symm)⟩
  obtain ⟨u,hu,ou⟩ := hy
  have od : odd (Y+2) := ⟨t+1,by omega⟩
  refine ⟨u*N*((Y+2)*(Y+2)),?_,odd_mul (odd_mul ou hn) (odd_mul od od)⟩
  unfold raw
  rw [ps Y,ps 1,Int.pow_succ]
  grind only

theorem constant_through_zero {s : Terms} {h : Nat} {T Y N : Int}
    (ht : 16 ∣ T-1) (pos : 0 < h) (hy : exactAt h (Y-1))
    (hn : odd N) (ps : ThroughZero s N) : exactAt (h+1) (raw s T Y) := by
  obtain ⟨t,hty⟩ := odd_of_step pos hy
  apply perturb (x:=raw s 1 Y) _ (by omega) (corrections s s ht (exactAt_spec hy).1).1
  obtain ⟨u,hu,ou⟩ := hy
  have od : odd (Y*Y+Y+1) := ⟨t*Y+Y,by grind only⟩
  refine ⟨u*N*(Y*Y+Y+1),?_,odd_mul (odd_mul ou hn) od⟩
  unfold raw
  rw [ps Y,ps 1,Int.pow_succ]
  grind only

theorem constant_translated {s z : Terms} {h : Nat} {T Y N : Int}
    (ht : 16 ∣ T-1) (pos : 0 < h) (hy : exactAt h (Y-1)) (hn : odd N)
    (ps : Translated s N) (pz : ThroughZero z N) :
    (2:Int)^(h+1) ∣ raw s T Y ∧
    (2:Int)^(min (2*h) (h+4)) ∣ cross s z T Y ∧
    (h < 4 → exactAt (2*h) (cross s z T Y)) := by
  obtain ⟨t,hty⟩ := odd_of_step pos hy
  obtain ⟨r,c⟩ := corrections s z ht (exactAt_spec hy).1
  obtain ⟨u,hu,ou⟩ := hy
  have low : (2:Int)^(h+1) ∣ raw s 1 Y := by
    refine ⟨3*N*u*(t+1),?_⟩
    unfold raw
    rw [ps Y,ps 1,Int.pow_succ]
    grind only
  have e : exactAt (2*h) (cross s z 1 Y) := by
    have od : odd (-3) := ⟨-2,rfl⟩
    have p : odd (2*Y+1) := ⟨Y,rfl⟩
    refine ⟨(-3)*(u*N)*(u*N)*(2*Y+1),?_,odd_mul (odd_mul
      (odd_mul od (odd_mul ou hn)) (odd_mul ou hn)) p⟩
    unfold cross
    rw [ps Y,ps 1,pz Y,pz 1,Nat.two_mul,Int.pow_add]
    grind only
  refine ⟨?_,?_,fun small => perturb e (by omega) c⟩
  · have hsum := Int.dvd_add (Int.dvd_trans (low_power (n:=h+1) (by omega)) r) low
    rwa [Int.sub_add_cancel] at hsum
  · have hsum := Int.dvd_add (Int.dvd_trans (low_power (Nat.min_le_right (2*h) _)) c)
      (Int.dvd_trans (low_power (Nat.min_le_left _ _)) (exactAt_spec e).1)
    rwa [Int.sub_add_cancel] at hsum

/- Six named triples in the order 0,...,5. The six conjuncts below
   use the conjugate-to-positive permutations of the order-six graph. -/
abbrev K := Fin 3
abbrev Site := Fin 6
abbrev Row := Site → K

def matchAt (a b c : Row) (i p q r : Site) : Prop :=
  a i = a p ∧ b i = b q ∧ a i + b i = a r + b r ∧
    c p = c q ∧ a i - c p = a r - c r

def paired (a b c : Row) : Prop :=
  matchAt a b c 0 3 0 4 ∧ matchAt a b c 1 2 3 2 ∧
  matchAt a b c 2 1 4 1 ∧ matchAt a b c 3 0 2 5 ∧
  matchAt a b c 4 5 1 0 ∧ matchAt a b c 5 4 5 3

def row (a b c d e f : K) : Row
  | 0 => a
  | 1 => b
  | 2 => c
  | 3 => d
  | 4 => e
  | 5 => f

def ra (u v A J : K) := row u A A u (u+v-J) (u+v-J)
def rb (v J : K) := row v J J J J (0-J-v)
def rc (v X J : K) := row X (X+v-J) X X (X+v-J) (X+v-J)

theorem all_lifts (u v A J X : K) : paired (ra u v A J) (rb v J) (rc v X J) := by
  simp only [paired,matchAt,ra,rb,rc,row]
  grind

private theorem row_ext (a : Row) (b c d e f g : K)
    (h : a 0=b ∧ a 1=c ∧ a 2=d ∧ a 3=e ∧ a 4=f ∧ a 5=g) :
    a = row b c d e f g := by
  funext i
  have hi : ∀ j : Site, j=0 ∨ j=1 ∨ j=2 ∨ j=3 ∨ j=4 ∨ j=5 := by decide +kernel
  rcases hi i with rfl|rfl|rfl|rfl|rfl|rfl <;> simp only [row] <;> grind only

theorem recover_lift (a b c : Row) (valid : paired a b c) :
    a = ra (a 0) (b 0) (a 1) (b 1) ∧ b = rb (b 0) (b 1) ∧
      c = rc (b 0) (c 0) (b 1) := by
  unfold paired matchAt at valid
  have ha : a 4 = a 0+b 0-b 1 := by grind
  have hb : b 5 = 0-b 1-b 0 := by grind
  have hc : c 4 = c 0+b 0-b 1 := by grind
  refine ⟨row_ext _ _ _ _ _ _ _ ?_,row_ext _ _ _ _ _ _ _ ?_,row_ext _ _ _ _ _ _ _ ?_⟩ <;>
    grind only

def nonzero (x : K) : Nat := if x=0 then 0 else 1
def selected (a b : Row) := nonzero (a 5) + nonzero (b 5) + nonzero (0-(a 5 + b 5))
def r6 (u v J : K) := selected (ra u v 0 J) (rb v J)

def three (f : K → Terms) := f 0 ++ f 1 ++ f 2

-- q is arbitrary. The sum of original strand weights gives one such choice.
def sixth (u v : K) (q : Row → Row → Row → Nat) :=
  three fun A => three fun X => three fun J =>
    [(q (ra u v A J) (rb v J) (rc v X J), r6 u v J)]

theorem selected_at_zero (a b c : Row) (valid : paired a b c) (base : a 0=0 ∧ b 0=0) :
    (a 5,b 5,0-(a 5+b 5)) = (0-b 1,0-b 1,0-b 1) := by
  obtain ⟨ha,hb,_⟩ := recover_lift a b c valid
  have a5 : a 5=0-b 1 := by
    conv => lhs; rw [ha]
    simp only [ra,row,base.1,base.2]
    grind
  have b5 : b 5=0-b 1 := by
    conv => lhs; rw [hb]
    simp only [rb,row,base.2]
    grind
  rw [a5,b5]
  grind

private theorem counts (u v : K) (y : Int) :
    y^(r6 u v 0) + y^(r6 u v 1) + y^(r6 u v 2) =
      if u=v then (1+2*y^3) else 3*y^2 := by
  have hr : ∀ a b : K, (a=b ∧
      ((r6 a b 0,r6 a b 1,r6 a b 2) = (0,3,3) ∨
       (r6 a b 0,r6 a b 1,r6 a b 2) = (3,0,3) ∨
       (r6 a b 0,r6 a b 1,r6 a b 2) = (3,3,0))) ∨
      (a≠b ∧ (r6 a b 0,r6 a b 1,r6 a b 2) = (2,2,2)) := by decide +kernel
  have he := hr u v
  simp only [Prod.mk.injEq] at he
  rcases he with ⟨h,dt⟩|⟨h,a,b,c⟩
  · rw [ite_eq_left h]
    rcases dt with ⟨a,b,c⟩|⟨a,b,c⟩|⟨a,b,c⟩ <;> rw [a,b,c] <;> grind only
  · rw [ite_eq_right h,a,b,c]
    grind only

private theorem sum_three (f : K → Terms) (y : Int) :
    F (three f) 1 y = F (f 0) 1 y + F (f 1) 1 y + F (f 2) 1 y := by
  simp only [F,three,List.map_append,List.sum_append]

theorem sixth_counts (u v : K) (q : Row → Row → Row → Nat) :
    if u=v then ThroughZero (sixth u v q) 9 else Translated (sixth u v q) 9 := by
  have per (A X : K) (y : Int) :
      F (three fun J => [(q (ra u v A J) (rb v J) (rc v X J), r6 u v J)]) 1 y =
        if u=v then (1+2*y^3) else 3*y^2 := by
    rw [sum_three]
    simpa only [F,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,
      Int.one_pow,Int.one_mul,Int.add_zero] using counts u v y
  split <;> intro y <;> simp only [sixth, sum_three, per] <;> grind only

theorem doubling_failure {T Y : Int} (ht : 32 ∣ 49*T-1) (hy : 32 ∣ 7*Y-1)
    (q : Row → Row → Row → Nat) :
    let s := sixth 1 0 q
    let z := sixth 0 0 q
    exactAt 2 (raw z T Y) ∧ exactAt 2 (cross s z T Y) ∧ ¬32 ∣ cross s z T Y := by
  have ht' : 16 ∣ T-1 := by omega
  have hy' : exactAt 1 (Y-1) := by
    change ∃ w : Int, Y-1 = 2*w ∧ odd w
    exact ⟨(Y-1)/2,by omega,(Y-1)/4,by omega⟩
  have h0 : ThroughZero (sixth 0 0 q) 9 := by simpa using sixth_counts 0 0 q
  have h1 : Translated (sixth 1 0 q) 9 := by simpa using sixth_counts 1 0 q
  have hn : odd 9 := ⟨4,rfl⟩
  have e := (constant_translated ht' (by decide) hy' hn h1 h0).2.2 (by decide)
  refine ⟨constant_through_zero ht' (by decide) hy' hn h0,e,?_⟩
  exact fun d => (exactAt_spec e).2 (Int.dvd_trans (show (2:Int)^(2*1+1) ∣ 32 by decide) d)

/- Leading moment and mixed moment tests for a general exponent list. -/
def R (s : Terms) : Int := (s.map (fun a => (a.2:Int))).sum
def P (s : Terms) : Int := (s.map (fun a => (a.1:Int)*a.2)).sum

private theorem pow_linear {x : Int} (ox : odd x) (n : Nat) :
    ∃ w : Int, x^n-1 = (x-1)*((n:Int)+2*w) := by
  obtain ⟨a,ha⟩ := ox
  induction n with
  | zero => exact ⟨0,by simp⟩
  | succ n ih =>
    obtain ⟨w,hw⟩ := ih
    refine ⟨x*w+a*n,?_⟩
    rw [Int.pow_succ,Int.natCast_succ]
    grind only

private theorem leading (s : Terms) {Y : Int} (oy : odd Y) :
    ∃ v : Int, raw s 1 Y = (Y-1)*(R s+2*v) := by
  induction s with
  | nil => exact ⟨0,by simp [raw,F,R]⟩
  | cons a s ih =>
    obtain ⟨v,hv⟩ := ih
    obtain ⟨w,hw⟩ := pow_linear oy a.2
    refine ⟨v+w,?_⟩
    simp only [raw,F,R,List.map_cons,List.sum_cons,Int.one_pow] at hv ⊢
    grind only

private theorem mixed_leading (s : Terms) {T Y : Int} (ot : odd T) (oy : odd Y) :
    ∃ w : Int, raw s T Y - raw s 1 Y = (T-1)*(Y-1)*(P s+2*w) := by
  induction s with
  | nil => exact ⟨0,by simp [raw,F,P]⟩
  | cons a s ih =>
    obtain ⟨w,hw⟩ := ih
    obtain ⟨u,hu⟩ := pow_linear ot a.1
    obtain ⟨v,hv⟩ := pow_linear oy a.2
    refine ⟨w+u*a.2+v*a.1+2*u*v,?_⟩
    simp only [raw,F,P,List.map_cons,List.sum_cons,Int.one_pow] at hw ⊢
    grind only

theorem parity_test {s z : Terms} {h : Nat} {T Y : Int}
    (ht : 16 ∣ T-1) (pos : 0 < h) (hy : exactAt h (Y-1))
    (hs : odd (R s)) (hz : 2 ∣ R z) (base : odd (F z 1 1)) :
    exactAt h (raw s T Y) ∧ exactAt h (cross s z T Y) := by
  have oy := odd_of_step pos hy
  obtain ⟨r,c⟩ := corrections s z ht (exactAt_spec hy).1
  obtain ⟨v,hv⟩ := leading s oy
  obtain ⟨w,hw⟩ := leading z oy
  obtain ⟨u,hu,ou⟩ := hy
  obtain ⟨a,ha⟩ := hs
  obtain ⟨b,hb⟩ := hz
  have er : odd (R s+2*v) := ⟨a+v,by omega⟩
  have ec : odd ((R s+2*v)*F z 1 1 - (R z+2*w)*F s 1 1) := by
    obtain ⟨d,hd⟩ := odd_mul er base
    exact ⟨d-(b+w)*F s 1 1,by grind only⟩
  refine ⟨perturb ?_ (by omega) r, perturb ?_ (by omega) c⟩
  · exact ⟨_,by rw [hv,hu,Int.mul_assoc],odd_mul ou er⟩
  · refine ⟨_,?_,odd_mul ou ec⟩
    unfold raw at hv hw
    unfold cross
    grind only

theorem mixed_test {s z : Terms} {h : Nat} {T Y : Int}
    (ht : exactAt 4 (T-1)) (pos : 0 < h) (hy : exactAt h (Y-1))
    (same : ∀ y : Int, F s 1 y = F z 1 y)
    (base : odd (F z 1 1)) (even : 2 ∣ R s) (gap : odd (P s - P z)) :
    exactAt (h+4) (cross s z T Y) := by
  have ot := odd_of_step (by decide) ht
  have oy := odd_of_step pos hy
  obtain ⟨u,hu⟩ := mixed_leading s ot oy
  obtain ⟨v,hv⟩ := mixed_leading z ot oy
  obtain ⟨w,hw⟩ := leading s oy
  obtain ⟨a,ha⟩ := (one_diff s T).1
  obtain ⟨b,hb⟩ := (one_diff z T).1
  have e : raw z 1 Y = (Y-1)*(R s+2*w) := by
    unfold raw
    rw [←same Y,←same 1]
    exact hw
  let C := (P s+2*u)*F z T 1 - (P z+2*v)*F s T 1 + (R s+2*w)*(b-a)
  have eq : cross s z T Y = (T-1)*(Y-1)*C := by
    unfold C cross
    rw [same 1] at ha
    unfold raw at hu hv hw e
    grind only
  have oc : odd C := by
    obtain ⟨ds,hs⟩ := (mode_unit s (exactAt_spec ht).1 oy (by rwa [same 1])).1
    obtain ⟨dz,hz⟩ := (mode_unit z (exactAt_spec ht).1 oy base).1
    obtain ⟨d,hd⟩ := gap
    obtain ⟨r,hr⟩ := even
    refine ⟨d+P s*dz-P z*ds+u*F z T 1-v*F s T 1+(r+w)*(b-a),?_⟩
    unfold C
    grind only
  obtain ⟨t,het,odt⟩ := ht
  obtain ⟨y,hey,ody⟩ := hy
  refine ⟨(t*y)*C,?_,odd_mul (odd_mul odt ody) oc⟩
  rw [eq,het,hey,Int.pow_add]
  grind only

-- The interior insertion at k=(0,1,2) and k=0 in the order-two graph.
def inside : Terms := [(3,0),(8,2),(7,2),(6,2),(10,3),(8,2),(6,2),(9,2),(9,3)]
def origin : Terms := [(0,0),(6,2),(6,2),(3,2),(8,3),(7,2),(3,2),(7,2),(8,3)]

theorem order_two {h : Nat} {T Y : Int}
    (ht : exactAt 4 (T-1)) (pos : 0 < h) (hy : exactAt h (Y-1)) :
    exactAt (h+1) (raw inside T Y) ∧ exactAt (h+4) (cross inside origin T Y) := by
  have ps : Plane inside 1 := by
    intro y
    simp only [F,inside,List.map_cons,List.sum_cons,List.map_nil,List.sum_nil,Int.one_pow]
    grind only
  have pz : Plane origin 1 := by
    intro y
    simp only [F,origin,List.map_cons,List.sum_cons,List.map_nil,List.sum_nil,Int.one_pow]
    grind only
  exact ⟨(plane_bounds (exactAt_spec ht).1 pos hy ⟨0,rfl⟩ ps pz).1,
    mixed_test ht pos hy (fun y => (ps y).trans (pz y).symm) ⟨4,rfl⟩ ⟨9,rfl⟩ ⟨16,rfl⟩⟩

theorem tripling {T : Int} (ht : 512 ∣ 49*T-1) :
    exactAt 5 (raw inside T T) ∧ exactAt 8 (cross inside origin T T) := by
  have e : exactAt 4 (T-1) := by
    change ∃ w : Int, T-1 = 16*w ∧ odd w
    exact ⟨(T-1)/16,by omega,(T-1)/32,by omega⟩
  exact order_two e (by decide) e

end ATF.Round7C.Graphs
