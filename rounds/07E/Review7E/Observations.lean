import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Duration weights at m = 1,2,3,4. The argument z represents the inverse
   attenuation, so moment numerators use z^3,z^2,z,1. For a law of mass D
   the common denominator is D*z^4. The statements concern moment data. -/
namespace ATF.Round7E.Observations

def moment (a b c d z : ℤ) : ℤ := a*z^3 + b*z^2 + c*z + d

theorem four_atom_identity (z : ℤ) :
    moment 0 393 0 16807 z - moment 1 0 17199 0 z =
      -(z-1)*(z-49)*(z-343) := by
  unfold moment
  ring

theorem disjoint_totals :
    moment 0 393 0 16807 1 = 17200 ∧ moment 1 0 17199 0 1 = 17200 := by
  decide +kernel

theorem disjoint_signals :
    moment 0 393 0 16807 49 = moment 1 0 17199 0 49 ∧
    moment 0 393 0 16807 343 = moment 1 0 17199 0 343 ∧
    moment 0 393 0 16807 2401 ≠ moment 1 0 17199 0 2401 := by
  decide +kernel

/- The perturbation of (1,2,2,2)/7 by t*(-1,393,-17199,16807)/Q. -/
def num (Q t z : ℤ) : ℤ :=
  moment (Q-7*t) (2*Q+2751*t) (2*Q-120393*t) (2*Q+117649*t) z

theorem signed_change (Q t z : ℤ) :
    num Q t z - num Q 0 z = -(7*t)*(z-1)*(z-49)*(z-343) := by
  unfold num moment
  ring

theorem mass (Q t : ℤ) : num Q t 1 = 7*Q := by
  unfold num moment
  ring

theorem positive (Q t : ℤ) (ht : 0 ≤ t) (hq : 120393*t < Q) :
    0 < Q-7*t ∧ 0 < 2*Q+2751*t ∧ 0 < 2*Q-120393*t ∧ 0 < 2*Q+117649*t := by
  omega

theorem equal_data (Q t : ℤ) :
    num Q t 49 = num Q 0 49 ∧ num Q t 343 = num Q 0 343 := by
  constructor
  · apply sub_eq_zero.mp
    rw [signed_change]
    ring
  · apply sub_eq_zero.mp
    rw [signed_change]
    ring

theorem marginal_digit (Q : ℤ) (k : ℕ) :
    (2:ℤ)^k ∣ (Q-7*2^k)-Q ∧ ¬(2:ℤ)^(k+1) ∣ (Q-7*2^k)-Q := by
  rw [show (Q-7*2^k)-Q = 2^k*(-7) by ring]
  constructor
  · exact dvd_mul_right _ _
  · rw [pow_succ, mul_dvd_mul_iff_left (by positivity)]
    decide +kernel

theorem odd_denominator (Q z : ℤ) (hq : Odd Q) (hz : Odd z) :
    Odd (7*Q*z^4) := by
  have h : Odd (7:ℤ) := ⟨3, rfl⟩
  exact (h.mul hq).mul hz.pow

theorem hidden_at_all_precisions (k : ℕ) :
    ∃ Q : ℤ, Odd Q ∧ 120393*2^k < Q ∧
      (∀ m : ℕ, (2:ℤ)^m ∣ num Q (2^k) 49 - num Q 0 49 ∧
                 (2:ℤ)^m ∣ num Q (2^k) 343 - num Q 0 343) ∧
      (2:ℤ)^k ∣ (Q-7*2^k)-Q ∧ ¬(2:ℤ)^(k+1) ∣ (Q-7*2^k)-Q := by
  let Q : ℤ := 2*(120393*2^k)+1
  refine ⟨Q, ⟨120393*2^k, rfl⟩, ?_, ?_, marginal_digit Q k⟩
  · have h : 0 < (2:ℤ)^k := by positivity
    unfold Q
    omega
  · intro m
    obtain ⟨h, g⟩ := equal_data Q (2^k)
    rw [h, g, sub_self, sub_self]
    exact ⟨dvd_zero _, dvd_zero _⟩

theorem signed_digit (Q : ℤ) :
    (2:ℤ)^11 ∣ num Q 1 2401 - num Q (-1) 2401 ∧
    ¬(2:ℤ)^12 ∣ num Q 1 2401 - num Q (-1) 2401 := by
  rw [show num Q 1 2401 - num Q (-1) 2401 =
      -14*(2401-1)*(2401-49)*(2401-343) by unfold num moment; ring]
  decide +kernel

/- Finite probability weights. The observable can be any rational scalar
   on the latent support. For the clock take x i = 1 / 49^(duration i). -/
theorem hold_minus_renew {ι : Type} (s : Finset ι) (w x : ι → ℚ)
    (hw : ∑ i ∈ s, w i = 1) :
    (∑ i ∈ s, w i * x i ^ 2) - (∑ i ∈ s, w i * x i)^2 =
      ∑ i ∈ s, w i * (x i - ∑ j ∈ s, w j * x j)^2 := by
  let m := ∑ i ∈ s, w i * x i
  have he (i : ι) :
      w i * (x i - m)^2 =
        w i * x i ^ 2 - w i * x i * (2*m) + w i * m^2 := by ring
  change _ - m^2 = ∑ i ∈ s, w i * (x i - m)^2
  simp_rw [he]
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.sum_mul,
      ← Finset.sum_mul, hw]
  change _ - m^2 = _ - m * (2*m) + 1*m^2
  ring

theorem hold_ge_renew {ι : Type} (s : Finset ι) (w x : ι → ℚ)
    (hw : ∑ i ∈ s, w i = 1) (hp : ∀ i ∈ s, 0 ≤ w i) :
    (∑ i ∈ s, w i * x i)^2 ≤ ∑ i ∈ s, w i * x i ^ 2 := by
  apply sub_nonneg.mp
  rw [hold_minus_renew s w x hw]
  exact Finset.sum_nonneg (fun i hi => mul_nonneg (hp i hi) (sq_nonneg _))

theorem hold_eq_renew {ι : Type} (s : Finset ι) (w x : ι → ℚ)
    (hw : ∑ i ∈ s, w i = 1) (hp : ∀ i ∈ s, 0 ≤ w i) :
    (∑ i ∈ s, w i * x i ^ 2) = (∑ i ∈ s, w i * x i)^2 ↔
      ∀ i ∈ s, w i ≠ 0 → x i = ∑ j ∈ s, w j * x j := by
  rw [← sub_eq_zero, hold_minus_renew s w x hw]
  rw [Finset.sum_eq_zero_iff_of_nonneg (fun i hi => mul_nonneg (hp i hi) (sq_nonneg _))]
  constructor
  · intro h i hi hpos
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp (h i hi)).resolve_left hpos))
  · intro h i hi
    by_cases hz : w i = 0
    · rw [hz, zero_mul]
    · rw [h i hi hz, sub_self]
      ring

end ATF.Round7E.Observations
