import ATFProofs.Covariance
import Mathlib.LinearAlgebra.Matrix.Rank

/-! V and VI. Input hypotheses keep the passage from Wick graphs explicit. -/
namespace ATF.Wire

/-- Multiplicities are retained even when many extensions have the same length. -/
theorem strand_sum {ι : Type} [Fintype ι] (length : ι → ℕ) (s d : ℕ)
    (card : Fintype.card ι = 3^d) (parity : ∀ i, length i ≡ s [MOD 2]) :
    (∑ i, (7 : ZMod 16)^(length i)) = 3^d * 7^s := by
  have e (i) : (7 : ZMod 16)^(length i) = 7^s :=
    (Dyadic.residues _ _ 4).mpr (parity i)
  simp_rw [e, Finset.sum_const, Finset.card_univ, card, nsmul_eq_mul, Nat.cast_pow, Nat.cast_ofNat]

/-- Recurrence from separating the marked component. -/
def MarkedCounts (a : ℕ → ℕ) : Prop :=
  a 0 = 1 ∧ ∀ n, a (n+1) + (∑ i ∈ Finset.range (n+1),
    a i * (n+1-i).factorial^2) = (n+2) * (n+1).factorial^2

theorem count_parity (a : ℕ → ℕ) (h : MarkedCounts a) (n : ℕ) :
    (a n : ZMod 2) = 1 := by
  have large (j : ℕ) (hj : 2 ≤ j) : (j.factorial : ZMod 2) = 0 :=
    (ZMod.natCast_eq_zero_iff _ _).mpr (Nat.factorial_dvd_factorial hj)
  induction n with
  | zero => rw [h.1, Nat.cast_one]
  | succ n ih =>
    have e := congrArg (Nat.cast (R := ZMod 2)) (h.2 n)
    push_cast at e
    rw [Finset.sum_range_succ] at e
    have kill : (∑ i ∈ Finset.range n, (a i : ZMod 2) * ((n+1-i).factorial : ZMod 2)^2) = 0 := by
      apply Finset.sum_eq_zero
      intro i hi
      rw [Finset.mem_range] at hi
      rw [large _ (by omega)]; simp
    have rhs : ((n : ZMod 2) + 2) * ((n+1).factorial : ZMod 2)^2 = 0 := by
      cases n with
      | zero => decide
      | succ n => rw [large _ (by omega)]; simp
    rw [kill, rhs, ih, show n+1-n = 1 by omega] at e
    simp only [Nat.factorial_one, Nat.cast_one, one_pow, mul_one, zero_add] at e
    exact (show ∀ x : ZMod 2, x+1 = 0 → x = 1 by decide) _ e

abbrev Y := G × G

def incidence : Matrix X Y (ZMod 2) :=
  Matrix.of fun i j => if i.1 = j then 1 else 0

theorem orbit_rank : (cov (1 : ZMod 2) 1).rank = 9 := by
  let Q := incidence
  have small : Q.transpose * Q = 1 := by
    ext i j
    simp [Q, incidence, Matrix.mul_apply, Matrix.one_apply, Fintype.sum_prod_type,
      mul_ite, G]
    split_ifs <;> simp_all; decide
  have big : cov (1 : ZMod 2) 1 = Q * Q.transpose := by
    ext i j
    simp [Q, incidence, Matrix.mul_apply, cov, modes, blocks, mul_ite]
  have dim : Fintype.card Y = 9 := by simp [Y, G, ZMod.card]
  have hq := Matrix.rank_mul_le_right Q.transpose Q
  rw [small, Matrix.rank_one, dim] at hq
  have hl := Matrix.rank_mul_le_left (Q*Q.transpose) Q
  rw [Matrix.mul_assoc, small, Matrix.mul_one] at hl
  rw [big]
  exact le_antisymm ((Matrix.rank_mul_le_left _ _).trans (Q.rank_le_card_width.trans dim.le))
    (hq.trans hl)

/-- Each graph contributes an odd multiple of the orbit matrix after reduction. -/
theorem connected_rank {a : ℕ → ℕ} (counts : MarkedCounts a) (n : ℕ)
    {ι : Type} [Fintype ι] (card : Fintype.card ι = a n)
    (A : ι → Matrix X X (ZMod 2)) (d : ι → ℕ)
    (weight : ∀ i, A i = ((3 : ZMod 2)^d i) • cov 1 1) :
    (∑ i, A i).rank = 9 := by
  simp_rw [weight, show (3 : ZMod 2) = 1 by decide, one_pow, one_smul]
  rw [Finset.sum_const, Finset.card_univ, card, ← Nat.cast_smul_eq_nsmul (R := ZMod 2),
      count_parity a counts, one_smul, orbit_rank]

/-- At precision k, require every individually normalized coefficient to have
the same reduction. This is a premise about the connected expansion. -/
theorem fixed_orders {k : ℕ} {w z : ZMod (2^k)} (hw : 3*w=1) (hz : 7*z=1)
    (B : ℕ → Matrix X X (ZMod (2^k))) (same : ∀ j, B j = cov w z)
    (orders : List ℕ) (n : ℕ) (len : orders.length = n+1) :
    (orders.map B).prod = cov w z ↔ Dyadic.period k ∣ n := by
  rw [List.prod_eq_pow_length _ (cov w z) (by
    intro y hy; obtain ⟨j,_,rfl⟩ := List.mem_map.mp hy; exact same j),
    List.length_map, len, bare hw hz]

/-- The order-one zero mode is 3 modulo 32. After normalizing by it, the
charge-three mode changes from z³ to z¹³, where z = 7⁻¹. -/
theorem fifth_digit :
    (7 : ZMod 32) * 23 = 1 ∧ 1+2*(23 : ZMod 32)^6 = 3 ∧
    (23 : ZMod 32)^13 - 23^3 = 16 := by decide

theorem distinguish_orders (n : ℕ) :
    ((23 : ZMod 32)^3)^n * 23^13 ≠ ((23 : ZMod 32)^3)^n * 23^3 := by
  have hu : IsUnit (23 : ZMod 32) :=
    (IsUnit.mul_iff.mp (show IsUnit ((7 : ZMod 32)*23) by rw [fifth_digit.1]; exact isUnit_one)).2
  intro h
  exact (show (23 : ZMod 32)^13 ≠ 23^3 by decide) (((hu.pow 3).pow n).mul_left_cancel h)

end ATF.Wire
