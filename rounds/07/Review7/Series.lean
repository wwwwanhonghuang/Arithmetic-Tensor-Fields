import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Paper V, cleared scalar difference on the paired mode.
A fixed finite truncation permits one odd common denominator. Coefficients below
are the resulting integer numerators. The graph inputs are separate premises. -/
namespace ATF.Review.Series

/-- The first-order scalar difference at z=1/7 has odd numerator after
extracting 16 and clearing 7^13. -/
theorem first : ∃ a : ℤ, 3 - ((7 : ℤ)^10 + 2*7^4) = 16*(2*a+1) := by
  exact ⟨-8827502, by decide⟩

/-- All orders from 2 on lose at least one more digit. -/
theorem tail (m : ℕ) (hm : 0 < m) (u : ℤ) (a : ℕ → ℤ) (n : ℕ) :
    (2 : ℤ)^(m+5) ∣ ∑ j ∈ Finset.range n, (2^m*u)^(j+2)*(16*a j) := by
  apply Finset.dvd_sum
  intro j _
  refine ⟨2^(m-1)*u^2*(2^m*u)^j*a j, ?_⟩
  have h : (2 : ℤ)^m = 2^(m-1)*2 := by
    conv => lhs; rw [show m = m-1+1 by omega, pow_succ]
  rw [pow_add, pow_add, h]
  ring

/-- The cleared numerator of the scalar difference has exact valuation m+4.
Here t=2^m(2u+1), and 16(2b+1) is the first cleared coefficient. -/
theorem exact_digit (m : ℕ) (hm : 0 < m) (u b : ℤ) (a : ℕ → ℤ) (n : ℕ) :
    let t : ℤ := 2^m*(2*u+1)
    let x := t*(16*(2*b+1)) + ∑ j ∈ Finset.range n, t^(j+2)*(16*a j)
    (2 : ℤ)^(m+4) ∣ x ∧ ¬(2 : ℤ)^(m+5) ∣ x := by
  dsimp only
  obtain ⟨c, hc⟩ := tail m hm (2*u+1) a n
  rw [hc]
  let w := 2*u*b + u + b + c
  have h : (2 : ℤ)^m*(2*u+1)*(16*(2*b+1)) + 2^(m+5)*c = 2^(m+4)*(2*w+1) := by
    dsimp [w]; ring
  rw [h]
  refine ⟨dvd_mul_right _ _, ?_⟩
  rintro ⟨z, hz⟩
  rw [show m+5 = m+4+1 by rfl, pow_succ (2 : ℤ) (m+4), mul_assoc] at hz
  have hh := mul_left_cancel₀ (show (2 : ℤ)^(m+4) ≠ 0 from pow_ne_zero _ (by decide)) hz
  omega

end ATF.Review.Series
