import Std
open Lean.Grind Fin.NatCast
namespace ATF.Round7C.Precision

/- Cost pair construction for B03. Write r = n + 2. A reference state
   contains x₁ and a tail of length n + 1. A lifted state replaces x₁
   by two coordinates z,w. All tables use the parameter q = p^a. -/
structure Device (R X : Type) where
  prep : X
  step : X → X
  join : X → X → X
  read : X → R

inductive Tree where
  | leaf
  | step (t : Tree)
  | join (t u : Tree)

variable {R S X Y : Type}

def eval (d : Device R X) : Tree → X
  | .leaf => d.prep
  | .step t => d.step (eval d t)
  | .join t u => d.join (eval d t) (eval d u)

structure Transfer (d : Device R X) (e : Device S Y) (ρ : R → S) (f : X → Y) : Prop where
  prep : f d.prep = e.prep
  step : ∀ x, f (d.step x) = e.step (f x)
  join : ∀ x y, f (d.join x y) = e.join (f x) (f y)
  read : ∀ x, ρ (d.read x) = e.read (f x)

theorem all_trees {d : Device R X} {e : Device S Y} {ρ : R → S} {f : X → Y}
    (h : Transfer d e ρ f) (t : Tree) :
    f (eval d t) = eval e t ∧ ρ (d.read (eval d t)) = e.read (eval e t) := by
  have ht : f (eval d t) = eval e t := by
    induction t with
    | leaf => exact h.prep
    | step t ih => rw [eval, eval, h.step, ih]
    | join t u ih ik => rw [eval, eval, h.join, ih, ik]
  exact ⟨ht, by rw [h.read, ht]⟩

abbrev Tail (R : Type) (n : Nat) := Fin (n+1) → R
structure Base (R : Type) (n : Nat) where
  head : R
  tail : Tail R n
structure Lift (R : Type) (n : Nat) where
  z : R
  w : R
  tail : Tail R n

variable {n : Nat}

def shift (x : R) (xs : Tail R n) : Tail R n :=
  Fin.cases x (fun i => xs i.castSucc)

section
variable [CommRing R]

def base (n : Nat) (p q : R) : Device R (Base R n) where
  prep := ⟨1, fun _ => 0⟩
  step x := ⟨p * x.tail (Fin.last n), shift x.head x.tail⟩
  join x y := ⟨x.head * y.head, fun _ => 0⟩
  read x := q * x.head

def decode (p : R) (x : Lift R n) : Base R n := ⟨x.z + p*x.w, x.tail⟩

def high (n : Nat) (p q : R) : Device R (Lift R n) where
  prep := ⟨1, 0, fun _ => 0⟩
  step x := ⟨0, x.tail (Fin.last n), shift (x.z + p*x.w) x.tail⟩
  join x y := ⟨x.z*y.z, x.z*y.w + x.w*y.z + p*x.w*y.w, fun _ => 0⟩
  read x := q*x.z + q*p*x.w

def low (q : R) : Device R R where
  prep := 1
  step _ := 0
  join x y := x*y
  read x := q*x

theorem decode_high (n : Nat) (p q : R) :
    Transfer (high n p q) (base n p q) id (decode p) := by
  constructor
  · change Base.mk (1 + p*0) _ = Base.mk 1 _
    congr 1
    grind
  · intro x
    simp only [decode, high, base, Base.mk.injEq]
    exact ⟨by grind, trivial⟩
  · intro x y
    simp only [decode, high, base, Base.mk.injEq]
    exact ⟨by grind, trivial⟩
  · intro x
    change q*x.z + q*p*x.w = q*(x.z + p*x.w)
    grind

theorem project_low (n : Nat) (p q : R) (vanish : q*p = 0) :
    Transfer (high n p q) (low q) id Lift.z ∧
      (∀ y : R, ∃ x : Lift R n, x.z = y) := by
  refine ⟨⟨rfl, fun _ => rfl, fun _ _ => rfl, ?_⟩, fun y => ⟨⟨y,0,fun _ => 0⟩,rfl⟩⟩
  intro x
  change q*x.z + q*p*x.w = q*x.z
  rw [vanish, Semiring.zero_mul, Semiring.add_zero]
end


section
variable {H L : Nat} [NeZero H] [NeZero L]

def red (L : Nat) [NeZero L] (x : Fin H) : Fin L := Fin.ofNat L x.val

theorem red_cast (h : L ∣ H) (a : Nat) :
    red L (a : Fin H) = (a : Fin L) := by
  apply Fin.ext
  change ((a : Fin H).val % L) = (a : Fin L).val
  rw [Fin.val_natCast, Fin.val_natCast, Nat.mod_mod_of_dvd _ h]

