import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/- The parity test in B12. We do not assume a projective incidence matrix inverse.
   The three shifts along a direction preserve or erase a ternary support. -/
namespace ATF.Round7C.Fibers

variable {L H I : Type} [AddCommGroup L] [AddCommGroup H] [Fintype H]

def bit (a : ZMod 3) : ZMod 2 := if a = 0 then 0 else 1

theorem three_shifts (a b : ZMod 3) :
    bit a + bit (a + b) + bit (a - b) = if b = 0 then bit a else 0 := by
  revert a b
  decide +kernel

/-- A single translation direction removes all the forms nonzero on it. -/
theorem erase (f : I → L →+ ZMod 3) (s : Finset I)
    (zero : ∀ x, ∑ i ∈ s, bit (f i x) = 0) (v x : L) :
    ∑ i ∈ s with f i v = 0, bit (f i x) = 0 := by
  rw [Finset.sum_filter]
  simp_rw [← three_shifts, ← map_add, ← map_sub]
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, zero, zero, zero, add_zero, add_zero]

/-- Separation is stated directly on the kernels of the projective representatives. -/
theorem independence (f : I → L →+ ZMod 3) (s : Finset I) (i : I)
    (hi : i ∈ s) (live : ∃ x, f i x ≠ 0)
    (sep : ∀ j ∈ s, j ≠ i → ∃ v, f i v = 0 ∧ f j v ≠ 0)
    (zero : ∀ x, ∑ j ∈ s, bit (f j x) = 0) : False := by
  classical
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    by_cases many : ∃ j ∈ s, j ≠ i
    · obtain ⟨j, hj, hji⟩ := many
      obtain ⟨v, hiv, hjv⟩ := sep j hj hji
      exact ih (s.filter (fun t => f t v = 0))
        (Finset.filter_ssubset.mpr ⟨j, hj, hjv⟩) (Finset.mem_filter.mpr ⟨hi, hiv⟩)
        (fun t ht => sep t (Finset.mem_filter.mp ht).1) (erase f s zero v)
    · obtain ⟨x, hx⟩ := live
      have h := zero x
      rw [Finset.sum_eq_single_of_mem i hi (fun j hj hji => (many ⟨j,hj,hji⟩).elim)] at h
      simp [bit, hx] at h

/-- On any finite group of shifts, a form varying on that group contributes zero. -/
theorem hidden (k : H →+ L) (f : L →+ ZMod 3) (v : H) (hv : f (k v) ≠ 0) (x : L) :
    ∑ h : H, bit (f (x + k h)) = 0 := by
  let g := fun h => bit (f (x + k h))
  have z : ∀ h, g h + g (h + v) + g (h + -v) = 0 := by
    intro h
    dsimp [g]
    rw [map_add k h v, map_add k h (-v), map_neg, ← add_assoc, ← add_assoc,
        ← sub_eq_add_neg, map_add f (x + k h), map_sub, three_shifts, ite_eq_right hv]
  have tr (a : H) : ∑ h, g (h + a) = ∑ h, g h := Equiv.sum_comp (Equiv.addRight a) g
  have t := Finset.sum_eq_zero (s := Finset.univ) (fun h _ => z h)
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, tr, tr] at t
  have id3 : ∀ b : ZMod 2, b + b + b = b := by decide +kernel
  rw [id3] at t
  exact t

def descends (k : H →+ L) (f : L →+ ZMod 3) : Prop := ∀ v, f (k v) = 0

theorem visible (k : H →+ L) (f : L →+ ZMod 3) (seen : descends k f)
    (odd : (∑ _ : H, (1 : ZMod 2)) = 1) (x : L) :
    ∑ h : H, bit (f (x + k h)) = bit (f x) := by
  simp_rw [map_add, show ∀ v, f (k v) = 0 from seen, add_zero]
  by_cases hx : f x = 0
  · simp [bit, hx]
  · simpa only [bit, ite_eq_right hx] using odd

def digit (k : H →+ L) (f : I → L →+ ZMod 3) (s : Finset I) (x : L) : ZMod 2 :=
  ∑ h : H, ∑ i ∈ s, bit (f i (x + k h))

