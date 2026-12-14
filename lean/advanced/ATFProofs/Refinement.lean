import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! D5 and D5a. The algebra of geometric splits and strict margins. -/
namespace ATF.Refinement
open Finset

def total {R : Type} [CommSemiring R] (x : R) (r : ℕ) := ∑ i ∈ range r, x^i

theorem compose_total {R : Type} [CommSemiring R] (x : R) (r s : ℕ) :
    total (x^s) r * total x s = total x (r*s) := by
  unfold total
  induction r with
  | zero => simp
  | succ r ih =>
    rw [sum_range_succ, add_mul, ih, Nat.succ_mul, sum_range_add, mul_sum]
    apply congrArg (_ + ·)
    apply sum_congr rfl
    intro j _
    rw [pow_add, ← pow_mul, Nat.mul_comm s r]

def weight (x : ℚ) (r j : ℕ) := x^j / total x r

theorem direct_split (x : ℚ) (r s h j : ℕ) :
    weight (x^s) r h * weight x s j = weight x (r*s) (s*h+j) := by
  unfold weight
  rw [div_mul_div_comm, compose_total, pow_add, pow_mul]

theorem normalization (x : ℚ) (r : ℕ) (h : total x r ≠ 0) :
    ∑ i ∈ range r, weight x r i = 1 := by
  unfold weight
  simp_rw [div_eq_mul_inv]
  rw [← Finset.sum_mul]
  exact mul_inv_cancel₀ h

theorem unit_total (x : ZMod 2) (hx : x = 0) (r : ℕ) :
    total x (r+1) = 1 := by
  rw [hx, total, sum_range_succ']
  simp

/-- Every moving window starts and ends at the same offset. -/
theorem wrap_product (c p : ℚ) (hc : c ≠ 0) {j r : ℕ} (hj : j ≤ r) :
    c^(r-j) * (p/c^r) * c^j = p := by
  calc
    _ = (p/c^r) * c^(r-j+j) := by rw [pow_add]; ring
    _ = p := by rw [Nat.sub_add_cancel hj, div_mul_cancel₀ _ (pow_ne_zero _ hc)]

theorem interior (w c u : ℚ) (hw : 0 < w) (hu : 0 < u) (gap : c < u)
    (r j : ℕ) (hs : 0 < total u r) :
    0 < w * weight u r (j+1) - w * weight u r j * c := by
  have e : w * weight u r (j+1) - w * weight u r j * c =
      w * weight u r j * (u-c) := by unfold weight; rw [pow_succ]; ring
  rw [e]
  exact mul_pos (mul_pos hw (div_pos (pow_pos hu _) hs)) (sub_pos.mpr gap)

theorem wrap_margin (w w' p c : ℚ) (hc : c ≠ 0) (r : ℕ) :
    w' * weight c (r+1) 0 - w * weight c (r+1) r * (p/c^r) =
      (w'-w*p) / total c (r+1) := by
  unfold weight
  have h : c^r * (p/c^r) = p := mul_div_cancel₀ _ (pow_ne_zero r hc)
  calc
    _ = (w'-w*(c^r*(p/c^r))) / total c (r+1) := by rw [pow_zero]; ring
    _ = _ := by rw [h]

theorem reset_margin (δ c : ℚ) (r : ℕ) (hs : 0 < total c r) (gap : c^r < 1-δ) :
    δ / total c r < 1-c := by
  apply (div_lt_iff₀ hs).mpr
  have h : total c r * (c-1) = c^r-1 := geom_sum_mul c r
  linarith

end ATF.Refinement