omit [NeZero H] in
theorem red_add (h : L ∣ H) (x y : Fin H) :
    red L (x+y) = red L x + red L y := by
  apply Fin.ext
  rw [Fin.val_add]
  change (x+y).val % L = (x.val % L + y.val % L) % L
  rw [Fin.val_add, Nat.mod_mod_of_dvd _ h, Nat.add_mod]

omit [NeZero H] in
theorem red_mul (h : L ∣ H) (x y : Fin H) :
    red L (x*y) = red L x * red L y := by
  apply Fin.ext
  rw [Fin.val_mul]
  change (x*y).val % L = (x.val % L * (y.val % L)) % L
  rw [Fin.val_mul, Nat.mod_mod_of_dvd _ h, Nat.mul_mod]

theorem red_onto (h : L ∣ H) (y : Fin L) : ∃ x : Fin H, red L x = y := by
  refine ⟨(y.val : Fin H), ?_⟩
  rw [red_cast h]
  exact Fin.ext ((Fin.val_natCast L y.val).trans (Nat.mod_eq_of_lt y.isLt))

def redBase (L : Nat) [NeZero L] (x : Base (Fin H) n) : Base (Fin L) n :=
  ⟨red L x.head, fun i => red L (x.tail i)⟩

theorem base_to_base (n p q : Nat) (h : L ∣ H) :
    Transfer (base n (p : Fin H) q) (base n (p : Fin L) q) (red L) (redBase L) ∧
      (∀ y : Base (Fin L) n, ∃ x : Base (Fin H) n, redBase L x = y) := by
  have h₀ : red L (0 : Fin H) = 0 := red_cast h 0
  have h₁ : red L (1 : Fin H) = 1 := red_cast h 1
  constructor
  · constructor
    · simp only [redBase, base, h₀, h₁]
    · intro x
      simp only [redBase, base, red_mul h, red_cast h, Base.mk.injEq, true_and]
      funext i
      cases i using Fin.cases <;> rfl
    · intro x y
      simp only [redBase, base, red_mul h, h₀]
    · intro x
      simp only [redBase, base, red_mul h, red_cast h]
  · intro y
    obtain ⟨z, hz⟩ := red_onto h y.head
    refine ⟨⟨z, fun i => ((y.tail i).val : Fin H)⟩, ?_⟩
    simp only [redBase, hz, red_cast h]
    congr 1
    funext i
    exact Fin.ext ((Fin.val_natCast L _).trans (Nat.mod_eq_of_lt (y.tail i).isLt))

theorem high_to_low (n p q : Nat) (h : L ∣ H) (killed : L ∣ q*p) :
    Transfer (high n (p : Fin H) q) (low (q : Fin L)) (red L) (fun x => red L x.z) ∧
      (∀ y : Fin L, ∃ x : Lift (Fin H) n, red L x.z = y) := by
  have h₀ : red L (0 : Fin H) = 0 := red_cast h 0
  have h₁ : red L (1 : Fin H) = 1 := red_cast h 1
  have vanish : (q : Fin L)*p = 0 := by
    apply Fin.ext
    rw [Fin.val_mul, Fin.val_natCast, Fin.val_natCast, ← Nat.mul_mod, Nat.mod_eq_zero_of_dvd killed]
    rfl
  refine ⟨⟨h₁, fun _ => h₀, fun _ _ => red_mul h _ _, ?_⟩, ?_⟩
  · intro x
    simp only [high, low, red_add h, red_mul h, red_cast h, vanish,
      Semiring.zero_mul, Semiring.add_zero]
  · intro y
    obtain ⟨z, hz⟩ := red_onto h y
    exact ⟨⟨z,0,fun _ => 0⟩,hz⟩
end

/- The unary control has scalar preparation q, transition 0 and readout
   the identity. Its entire image lies in qR, which misses 1 if p > 1,
   p divides both q and L. These hypotheses hold for L=p^(a+1), q=p^a,
   a ≥ 1. -/
section
variable {H L : Nat} [NeZero H] [NeZero L]

def unaryMap (L : Nat) [NeZero L] (q : Nat) (x : Base (Fin H) n) : Fin L :=
  (q : Fin L) * red L x.head