theorem project (k : H →+ L) (f : I → L →+ ZMod 3) (s : Finset I)
    (odd : (∑ _ : H, (1 : ZMod 2)) = 1) (x : L)
    [DecidablePred (fun i => descends k (f i))] :
    digit k f s x = ∑ i ∈ s with descends k (f i), bit (f i x) := by
  unfold digit
  rw [Finset.sum_comm, Finset.sum_filter]
  refine Finset.sum_congr rfl fun i _ => ?_
  by_cases h : descends k (f i)
  · rw [ite_eq_left h, visible k _ h odd]
  · rw [ite_eq_right h]
    obtain ⟨v,hv⟩ := not_forall.mp h
    exact hidden k _ v hv x

/-- The first digit survives iff a critical direction annihilates the hidden shifts. -/
theorem detection (k : H →+ L) (f : I → L →+ ZMod 3) (s : Finset I)
    (odd : (∑ _ : H, (1 : ZMod 2)) = 1)
    (live : ∀ i ∈ s, ∃ x, f i x ≠ 0)
    (sep : ∀ i ∈ s, ∀ j ∈ s, j ≠ i → ∃ v, f i v = 0 ∧ f j v ≠ 0) :
    (∃ x, digit k f s x ≠ 0) ↔ ∃ i ∈ s, descends k (f i) := by
  classical
  constructor
  · rintro ⟨x,h⟩
    by_contra empty
    rw [project k f s odd] at h
    exact h (Finset.sum_eq_zero fun i hi =>
      (empty ⟨i,(Finset.mem_filter.mp hi).1,(Finset.mem_filter.mp hi).2⟩).elim)
  · rintro ⟨i,hi,seen⟩
    by_contra none
    exact independence f (s.filter (fun j => descends k (f j))) i
      (Finset.mem_filter.mpr ⟨hi,seen⟩) (live i hi)
      (fun j hj => sep i hi j (Finset.mem_filter.mp hj).1) fun x => by
        rw [← project k f s odd]
        exact Classical.byContradiction fun h => none ⟨x,h⟩

/-- Odd baseline factors, an even common modulus and arbitrary integer perturbations.
    The quotient by q is computed before any reduction modulo two. -/
theorem first_product (q : ℤ) (even : (q : ZMod 2) = 0) (a b : I → ℤ)
    (s : Finset I) (units : ∀ i ∈ s, (a i : ZMod 2) = 1) :
    ∃ c : ℤ, (∏ i ∈ s, (a i + q * b i)) = (∏ i ∈ s, a i) + q * c ∧
      (c : ZMod 2) = ∑ i ∈ s, (b i : ZMod 2) := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨0, by simp⟩
  | insert i s hi ih =>
    have rest : ∀ j ∈ s, (a j : ZMod 2) = 1 :=
      fun j hj => units j (Finset.mem_insert_of_mem hj)
    have hp : ((∏ j ∈ s, a j : ℤ) : ZMod 2) = 1 := by
      rw [Int.cast_prod, Finset.prod_congr rfl rest, Finset.prod_const_one]
    obtain ⟨c, hc, red⟩ := ih rest
    refine ⟨b i * (∏ j ∈ s, a j) + a i * c + q * b i * c, ?_, ?_⟩
    · rw [Finset.prod_insert hi, Finset.prod_insert hi, hc]
      ring
    · simp only [Int.cast_add, Int.cast_mul, hp, units i (Finset.mem_insert_self i s), even,
        red, zero_mul, add_zero, one_mul, mul_one, Finset.sum_insert hi]

def coeff (k : H →+ L) (s : Finset I) (a : L → I → ℤ) (x : L) : ℤ :=
  ∑ h : H, ∏ i ∈ s, a (x + k h) i

def update (q : ℤ) (a b : L → I → ℤ) (x : L) (i : I) := a x i + q * b x i

theorem odd_coeff (k : H →+ L) (s : Finset I) (a : L → I → ℤ) (x : L)
    (odd : (∑ _ : H, (1 : ZMod 2)) = 1)
    (units : ∀ y, ∀ i ∈ s, (a y i : ZMod 2) = 1) :
    (coeff k s a x : ZMod 2) = 1 := by
  unfold coeff
  rw [Int.cast_sum, ← odd]
  refine Finset.sum_congr rfl fun h _ => ?_
  rw [Int.cast_prod, Finset.prod_congr rfl (units _), Finset.prod_const_one]

/-- The old and changed cleared coefficients use a common odd denominator.
    The critical set is determined by the parity of the scaled factor changes. -/
