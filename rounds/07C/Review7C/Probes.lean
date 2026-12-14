import Std

/- B18. Finite symplectic geometry of the restricted measurement problem.
   Labels use the sign convention [w,z] = b·u - a·v for w=(a,b), z=(u,v).
   No probability, quantum-channel or valuation hypotheses enter these statements. -/
namespace ATF.Round7C.Probes

abbrev F := Fin 3
abbrev H := F × F
abbrev V := H × H

def zero : H := (0, 0)
def opp (u : H) : H := (0 - u.1, 0 - u.2)
def conjugate (z : V) : V := (opp z.1, opp z.2)
def dot (u v : H) : F := u.1 * v.1 + u.2 * v.2
def bracket (w z : V) : F := dot w.2 z.1 - dot w.1 z.2

def matrix (s u : H) : H :=
  (s.1 * u.1 + s.2 * u.2, s.2 * u.1 - s.1 * u.2)

/-- The special symbol none is the position plane. -/
def label : Option H → H → V
  | none, u => (zero, u)
  | some s, u => (u, matrix s u)

def member (L : Option H) (w : V) : Prop := ∃ u, label L u = w

def combine (p : V × V) (u : H) : V :=
  ((u.1 * p.1.1.1 + u.2 * p.2.1.1, u.1 * p.1.1.2 + u.2 * p.2.1.2),
   (u.1 * p.1.2.1 + u.2 * p.2.2.1, u.1 * p.1.2.2 + u.2 * p.2.2.2))

theorem parameterization (L : Option H) (u : H) :
    label L u = combine (label L (1,0), label L (0,1)) u := by
  rcases u with ⟨x,y⟩
  rcases L with _ | ⟨s,t⟩
  · revert x y
    decide +kernel
  · revert s t x y
    decide +kernel

theorem independent (L : Option H) (u v : H) (eq : label L u = label L v) : u = v := by
  cases L with
  | none => exact congrArg Prod.snd eq
  | some _ => exact congrArg Prod.fst eq

theorem commuting (L : Option H) (u v : H) :
    bracket (label L u) (label L v) = 0 := by
  rcases u with ⟨x,y⟩
  rcases v with ⟨a,b⟩
  rcases L with _ | ⟨s,t⟩
  · revert x y a b
    decide +kernel
  · revert s t x y a b
    decide +kernel

theorem self_orthogonal (L : Option H) (w : V) :
    (∀ u, bracket w (label L u) = 0) ↔ member L w := by
  constructor
  · intro h
    have h₁ := h (1,0)
    have h₂ := h (0,1)
    clear h
    rcases w with ⟨⟨x,y⟩,⟨a,b⟩⟩
    rcases L with _ | ⟨s,t⟩
    · refine ⟨(a,b),?_⟩
      revert x y a b
      decide +kernel
    · refine ⟨(x,y),?_⟩
      revert s t x y a b
      decide +kernel
  · rintro ⟨v, rfl⟩ u
    exact commuting L v u

/-- The norm of a nonzero u is 1 or 2 in F₃ and hence equals its own inverse. -/
def slope (u v : H) : H :=
  let d := dot u u
  (d * (u.1 * v.1 - u.2 * v.2), d * (u.2 * v.1 + u.1 * v.2))

theorem slope_solution (u v : H) (h : u ≠ zero) : matrix (slope u v) u = v := by
  rcases u with ⟨x,y⟩
  rcases v with ⟨a,b⟩
  revert x y a b
  decide +kernel

theorem slope_unique (u s : H) (h : u ≠ zero) : slope u (matrix s u) = s := by
  rcases u with ⟨x,y⟩
  rcases s with ⟨a,b⟩
  revert x y a b
  decide +kernel

def setting (w : V) : Option H :=
  if w.1 = zero then none else some (slope w.1 w.2)

theorem spread (w : V) (h : w ≠ (zero,zero)) (L : Option H) :
    member L w ↔ L = setting w := by
  constructor
  · rintro ⟨u,rfl⟩
    cases L with
    | none => simp [label, setting]
    | some s =>
      have hu : u ≠ zero := by
        intro eu
        apply h
        clear h
        rw [eu]
        rcases s with ⟨a,b⟩
        revert a b
        decide +kernel
      simp [label, setting, hu, slope_unique u s hu]
  · rintro rfl
    unfold setting
    split
    · rename_i hw
      exact ⟨w.2,Prod.ext hw.symm rfl⟩
    · rename_i hw
      exact ⟨w.1,Prod.ext rfl (slope_solution w.1 w.2 hw)⟩