theorem unary_control (n p q : Nat) (h : L ∣ H) (killed : L ∣ q*p)
    (hp : 1 < p) (dp : p ∣ L) (dq : p ∣ q) :
    let d := base n (p : Fin H) q
    let f := fun x : Base (Fin H) n => unaryMap L q x
    f d.prep = q ∧ (∀ x, f (d.step x) = 0) ∧
    (∀ x, red L (d.read x) = f x) ∧ (∀ x, f x ≠ 1) := by
  have h₁ : red L (1 : Fin H) = 1 := red_cast h 1
  have vanish : (q : Fin L)*p = 0 := by
    apply Fin.ext
    rw [Fin.val_mul, Fin.val_natCast, Fin.val_natCast, ← Nat.mul_mod, Nat.mod_eq_zero_of_dvd killed]
    rfl
  refine ⟨?_, ?_, ?_, ?_⟩
  · simp only [unaryMap, base, h₁, Semiring.mul_one]
  · intro x
    simp only [unaryMap, base, red_mul h, red_cast h, ← Semiring.mul_assoc,
      vanish, Semiring.zero_mul]
  · intro x
    simp only [unaryMap, base, red_mul h, red_cast h]
  · intro x eq
    have modp := congrArg (fun a : Fin L => a.val % p) eq
    change ((q : Fin L) * red L x.head).val % p = (1 : Fin L).val % p at modp
    rw [Fin.val_mul, Fin.val_natCast, Nat.mod_mod_of_dvd _ dp, Nat.mul_mod,
      Nat.mod_mod_of_dvd _ dp, Nat.mod_eq_zero_of_dvd dq, Nat.zero_mul, Nat.zero_mod,
      Fin.val_OfNat_ofNat, Nat.mod_mod_of_dvd _ dp, Nat.mod_eq_of_lt hp] at modp
    contradiction
end

/- A single comb with k leaves suffices for the primitive-preparation
   argument. Only the two scalar laws for the binary map and homogeneity of
   the readout are required. -/
def comb : Nat → Tree
  | 0 => .leaf
  | m + 1 => .join (comb m) .leaf

theorem primitive [CommRing R] (d : Device R X) (act : R → X → X)
    (left : ∀ c x y, d.join (act c x) y = act c (d.join x y))
    (right : ∀ c x y, d.join x (act c y) = act c (d.join x y))
    (assoc : ∀ a b x, act a (act b x) = act (a*b) x)
    (read : ∀ c x, d.read (act c x) = c * d.read x)
    (p : R) (a : Nat) (killed : p^(a+1) = 0)
    (visible : d.read (eval d (comb a)) ≠ 0) :
    ¬ ∃ x, d.prep = act p x := by
  rintro ⟨x, hx⟩
  have power (m : Nat) : ∃ y, eval d (comb m) = act (p^(m+1)) y := by
    induction m with
    | zero =>
      refine ⟨x, ?_⟩
      rw [comb, eval, hx, Semiring.pow_succ, Semiring.pow_zero, Semiring.one_mul]
    | succ m ih =>
      obtain ⟨y, hy⟩ := ih
      exact ⟨d.join y x, by
        rw [comb, eval, hy, eval, hx, left, right, assoc, Semiring.pow_succ p (m+1)]⟩
  obtain ⟨y, hy⟩ := power a
  apply visible
  rw [hy, read, killed, Semiring.zero_mul]

/- Use the indicated representatives for the first 2r observations. A
   recurrence in the residue ring means divisibility for those integer
   representatives, irrespective of the chosen coefficient lifts. -/
def pulse (r a : Nat) (p : Int) (j : Nat) : Int :=
  if j = 0 then p^a else if j = r then p^(a+1) else 0

theorem one_term (f : Nat → Int) (s : List Nat) (nodup : s.Nodup)
    (i : Nat) (hi : i ∈ s) (hz : ∀ j ∈ s, j ≠ i → f j = 0) :
    (s.map f).sum = f i := by
  have zeros (t : List Nat) (h : ∀ j ∈ t, f j = 0) : (t.map f).sum = 0 := by
    induction t with
    | nil => rfl
    | cons x t ih =>
      exact (List.sum_cons (a := f x) (l := t.map f)).trans (by
        rw [h x (by simp), ih (fun j hj => h j (by simp [hj])), Int.zero_add])
  induction s with
  | nil => contradiction
  | cons x s ih =>
    rw [List.nodup_cons] at nodup
    rw [List.map_cons, List.sum_cons]
    by_cases hx : x = i
    · subst x
      rw [zeros s (fun j hj => hz j (by simp [hj])
        (fun eq => nodup.left (eq ▸ hj))), Int.add_zero]
    · have hin : i ∈ s := (List.mem_cons.mp hi).resolve_left (Ne.symm hx)
      rw [hz x (by simp) hx, Int.zero_add, ih nodup.right hin (fun j hj => hz j (by simp [hj]))]