theorem first_coefficient (k : H →+ L) (f : I → L →+ ZMod 3)
    [DecidableEq I] (s t : Finset I) (sub : t ⊆ s) (q : ℤ) (even : (q : ZMod 2) = 0)
    (a b : L → I → ℤ) (units : ∀ y, ∀ i ∈ s, (a y i : ZMod 2) = 1)
    (change : ∀ y, ∀ i ∈ s, (b y i : ZMod 2) = if i ∈ t then bit (f i y) else 0)
    (x : L) :
    ∃ c : ℤ, coeff k s (update q a b) x = coeff k s a x + q * c ∧
      (c : ZMod 2) = digit k f t x := by
  have w := fun h : H => first_product q even (a (x+k h)) (b (x+k h)) s (units _)
  choose c eq red using w
  refine ⟨∑ h, c h, ?_, ?_⟩
  · unfold coeff update
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun h _ => eq h
  · unfold digit
    rw [Int.cast_sum]
    refine Finset.sum_congr rfl fun h _ => ?_
    rw [red, Finset.sum_congr rfl (change _), ← Finset.sum_filter,
      Finset.filter_mem_eq_inter, Finset.inter_eq_right.mpr sub]

theorem next_digit (q c : ℤ) (hq : q ≠ 0) :
    (¬q * 2 ∣ q * c) ↔ (c : ZMod 2) ≠ 0 := by
  rw [mul_dvd_mul_iff_left hq, Ne, ZMod.intCast_zmod_eq_zero_iff_dvd]
  simp

def cross (u v : L → ℤ) (x : L) := v x * u 0 - u x * v 0

/-- Raw and normalized detection on every fiber, including the zero fiber. -/
theorem boundary_precision (k : H →+ L) (f : I → L →+ ZMod 3)
    [DecidableEq I] (s t : Finset I) (sub : t ⊆ s) (q : ℤ) (hq : q ≠ 0)
    (even : (q : ZMod 2) = 0) (odd : (∑ _ : H, (1 : ZMod 2)) = 1)
    (a b : L → I → ℤ) (units : ∀ y, ∀ i ∈ s, (a y i : ZMod 2) = 1)
    (change : ∀ y, ∀ i ∈ s, (b y i : ZMod 2) = if i ∈ t then bit (f i y) else 0)
    (live : ∀ i ∈ t, ∃ x, f i x ≠ 0)
    (sep : ∀ i ∈ t, ∀ j ∈ t, j ≠ i → ∃ v, f i v = 0 ∧ f j v ≠ 0) :
    let u := coeff k s a
    let v := coeff k s (update q a b)
    (∀ x, q ∣ v x - u x ∧ q ∣ cross u v x) ∧
    ((∃ x, ¬q * 2 ∣ v x - u x) ↔ ∃ i ∈ t, descends k (f i)) ∧
    ((∃ x, ¬q * 2 ∣ cross u v x) ↔ ∃ i ∈ t, descends k (f i)) := by
  classical
  intro u v
  have base : digit k f t 0 = 0 := by
    rw [project k f t odd]
    simp [bit]
  have step : ∀ x, ∃ c : ℤ, v x = u x + q * c ∧ (c : ZMod 2) = digit k f t x :=
    first_coefficient k f s t sub q even a b units change
  obtain ⟨c₀, e₀, r₀⟩ := step 0
  rw [base] at r₀
  have pair (x : L) :
      (q ∣ v x - u x ∧ q ∣ cross u v x) ∧
      ((¬q * 2 ∣ v x - u x) ↔ digit k f t x ≠ 0) ∧
      ((¬q * 2 ∣ cross u v x) ↔ digit k f t x ≠ 0) := by
    obtain ⟨c, e, r⟩ := step x
    have raw : v x - u x = q * c := by rw [e]; ring
    have norm : cross u v x = q * (c * u 0 - u x * c₀) := by
      unfold cross
      rw [e, e₀]
      ring
    have one : (u 0 : ZMod 2) = 1 := odd_coeff k s a 0 odd units
    rw [raw, norm, next_digit _ _ hq, next_digit _ _ hq, Int.cast_sub,
        Int.cast_mul, Int.cast_mul, one, r₀, r, mul_zero, mul_one, sub_zero]
    exact ⟨⟨dvd_mul_right _ _, dvd_mul_right _ _⟩, Iff.rfl, Iff.rfl⟩
  have h := detection k f t odd live sep
  exact ⟨fun x => (pair x).1, (exists_congr fun x => (pair x).2.1).trans h,
    (exists_congr fun x => (pair x).2.2).trans h⟩

end ATF.Round7C.Fibers
