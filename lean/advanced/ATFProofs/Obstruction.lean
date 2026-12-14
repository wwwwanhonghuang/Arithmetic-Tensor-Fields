import Mathlib.FieldTheory.Finite.Extension
import Mathlib.LinearAlgebra.Matrix.Charpoly.Coeff
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.IntervalCases
import Mathlib.Algebra.Ring.GeomSum

/-! D4. A dimension obstruction for two observations over the ring modulo four. -/
namespace ATF.Obstruction
open Polynomial

private theorem factor {m : ℕ} (hm : 0 < m)
    {f : (ZMod 2)[X]} (hi : Irreducible f) (h : 2^f.natDegree - 1 ∣ m) :
    f ∣ X^(m*2) - X^m := by
  have hf := hi.natDegree_dvd_iff_dvd_X_pow_card_pow_sub_X.mp (dvd_refl _)
  rw [Nat.card_zmod] at hf
  let a := 2^f.natDegree
  have eq : (X : (ZMod 2)[X])^a - X = X * (X^(a-1) - 1) := by
    rw [mul_sub, mul_one, ← pow_succ', Nat.sub_add_cancel (show 0 < a by unfold a; positivity)]
  rw [eq] at hf
  rw [Nat.mul_two, pow_add]
  have prod : (X : (ZMod 2)[X])^m * X^m - X^m = X^m * (X^m - 1) := by rw [mul_sub, mul_one]
  rw [prod]
  apply hf.trans
  apply mul_dvd_mul (dvd_pow_self _ hm.ne')
  obtain ⟨j,hj⟩ := h
  rw [hj, pow_mul]
  simpa [a] using sub_dvd_pow_sub_pow ((X : (ZMod 2)[X])^(a-1)) 1 j

private theorem all_factors {d m : ℕ} (hm : 0 < m)
    (period : ∀ i : ℕ, 0 < i → i ≤ d → 2^i-1 ∣ m) (f : (ZMod 2)[X]) :
    f ≠ 0 → f.natDegree ≤ d → f ∣ (X^(m*2) - X^m)^f.natDegree := by
  induction f using WfDvdMonoid.induction_on_irreducible with
  | zero => intro h; exact (h rfl).elim
  | unit u hu => exact fun _ _ => hu.dvd
  | mul g i hg hi ih =>
    intro _ h
    rw [natDegree_mul hi.ne_zero hg] at h ⊢
    rw [pow_add]
    have hdiv := factor hm hi (period _ hi.natDegree_pos (by omega))
    exact mul_dvd_mul (hdiv.trans (dvd_pow_self _ hi.natDegree_pos.ne')) (ih hg (by omega))

variable {ι : Type} [Fintype ι] [DecidableEq ι]

theorem binary {m a : ℕ} (hm : 0 < m) (size : Fintype.card ι ≤ 2^a)
    (period : ∀ i : ℕ, 0 < i → i ≤ Fintype.card ι → 2^i-1 ∣ m)
    (T : Matrix ι ι (ZMod 2)) : (T^(m*2^a))^2 = T^(m*2^a) := by
  have h := all_factors hm period T.charpoly T.charpoly_monic.ne_zero
    (le_of_eq T.charpoly_natDegree_eq_dim)
  have hd := h.trans (pow_dvd_pow _ (T.charpoly_natDegree_eq_dim.le.trans size))
  rw [sub_pow_char_pow (p := 2), ← pow_mul, ← pow_mul,
      show m*2*2^a = m*2^a*2 by ac_rfl] at hd
  have hz := map_dvd (aeval T) hd
  rw [T.aeval_self_charpoly, zero_dvd_iff, map_sub, map_pow, map_pow, aeval_X,
    pow_mul _ (m*2^a) 2] at hz
  exact sub_eq_zero.mp hz

def red : ZMod 4 →+* ZMod 2 := ZMod.castHom (by decide : 2 ∣ 4) _

private theorem lift (B : Matrix ι ι (ZMod 4))
    (h : (red.mapMatrix B)^2 = red.mapMatrix B) : (B^2)^2 = B^2 := by
  let C := B^2 - B
  have hc : red.mapMatrix C = 0 := by rw [show C = B^2-B from rfl, map_sub, map_pow, h, sub_self]
  have z (i j : ι) : red (C i j) = 0 := congrArg (fun M : Matrix ι ι (ZMod 2) => M i j) hc
  have add : C+C = 0 := by
    ext i j
    exact (show ∀ x : ZMod 4, red x = 0 → x+x = 0 by decide) _ (z i j)
  have mul : C*C = 0 := by
    ext i j
    rw [Matrix.mul_apply, Matrix.zero_apply]
    apply Finset.sum_eq_zero
    intro k _
    exact (show ∀ x y : ZMod 4, red x = 0 → red y = 0 → x*y = 0 by decide) _ _ (z i k) (z k j)
  have e : (B^2)^2 - B^2 = C*C + B*(C+C) := by unfold C; noncomm_ring
  rw [mul, add, mul_zero, add_zero, sub_eq_zero] at e
  exact e

theorem mod_four {m a : ℕ} (hm : 0 < m) (size : Fintype.card ι ≤ 2^a)
    (period : ∀ i : ℕ, 0 < i → i ≤ Fintype.card ι → 2^i-1 ∣ m)
    (T : Matrix ι ι (ZMod 4)) :
    (T^(m*2^a*2))^2 = T^(m*2^a*2) := by
  rw [pow_mul T (m*2^a)]
  apply lift
  rw [map_pow]
  exact binary hm size period _

/-- No single scalar readout of the two powers can show both target contrasts. -/
theorem two_times (hd : Fintype.card ι ≤ 6) (T : Matrix ι ι (ZMod 4))
    (read : Matrix ι ι (ZMod 4) → ZMod 4)
    (first : read (T^156240) = 3) (second : read ((T^156240)^2) = 1) : False := by
  have period (i : ℕ) (hi : 0 < i) (hi' : i ≤ Fintype.card ι) : 2^i-1 ∣ 9765 := by
    have : i ≤ 6 := hi'.trans hd
    interval_cases i <;> decide
  have eq : (T^156240)^2 = T^156240 := mod_four (m := 9765) (a := 3) (by decide)
    (hd.trans (by decide)) period T
  rw [eq, first] at second
  exact (by decide : (3 : ZMod 4) ≠ 1) second

/-- For each ceiling there is a common subdivision that defeats all smaller
systems. The factorial is convenient here and is far from optimal. -/
theorem every_ceiling (d : ℕ) :
    ∃ n : ℕ, 0 < n ∧ ∀ b ≤ d, ∀ (T : Matrix (Fin b) (Fin b) (ZMod 4))
      (read : Matrix (Fin b) (Fin b) (ZMod 4) → ZMod 4),
      read (T^n) = 3 → read ((T^n)^2) ≠ 1 := by
  refine ⟨(2^d).factorial * 2^d * 2, by positivity, ?_⟩
  intro b hb T read first second
  have h : Fintype.card (Fin b) ≤ d := by simpa using hb
  have p (i : ℕ) (hi : 0 < i) (hi' : i ≤ Fintype.card (Fin b)) : 2^i-1 ∣ (2^d).factorial := by
    have k := Nat.one_lt_pow hi.ne' (by decide : 1 < 2)
    apply Nat.dvd_factorial (by omega)
    exact le_trans (Nat.sub_le _ _) (Nat.pow_le_pow_right (by decide) (hi'.trans h))
  rw [mod_four (a := d) (Nat.factorial_pos _) (h.trans (Nat.lt_two_pow_self).le) p T, first] at second
  exact (by decide : (3 : ZMod 4) ≠ 1) second

end ATF.Obstruction