theorem coefficient_constraints (r a : Nat) (p : Int) (hr : 2 ≤ r) (hp : p ≠ 0)
    (c : Nat → Int)
    (recurrence : ∀ j < r, p^(a+2) ∣ pulse r a p (j+r) +
      ((List.range r).map (fun i => c i * pulse r a p (j+i))).sum) :
    p^2 ∣ c 0 + p ∧ (∀ i, 0 < i → i < r → p ∣ c i) := by
  constructor
  · have h := recurrence 0 (by omega)
    rw [one_term _ _ List.nodup_range 0 (List.mem_range.mpr (by omega))] at h
    · simp only [Nat.zero_add, pulse, ite_eq_left, ite_eq_right (show r ≠ 0 by omega)] at h
      apply Int.dvd_of_mul_dvd_mul_left (Int.pow_ne_zero (m := a) hp)
      rw [← Int.pow_add, Int.mul_add, Int.mul_comm (p^a), ← Int.pow_succ, Int.add_comm]
      exact h
    · intro j hj hne
      have := List.mem_range.mp hj
      simp [pulse, hne, show j ≠ r by omega]
  · intro i hi ir
    have h := recurrence (r-i) (by omega)
    rw [one_term _ _ List.nodup_range i (List.mem_range.mpr ir)] at h
    · simp only [pulse, ite_eq_right (show r-i+r ≠ 0 by omega), ite_eq_right (show r-i+r ≠ r by omega),
        ite_eq_right (show r-i+i ≠ 0 by omega), ite_eq_left (show r-i+i = r by omega), Int.zero_add] at h
      apply Int.dvd_of_mul_dvd_mul_left (Int.pow_ne_zero (m := a+1) hp)
      rw [← Int.pow_succ, Int.mul_comm]
      exact h
    · intro j _ hne
      simp [pulse, show r-i ≠ 0 by omega, show r-i+j ≠ r by omega]

/- Modulo p² let step act by the matrix B on rows, P by p and U by
   the invertible factor of B^r. No choice of a basis for N is needed.
   A row is primitive if it lies outside the image of P. -/
def walk (step : X → X) : Nat → X → X
  | 0, x => x
  | k+1, x => step (walk step k x)

theorem walk_step (step : X → X) (k : Nat) (x : X) :
    walk step k (step x) = walk step (k+1) x := by
  induction k with
  | zero => rfl
  | succ k ih => exact congrArg step ih

theorem stable_chain (N : X → Prop) (step P U : X → X) (z v : X) (m : Nat)
    (stable : ∀ x, N x → N (step x)) (hv : N v) (prim : ¬∃ y, v = P y)
    (factor : ∀ x, walk step (m+1) x = P (U x))
    (kernel : ∀ x, P (U x) = z ↔ ∃ y, x = P y) :
    ∃ w, N (P w) ∧ walk step m (P w) ≠ z ∧ walk step (m+1) (P w) = z := by
  have cross (k : Nat) (last : ∃ y, walk step k v = P y) :
      ∃ x, N x ∧ (¬∃ y, x = P y) ∧ ∃ w, step x = P w := by
    induction k with
    | zero => exact (prim last).elim
    | succ k ih =>
      by_cases b : ∃ y, walk step k v = P y
      · exact ih b
      · have closed (j : Nat) : N (walk step j v) := by
          induction j with
          | zero => exact hv
          | succ j h => exact stable _ h
        exact ⟨walk step k v, closed k, b, last⟩
  obtain ⟨x, hx, px, w, hw⟩ := cross (m+1) ⟨U v, factor v⟩
  refine ⟨w, hw ▸ stable _ hx, ?_, (factor _).trans ((kernel _).mpr ⟨w, rfl⟩)⟩
  rw [← hw, walk_step, factor]
  exact fun h => px ((kernel x).mp h)

-- A length-k combination with coefficients c₀,...,c_{k-1}.
def series {F : Type} (step : X → X) (act : F → X → X) (add : X → X → X) (z : X) :
    Nat → X → (Nat → F) → X
  | 0, _, _ => z
  | k+1, x, c => add (act (c 0) x) (series step act add z k (step x) (fun i => c (i+1)))