/- Any two generators are allowed below, including dependent or noncommuting
   choices. This only strengthens the obstruction to coverage. -/
def reps : List H := [(1,0),(1,1),(1,2),(0,1)]
def allH : List H := [(0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(2,0),(2,1),(2,2)]
def pool : List V := reps.flatMap fun u => allH.map fun v => (u,v)

set_option synthInstance.maxSize 512 in
theorem sign_reps (u : H) :
    (u ∈ reps → opp u ∉ reps ∧ u ≠ zero) ∧
    (u ≠ zero → u ∈ reps ∨ opp u ∈ reps) := by
  rcases u with ⟨x,y⟩
  revert x y
  decide +kernel

theorem pool_count : pool.Nodup ∧ pool.length = 36 := by decide +kernel

theorem pool_sign (z : V) (hz : z ∈ pool) : z.1 ∈ reps := by
  obtain ⟨u,hu,h⟩ := List.mem_flatMap.mp hz
  obtain ⟨v,_,rfl⟩ := List.mem_map.mp h
  exact hu

def canonical (z : V) : V := if z.1 ∈ reps then z else conjugate z

def seen (p : V × V) : List V := reps.map fun u => canonical (combine p u)
def reaches (p : V × V) (z : V) : Prop := ∃ u, combine p u = z

theorem conjugate_twice (z : V) : conjugate (conjugate z) = z := by
  rcases z with ⟨⟨x,y⟩,⟨a,b⟩⟩
  revert x y a b
  decide +kernel

theorem opposite_label (p : V × V) (u : H) :
    combine p (opp u) = conjugate (combine p u) := by
  have h : ∀ x y a b : F, (0-x)*a + (0-y)*b = 0-(x*a+y*b) := by decide +kernel
  simp only [combine, conjugate, opp, h]

theorem zero_label (p : V × V) : combine p zero = (zero,zero) := by
  have h : ∀ a b : F, 0*a + 0*b = 0 := by decide +kernel
  simp only [combine, zero, h]

theorem seen_of_reached (p : V × V) (z : V) (hz : z.1 ∈ reps)
    (h : reaches p z ∨ reaches p (conjugate z)) : z ∈ seen p := by
  have alternate (u : H) (hu : combine p u = conjugate z) : combine p (opp u) = z := by
    rw [opposite_label, hu, conjugate_twice]
  have ez : reaches p z := by
    rcases h with h | ⟨u,hu⟩
    · exact h
    · exact ⟨opp u, alternate u hu⟩
  obtain ⟨u, hu⟩ := ez
  have nz : u ≠ zero := by
    intro h₀
    rw [h₀,zero_label] at hu
    exact ((sign_reps z.1).1 hz).2 (congrArg Prod.fst hu.symm)
  apply List.mem_map.mpr
  rcases (sign_reps u).2 nz with hr | hr
  · exact ⟨u,hr,by rw [hu]; exact ite_eq_left hz⟩
  · refine ⟨opp u,hr,?_⟩
    rw [opposite_label, hu]
    have hn : (conjugate z).1 ∉ reps := ((sign_reps z.1).1 hz).1
    rw [canonical, ite_eq_right hn, conjugate_twice]

theorem budget (ps : List (V × V)) : (ps.flatMap seen).length = 4 * ps.length := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    have h : (seen p).length = 4 := rfl
    rw [List.flatMap_cons,List.length_append,h,ih,List.length_cons]
    omega

/-- Every list of eight probes in addition to position misses at least
    four distinct pairs. The list of representatives is an explicit filter. -/
def hidden (ps : List (V × V)) : List V :=
  pool.filter fun z => decide (z ∉ ps.flatMap seen)

theorem at_least_four (ps : List (V × V)) (h : ps.length ≤ 8) :
    (hidden ps).Nodup ∧ 4 ≤ (hidden ps).length := by
  have cov : pool ⊆ ps.flatMap seen ++ hidden ps := by
    intro z hz
    apply List.mem_append.mpr
    by_cases hs : z ∈ ps.flatMap seen
    · exact Or.inl hs
    · exact Or.inr (List.mem_filter.mpr ⟨hz, decide_eq_true hs⟩)
  have le := pool_count.1.length_le_of_subset cov
  rw [pool_count.2,List.length_append,budget] at le
  exact ⟨pool_count.1.sublist List.filter_sublist, by omega⟩

theorem missed (ps : List (V × V)) (z : V) (hz : z ∈ hidden ps) :
    conjugate z ∉ hidden ps ∧ ¬ member none z ∧ ¬ member none (conjugate z) ∧
    ∀ p ∈ ps, ¬ reaches p z ∧ ¬ reaches p (conjugate z) := by
  obtain ⟨hh,hm⟩ := List.mem_filter.mp hz
  have hr := pool_sign z hh
  have ⟨ha,hb⟩ := (sign_reps z.1).1 hr
  refine ⟨fun h => ha (pool_sign _ (List.mem_filter.mp h).1), ?_, ?_, ?_⟩
  · rintro ⟨u,eu⟩
    exact hb (congrArg Prod.fst eu.symm)
  · rintro ⟨u,eu⟩
    have h : opp z.1 = zero := congrArg Prod.fst eu.symm
    have ho : ∀ a b : F, opp (a,b) = zero → (a,b) = zero := by decide +kernel
    exact hb (ho _ _ h)
  · intro p hp
    have notSeen : z ∉ seen p := fun h =>
      of_decide_eq_true hm (List.mem_flatMap.mpr ⟨p,hp,h⟩)
    exact ⟨fun h => notSeen (seen_of_reached p z hr (.inl h)),
           fun h => notSeen (seen_of_reached p z hr (.inr h))⟩

def unread (ps : List (V × V)) (z : V) : Prop :=
  ¬ member none z ∧ ∀ p ∈ ps, ¬ reaches p z

theorem two_missing_pairs (ps : List (V × V)) (h : ps.length ≤ 8) :
    ∃ z y : V, z ≠ y ∧ conjugate z ≠ y ∧ z ≠ conjugate z ∧ y ≠ conjugate y ∧
      unread ps z ∧ unread ps (conjugate z) ∧ unread ps y ∧ unread ps (conjugate y) := by
  have ⟨nd,le⟩ := at_least_four ps h
  have firstTwo : ∃ z y, z ∈ hidden ps ∧ y ∈ hidden ps ∧ z ≠ y := by
    generalize hidden ps = l at nd le ⊢
    match l with
    | [] => contradiction
    | [z] => contradiction
    | z :: y :: _ =>
      exact ⟨z,y,.head _,.tail _ (.head _),fun eq =>
        (List.nodup_cons.mp nd).1 (eq.symm ▸ List.Mem.head _)⟩
  obtain ⟨z,y,hz,hy,ne⟩ := firstTwo
  have ⟨nz,az,bz,cz⟩ := missed ps z hz
  have ⟨ny,ay,by',cy⟩ := missed ps y hy
  exact ⟨z,y,ne,fun e => nz (e.symm ▸ hy),fun e => nz (e ▸ hz),fun e => ny (e ▸ hy),
         ⟨az,fun p hp => (cz p hp).1⟩,⟨bz,fun p hp => (cz p hp).2⟩,
         ⟨ay,fun p hp => (cy p hp).1⟩,⟨by',fun p hp => (cy p hp).2⟩⟩

/- B17. Arithmetic in integer coordinates a + bω with ω² = −1 − ω.
   Exactness here is level relative to 1, before localization. -/
abbrev Eis := Int × Int

def mul (z w : Eis) : Eis :=
  (z.1 * w.1 - z.2 * w.2, z.1 * w.2 + z.2 * w.1 - z.2 * w.2)

def level (k : Nat) (z : Eis) : Prop :=
  ∃ a b : Int, z = (1 + 2^k * a, 2^k * b) ∧ (a % 2 = 1 ∨ b % 2 = 1)

def congruent (k : Nat) (z : Eis) : Prop :=
  (2:Int)^k ∣ z.1 - 1 ∧ (2:Int)^k ∣ z.2

theorem level_exact (k : Nat) (z : Eis) (h : level k z) :
    congruent k z ∧ ¬ congruent (k+1) z := by
  obtain ⟨a,b,rfl,ho⟩ := h
  have nz : (2:Int)^k ≠ 0 := Int.pow_ne_zero (by decide)
  simp only [congruent,show 1 + (2:Int)^k * a - 1 = 2^k * a by omega,Int.pow_succ]
  refine ⟨⟨⟨a,rfl⟩,⟨b,rfl⟩⟩,?_⟩
  rintro ⟨⟨x,hx⟩,⟨y,hy⟩⟩
  rw [Int.mul_assoc] at hx hy
  have ha := congrArg (fun n => n / (2:Int)^k) hx
  have hb := congrArg (fun n => n / (2:Int)^k) hy
  simp only [Int.mul_ediv_cancel_left _ nz] at ha hb
  omega

theorem square_step (k : Nat) (z : Eis) (h : level (k+2) z) :
    level (k+2+1) (mul z z) := by
  obtain ⟨a,b,rfl,ho⟩ := h
  let d := (2:Int)^k
  refine ⟨a + 2*(d*(a*a-b*b)), b + 2*(d*(a*b+b*a-b*b)),?_,by omega⟩
  apply Prod.ext <;> simp only [mul,d,Int.pow_succ] <;> grind

def squares : Nat → Eis → Eis
  | 0, z => z
  | j+1, z => mul (squares j z) (squares j z)

theorem successive_squares (j k : Nat) (z : Eis) (h : level (k+2) z) :
    level (k+2+j) (squares j z) := by
  induction j with
  | zero => exact h
  | succ j ih =>
    rw [Nat.add_assoc, Nat.add_comm 2 j, ← Nat.add_assoc] at ih
    have step := square_step (k+j) (squares j z) ih
    rw [show k+2+(j+1) = k+j+2+1 by omega]
    exact step

def power (z : Eis) : Nat → Eis
  | 0 => (1,0)
  | n + 1 => mul (power z n) z

/-- Expansion to first order, retaining an explicit multiple of twice the scale. -/
theorem first_order (k n : Nat) (a b : Int) :
    ∃ i j : Int, power (1 + 2^(k+1) * a, 2^(k+1) * b) n =
      (1 + 2^(k+1) * (n * a + 2*i), 2^(k+1) * (n * b + 2*j)) := by
  induction n with
  | zero =>
    exact ⟨0,0,by simp [power]⟩
  | succ n ih =>
    obtain ⟨i,j,eq⟩ := ih
    let x := n * a + 2*i
    let y := n * b + 2*j
    refine ⟨i + 2^k * (x*a - y*b), j + 2^k * (x*b + y*a - y*b), ?_⟩
    rw [power, eq]
    apply Prod.ext <;> simp only [mul, x, y, Int.pow_succ, Int.natCast_add,
      Int.natCast_one] <;> grind

theorem odd_power (k n : Nat) (z : Eis) (h : level (k+1) z) :
    level (k+1) (power z (2*n+1)) := by
  obtain ⟨a,b,rfl,ho⟩ := h
  obtain ⟨i,j,eq⟩ := first_order k (2*n+1) a b
  refine ⟨_,_,eq,?_⟩
  have keep (x y : Int) (hx : x % 2 = 1) :
      ((↑(2*n+1:Nat) : Int) * x + 2*y) % 2 = 1 := by
    rw [show (↑(2*n+1:Nat) : Int) * x = 2*(n*x) + x by grind]
    omega
  exact ho.imp (keep a i) (keep b j)

/-- Every positive power of a nonunit is even. -/
theorem even_power (n : Nat) (a b : Int) :
    ∃ i j : Int, power (2*a,2*b) (n+1) = (2*i,2*j) := by
  rw [power]
  generalize power (2*a,2*b) n = w
  refine ⟨w.1*a - w.2*b, w.1*b + w.2*a - w.2*b, ?_⟩
  apply Prod.ext <;> simp only [mul] <;> grind

/-- A nonzero nonunit with an odd component after extracting 2^(k+1)
    has the same finite ceiling for every subdivision m=n+2. -/
theorem nonunit_ceiling (k n : Nat) (a b : Int) (h : a % 2 = 1 ∨ b % 2 = 1) :
    let z : Eis := (2^(k+1)*a, 2^(k+1)*b)
    let w := power z (n+2)
    level (k+1) (1 + (w.1 - z.1), w.2 - z.2) := by
  obtain ⟨i,j,eq⟩ := even_power n (2^k*a) (2^k*b)
  have fix (x : Int) : 2*(2^k*x) = 2^(k+1)*x := by rw [Int.pow_succ]; grind
  rw [fix a,fix b] at eq
  dsimp only
  rw [power,eq]
  refine ⟨2*(i*a-j*b)-a, 2*(i*b+j*a-j*b)-b,?_,by omega⟩
  apply Prod.ext <;> simp only [mul] <;> grind

theorem power_add (z : Eis) (m n : Nat) :
    power z (m+n) = mul (power z m) (power z n) := by
  induction n with
  | zero => simp [power,mul]
  | succ n ih =>
    rw [← Nat.add_assoc,power,ih]
    simp only [power]
    apply Prod.ext <;> simp only [mul] <;> grind

theorem power_mul (z : Eis) (m n : Nat) :
    power z (m*n) = power (power z m) n := by
  induction n with
  | zero => simp [power]
  | succ n ih => rw [Nat.mul_succ,power_add,ih]; rfl

theorem dyadic_power (z : Eis) (j : Nat) : power z (2^j) = squares j z := by
  induction j with
  | zero => simp [power,squares,mul]
  | succ j ih =>
    rw [Nat.pow_succ,Nat.mul_two,power_add,ih,squares]

/-- Exact lifting for every positive exponent at a unit of finite level ≥ 2. -/
theorem dyadic_odd_lift (z : Eis) (k j n : Nat) (h : level (k+2) z) :
    let w := power z (2^j * (2*n+1))
    congruent (k+2+j) w ∧ ¬ congruent (k+2+j+1) w := by
  apply level_exact
  rw [power_mul,dyadic_power]
  have hs := successive_squares j k z h
  rw [show k+2+j = (k+1+j)+1 by omega] at hs ⊢
  exact odd_power (k+1+j) n _ hs

def residue (z : Eis) : Eis := (z.1 % 2,z.2 % 2)

theorem residue_mul (z w : Eis) :
    residue (mul z w) = residue (mul (residue z) (residue w)) := by
  have h (a b : Int) : a*b % 2 = (a%2)*(b%2) % 2 := Int.mul_emod a b 2
  apply Prod.ext <;> simp only [residue,mul]
  · rw [Int.sub_emod, Int.sub_emod (_%2*_) (_%2*_), h z.1 w.1, h z.2 w.2]
  · rw [Int.sub_emod, Int.sub_emod (_%2*_+_) (_%2*_), Int.add_emod,
        Int.add_emod (_%2*_) (_%2*_), h z.1 w.2, h z.2 w.1, h z.2 w.2]

def cycle (r : Eis) (j : Nat) : Eis :=
  if r = (1,0) ∨ j = 0 then (1,0) else if j = 1 then r else (1-r.1,1)

theorem residue_cases (z : Eis) (hz : residue z ≠ (0,0)) :
    residue z = (1,0) ∨ residue z = (0,1) ∨ residue z = (1,1) := by
  have first : z.1%2 = 0 ∨ z.1%2 = 1 := by omega
  have second : z.2%2 = 0 ∨ z.2%2 = 1 := by omega
  unfold residue at hz ⊢
  rcases first with a|a <;> rcases second with b|b <;> rw [a,b] at hz ⊢
  · exact False.elim (hz rfl)
  all_goals decide +kernel

theorem residue_power (z : Eis) (hz : residue z ≠ (0,0)) (n : Nat) :
    residue (power z n) = cycle (residue z) (n%3) := by
  induction n with
  | zero => simp [power,residue,cycle]
  | succ n ih =>
    rw [power,residue_mul,ih,← Nat.mod_add_mod]
    have casesN : n%3 = 0 ∨ n%3 = 1 ∨ n%3 = 2 := by omega
    rcases residue_cases z hz with h|h|h <;> rcases casesN with e|e|e <;>
      rw [h,e] <;> decide +kernel

theorem residue_order (z : Eis) (hz : residue z ≠ (0,0)) (n : Nat) :
    residue (power z n) = (1,0) ↔ residue z = (1,0) ∨ 3 ∣ n := by
  rw [residue_power z hz, Nat.dvd_iff_mod_eq_zero]
  have casesN : n%3 = 0 ∨ n%3 = 1 ∨ n%3 = 2 := by omega
  rcases residue_cases z hz with h|h|h <;> rcases casesN with e|e|e <;>
    rw [h,e] <;> decide +kernel

def sixth (z : Eis) : Eis :=
  let cube := mul (mul z z) z
  mul cube cube

theorem offset_numerators :
    sixth (1,2) = (-27,0) ∧ sixth (5,0) = (15625,0) ∧ sixth (1,0) = (1,0) := by
  decide +kernel

theorem offset_denominator (q : Int) (hq : q % 32 = 1) :
    (4 ∣ -27 - q^6 ∧ ¬ 8 ∣ -27 - q^6) ∧
    (8 ∣ 15625 - q^6 ∧ ¬ 16 ∣ 15625 - q^6) ∧ 32 ∣ 1 - q^6 := by
  have stable (n : Nat) : q^n % 32 = 1 := by
    induction n with
    | zero => simp
    | succ n ih => rw [Int.pow_succ, Int.mul_emod, ih, hq]; decide +kernel
  have h := stable 6
  omega

end ATF.Round7C.Probes
