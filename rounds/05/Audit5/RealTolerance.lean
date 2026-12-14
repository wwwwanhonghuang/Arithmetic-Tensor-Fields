import ATFProofs.ChannelCost
import Mathlib.Algebra.Order.Archimedean.Real.Basic

/-! IV-A. State the test for any real tolerance and prove the exact conversion
to the rational predicate used in the original result. -/
namespace ATF.Audit
open ATF.ChannelCost

/-- The diagonal deviation is minus the sum of the two off-diagonal deviations.
The TV budget is multiplied by two to clear the factor 1/2. -/
theorem ternary_tv (x y t : ℝ) :
    |x| + |y| + |x+y| ≤ 2*t ↔ |x| ≤ t ∧ |y| ≤ t ∧ |x+y| ≤ t := by
  simp only [abs_eq_max_neg, max_def]
  split_ifs <;> constructor <;> intro h <;> first | (refine ⟨?_,?_,?_⟩ <;> linarith) | linarith

def RealFits (Q a q M : ℤ) (t : ℝ) (b : Entries) : Prop :=
  (∀ i j, 0 ≤ b i j ∧ M ∣ Q*b i j - q*a ∧ |((Q*b i j-q*a : ℤ) : ℝ)| ≤ t) ∧
  (∀ i, b i true + b i false ≤ q ∧
    |((Q*(b i true+b i false) - 2*q*a : ℤ) : ℝ)| ≤ t)

theorem exact_floor (Q a q M : ℤ) (t : ℝ) (b : Entries) :
    RealFits Q a q M t b ↔ Fits Q a q M (⌊t⌋ : ℚ) b := by
  have h (x : ℤ) : |(x : ℝ)| ≤ t ↔ |(x : ℚ)| ≤ (⌊t⌋ : ℚ) := by
    rw [← Int.cast_abs, ← Int.cast_abs, Int.cast_le, Int.le_floor]
  simp only [RealFits, Fits, h]

/-- The real tolerance η has cleared budget t = η q Q. The test includes
the cap and its endpoint. -/
theorem real_feasible {Q a q M : ℤ} (target : Q = 3*a+1) (hm : 2 ≤ M)
    (even : 2 ∣ M) (cop : IsCoprime M Q) (odd : Odd q) (oddQ : Odd Q)
    (hq : 0 < q) (le : q ≤ Q) {t : ℝ} (cap : 3*t ≤ 2*q) :
    (∃ b, RealFits Q a q M t b) ↔ 3*M ∣ q-Q ∧ 2*((Q : ℝ)-q) ≤ 3*t := by
  have cap' : 3*(⌊t⌋ : ℚ) ≤ 2*q := by
    have h : 3*(⌊t⌋ : ℝ) ≤ 2*q := by linarith [Int.floor_le t]
    exact_mod_cast h
  simp only [exact_floor, feasible target hm even cop odd oddQ hq le cap']
  apply and_congr_right
  rintro ⟨j,hj⟩
  have h : (Q : ℚ)-q = -3*M*j := by exact_mod_cast (show Q-q = -3*M*j by linarith)
  have hr : (Q : ℝ)-q = -3*M*j := by exact_mod_cast (show Q-q = -3*M*j by linarith)
  have d : ((-2*M*j : ℤ) : ℚ) ≤ (⌊t⌋ : ℚ) ↔ ((-2*M*j : ℤ) : ℝ) ≤ t := by
    rw [Int.cast_le, Int.le_floor]
  push_cast at d
  rw [h, hr]
  constructor
  · intro e
    linarith [d.mp (by linarith)]
  · intro e
    linarith [d.mpr (by linarith)]

end ATF.Audit