theorem chain_injective {F : Type} (step : X → X) (act : F → X → X)
    (add : X → X → X) (z : X)
    (fixz : step z = z) (zero : ∀ c, act c z = z) (right : ∀ x, add x z = x)
    (linear : ∀ x y, step (add x y) = add (step x) (step y))
    (commute : ∀ c x, step (act c x) = act c (step x))
    (cancel : ∀ x y w, add x y = add x w → y = w)
    (m : Nat) (x : X)
    (dead : walk step (m+1) x = z)
    (faithful : ∀ a b, act a (walk step m x) = act b (walk step m x) → a = b)
    (c d : Nat → F)
    (eq : series step act add z (m+1) x c = series step act add z (m+1) x d) :
    ∀ i < m+1, c i = d i := by
  have applyOne (k : Nat) (y : X) (e : Nat → F) :
      step (series step act add z k y e) = series step act add z k (step y) e := by
    induction k generalizing y e with
    | zero => exact fixz
    | succ k ih => rw [series, linear, commute, ih, series]
  have applyMany (t k : Nat) (y : X) (e : Nat → F) :
      walk step t (series step act add z k y e) = series step act add z k (walk step t y) e := by
    induction t with
    | zero => rfl
    | succ t ih => rw [walk, ih, applyOne, walk]
  have zeroSum (t : Nat) (e : Nat → F) : series step act add z t z e = z := by
    induction t generalizing e with
    | zero => rfl
    | succ t ih => rw [series, fixz, zero, ih, right]
  have leading (k : Nat) (y : X) (e : Nat → F) (dk : walk step (k+1) y = z) :
      walk step k (series step act add z (k+1) y e) = act (e 0) (walk step k y) := by
    have h : step (walk step k y) = z := dk
    rw [applyMany, series, h, zeroSum, right]
  induction m generalizing x c d with
  | zero =>
    have same := congrArg (walk step 0) eq
    rw [leading _ _ _ dead, leading _ _ _ dead] at same
    intro i hi
    have : i = 0 := by omega
    exact this ▸ faithful _ _ same
  | succ j ih =>
    have same := congrArg (walk step (j+1)) eq
    rw [leading _ _ _ dead, leading _ _ _ dead] at same
    have eq0 := faithful _ _ same
    intro i hi
    cases i with
    | zero => exact eq0
    | succ i =>
      change add (act (c 0) x) (series step act add z (j+1) (step x) (fun i => c (i+1))) =
        add (act (d 0) x) (series step act add z (j+1) (step x) (fun i => d (i+1))) at eq
      rw [eq0] at eq
      exact ih (step x) (by rw [walk_step, dead]) (by rw [walk_step]; exact faithful)
        (fun i => c (i+1)) (fun i => d (i+1)) (cancel _ _ _ eq) i (by omega)

/- The pairs at actual moduli p^K and p^(a+1). Existence needs no
   primality and is valid even at K=a+1. -/
def OntoTransfer (d : Device R X) (e : Device S Y) (ρ : R → S) (f : X → Y) : Prop :=
  Transfer d e ρ f ∧ ∀ y, ∃ x, f x = y

theorem prime_power_pairs (n p a K : Nat) [NeZero p] (gap : a+1 ≤ K) :
    let H := p^K
    let L := p^(a+1)
    let q := p^a
    let d := base n (p : Fin H) q
    let e := high n (p : Fin H) q
    OntoTransfer d (base n (p : Fin L) q) (red L) (redBase L) ∧
    OntoTransfer e (low (q : Fin L)) (red L) (fun x => red L x.z) ∧
    (∀ t, e.read (eval e t) = d.read (eval d t)) := by
  have h := Nat.pow_dvd_pow p gap
  have hq : p^(a+1) ∣ p^a*p := by rw [Nat.pow_succ]; exact Nat.dvd_refl _
  exact ⟨base_to_base n p (p^a) h, high_to_low n p (p^a) h hq,
    fun t => (all_trees (decode_high n (p : Fin (p^K)) (p^a : Nat)) t).2⟩

theorem primitive_at_precision (p a : Nat) [NeZero p] (hp : 1 < p)
    (d : Device (Fin (p^(a+1))) X) (act : Fin (p^(a+1)) → X → X)
    (left : ∀ c x y, d.join (act c x) y = act c (d.join x y))
    (right : ∀ c x y, d.join x (act c y) = act c (d.join x y))
    (assoc : ∀ u v x, act u (act v x) = act (u*v) x)
    (read : ∀ c x, d.read (act c x) = c * d.read x)
    (correct : d.read (eval d (comb a)) = (p^a : Nat)) :
    ¬ ∃ x, d.prep = act p x := by
  apply primitive d act left right assoc read p a
  · apply Fin.ext
    rw [Fin.val_pow, Fin.val_natCast, ← Nat.pow_mod, Nat.mod_self]
    rfl
  · rw [correct]
    intro h
    have eq := congrArg Fin.val h
    rw [Fin.val_natCast, Nat.mod_eq_of_lt (Nat.pow_lt_pow_right hp (Nat.lt_succ_self a))] at eq
    exact (NeZero.ne (p^a)) eq

end ATF.Round7C.Precision
