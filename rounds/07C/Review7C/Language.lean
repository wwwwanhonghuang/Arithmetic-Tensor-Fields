import Mathlib.LinearAlgebra.Charpoly.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Paper IX. Filtered recurrences, strict pulse tolerance and shape-independent observations. -/
namespace ATF.Round7C.Language
open Polynomial Finset

noncomputable section

/- The zero-based index is one less than the number of leaves. -/
inductive Tree
  | leaf
  | fork (l r : Tree)

def index : Tree → ℕ
  | .leaf => 0
  | .fork x y => index x + index y + 1

def comb : ℕ → Tree
  | 0 => .leaf
  | n+1 => .fork (comb n) .leaf

theorem index_comb (n : ℕ) : index (comb n) = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [index, comb, ih]

variable {V : Type} [AddCommGroup V] [Module ℚ V]

def run (v : V) (B : V →ₗ[ℚ] V →ₗ[ℚ] V) : Tree → V
  | .leaf => v
  | .fork x y => B (run v B x) (run v B y)

theorem comb_run (v : V) (B : V →ₗ[ℚ] V →ₗ[ℚ] V) (n : ℕ) :
    run v B (comb n) = (B.flip v ^ n) v := by
  induction n with
  | zero => rfl
  | succ n ih => rw [comb, run, ih, run, pow_succ', mul_apply_eq_comp]; rfl

/-- Split the map p ↦ p(A)v over its image and extend the section linearly.
This directly uses the unary state space, even in dimension zero. -/
theorem polynomial_section (A : Module.End ℚ V) (v : V) :
    ∃ g : V →ₗ[ℚ] ℚ[X], ∀ n : ℕ, aeval A (g ((A ^ n) v)) v = (A ^ n) v := by
  let f : ℚ[X] →ₗ[ℚ] V := (LinearMap.applyₗ v).comp (aeval A).toLinearMap
  obtain ⟨s, hs⟩ := f.rangeRestrict.exists_rightInverse_of_surjective f.range_rangeRestrict
  obtain ⟨g, hg⟩ := s.exists_extend
  have inv (p : ℚ[X]) : f (g (f p)) = f p := by
    have e : g (f p) = s (f.rangeRestrict p) :=
      LinearMap.congr_fun hg (f.rangeRestrict p)
    rw [e]
    exact congrArg Subtype.val (LinearMap.congr_fun hs (f.rangeRestrict p))
  refine ⟨g, fun n => ?_⟩
  have en : f (X ^ n) = (A ^ n) v := by
    change (aeval A (X ^ n : ℚ[X])) v = _
    rw [aeval_X_pow]
  rw [← en]
  exact inv (X ^ n)

/-- On two reachable powers the bilinear table acts by X times their product. -/
theorem bilinear_table (A : Module.End ℚ V) (v : V) :
    ∃ B : V →ₗ[ℚ] V →ₗ[ℚ] V, ∀ i j : ℕ,
      B ((A ^ i) v) ((A ^ j) v) = (A ^ (i + j + 1)) v := by
  obtain ⟨g, hg⟩ := polynomial_section A v
  refine ⟨(A.compRight ℚ).comp ((aeval A).toLinearMap.comp g), fun i j => ?_⟩
  change A (aeval A (g ((A ^ i) v)) ((A ^ j) v)) = _
  have c : Commute (g ((A ^ i) v)) (X ^ j) := mul_comm _ _
  have e := (c.map (aeval A)).eq
  rw [aeval_X_pow] at e
  rw [← mul_apply_eq_comp _ (A ^ j), e, mul_apply_eq_comp, hg,
    pow_succ', Nat.add_comm i j, pow_add, mul_apply_eq_comp, mul_apply_eq_comp]

theorem transfer (A : Module.End ℚ V) (v : V) :
    ∃ B : V →ₗ[ℚ] V →ₗ[ℚ] V, ∀ t, run v B t = (A ^ index t) v := by
  obtain ⟨B, hB⟩ := bilinear_table A v
  refine ⟨B, fun t => ?_⟩
  induction t with
  | leaf => rfl
  | fork x y hx hy => rw [run, hx, hy, hB, index]

/-- A common error margin and a residue constraint can both be included in S.
Existentially choose the margin outside this equivalence for strict sup error. -/
theorem same_width (v : V) (l : V →ₗ[ℚ] ℚ) (S : ℕ → ℚ → Prop) :
    (∃ A : Module.End ℚ V, ∀ n : ℕ, S n (l ((A ^ n) v))) ↔
    (∃ B : V →ₗ[ℚ] V →ₗ[ℚ] V, ∀ t, S (index t) (l (run v B t))) := by
  constructor
  · rintro ⟨A, hA⟩
    obtain ⟨B, hB⟩ := transfer A v
    exact ⟨B, fun t => by rw [hB]; exact hA _⟩
  · rintro ⟨B, hB⟩
    refine ⟨B.flip v, fun n => ?_⟩
    simpa only [index_comb, comb_run] using hB (comb n)

/-- Even an arbitrary count-only scalar fails two conflicting shape queries. -/
theorem shape_control (u : ℕ → ℚ) :
    ¬ (u (index (.fork (.fork .leaf .leaf) .leaf)) = 0 ∧
       u (index (.fork .leaf (.fork .leaf .leaf))) = 1) := by
  rintro ⟨h, k⟩
  exact zero_ne_one (h.symm.trans k)

def block (L : ℕ) (y : ℕ → ℝ) : Matrix (Fin L) (Fin L) ℝ :=
  fun i j => y (i.val + j.val)

def pulse (L n : ℕ) : ℝ := if L ∣ n then 1 else 0

/-- A finite certificate. Periodicity of the approximant itself is unnecessary. -/
theorem pulse_invertible (L : ℕ) (hL : 0 < L) (y : ℕ → ℝ)
    (hy : ∀ n < 2*L-1, |y n - pulse L n| < 1 / (L : ℝ)) :
    IsUnit (block L y) := by
  have ne : (univ : Finset (Fin L)).Nonempty := ⟨⟨0, hL⟩, mem_univ _⟩
  have pos : 0 < (L : ℝ) := Nat.cast_pos.mpr hL
  apply Matrix.mulVec_injective_iff_isUnit.mp
  intro u v heq
  let z := u - v
  have hz : (block L y).mulVec z = 0 := by
    rw [show z = u - v from rfl, Matrix.mulVec_sub, heq, sub_self]
  obtain ⟨a, _, ha⟩ := univ.exists_max_image (fun i => |z i|) ne
  by_cases zero : |z a| = 0
  · apply sub_eq_zero.mp
    funext i
    exact abs_eq_zero.mp (le_antisymm ((ha i (mem_univ i)).trans_eq zero) (abs_nonneg _))
  have ha' : 0 < |z a| := lt_of_le_of_ne (abs_nonneg _) (Ne.symm zero)
  let i : Fin L := ⟨(L - a.val) % L, Nat.mod_lt _ hL⟩
  have hi : i.val + a.val ≡ 0 [MOD L] := by
    change ((L - a.val) % L + a.val) % L = 0 % L
    rw [Nat.mod_add_mod, Nat.sub_add_cancel (Nat.le_of_lt a.isLt), Nat.mod_self, Nat.zero_mod]
  have test (j : Fin L) : L ∣ i.val + j.val ↔ j = a := by
    constructor
    · intro hj
      have hm : j.val ≡ a.val [MOD L] :=
        Nat.ModEq.add_left_cancel (Nat.ModEq.refl _) ((Nat.modEq_zero_iff_dvd.mpr hj).trans hi.symm)
      exact Fin.ext (hm.eq_of_lt_of_lt j.isLt a.isLt)
    · rintro rfl; exact Nat.modEq_zero_iff_dvd.mp hi
  let e (j : Fin L) := pulse L (i.val + j.val) - y (i.val + j.val)
  have row : ∑ j, e j * z j = z a := by
    have kill : ∑ j, y (i.val + j.val) * z j = 0 := congrFun hz i
    simp only [e, sub_mul, sum_sub_distrib, kill, sub_zero, pulse, test]
    simp
  have strict : |z a| < |z a| := calc
    |z a| = |∑ j, e j * z j| := congrArg abs row.symm
    _ ≤ ∑ j, |e j * z j| := abs_sum_le_sum_abs _ _
    _ < ∑ _j : Fin L, 1 / (L : ℝ) * |z a| := by
      apply sum_lt_sum_of_nonempty ne
      intro j hj
      rw [abs_mul]
      have ej : |e j| < 1 / (L : ℝ) := by
        dsimp [e]
        rw [abs_sub_comm]
        exact hy _ (by omega)
      exact (mul_le_mul_of_nonneg_left (ha j hj) (abs_nonneg _)).trans_lt
        (mul_lt_mul_of_pos_right ej ha')
    _ = |z a| := by
      rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, ← mul_assoc,
        mul_one_div_cancel pos.ne', one_mul]
  exact (lt_irrefl _ strict).elim

/-- The midpoint gives a singular block if equality is permitted at L = 2. -/
theorem midpoint_control :
    (∀ n, |1 / 2 - pulse 2 n| ≤ 1 / 2) ∧ ¬ IsUnit (block 2 (fun _ => 1/2)) := by
  constructor
  · intro n
    unfold pulse
    split <;> norm_num
  · intro hu
    have eq : (block 2 (fun _ => 1/2)).mulVec (fun j => if j = 0 then 1 else -1) =
        (block 2 (fun _ => 1/2)).mulVec 0 := by
      funext i
      simp [Matrix.mulVec, block, dotProduct, Fin.sum_univ_two]
    have impossible := congrFun (Matrix.mulVec_injective_of_isUnit hu eq) 0
    simp at impossible

variable {K : Type} [Field K]

def shift (K : Type) [Field K] : Module.End K (ℕ → K) where
  toFun u n := u (n+1)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem shift_power (u : ℕ → K) (i n : ℕ) : (shift K ^ i) u n = u (n+i) := by
  induction i generalizing u with
  | zero => rfl
  | succ i ih =>
    rw [pow_succ, mul_apply_eq_comp]
    exact ih (u := shift K u)

theorem filter_sum (q : K[X]) (u : ℕ → K) (n : ℕ) :
    aeval (shift K) q u n =
      ∑ i ∈ range (q.natDegree + 1), q.coeff i * u (n+i) := by
  rw [aeval_eq_sum_range, LinearMap.sum_apply, Finset.sum_apply]
  simp only [LinearMap.smul_apply, Pi.smul_apply, smul_eq_mul, shift_power]

def trajectory (A : Module.End ℚ V) (v : V) (l : V →ₗ[ℚ] ℚ) (n : ℕ) := l ((A ^ n) v)

theorem trajectory_filter (A : Module.End ℚ V) (v : V) (l : V →ₗ[ℚ] ℚ)
    (q : ℚ[X]) (n : ℕ) :
    aeval (shift ℚ) q (trajectory A v l) n = l (aeval A q ((A ^ n) v)) := by
  rw [filter_sum, aeval_eq_sum_range, LinearMap.sum_apply, map_sum]
  apply sum_congr rfl
  intro i _
  rw [LinearMap.smul_apply, map_smul, trajectory, Nat.add_comm n, pow_add, mul_apply_eq_comp]
  rfl

/-- For every rational realization the filtered sequence obeys the
complementary recurrence. No disjointness of the two factors is needed. -/
theorem filtered_recurrence [Module.Finite ℚ V] (A : Module.End ℚ V) (v : V)
    (l : V →ₗ[ℚ] ℚ) (q r : ℚ[X]) (h : r * q = A.charpoly) :
    aeval (shift ℚ) r (aeval (shift ℚ) q (trajectory A v l)) = 0 := by
  rw [← mul_apply_eq_comp, ← map_mul, h]
  funext n
  rw [trajectory_filter, A.aeval_self_charpoly, LinearMap.zero_apply, map_zero]
  rfl

theorem drift_identity (L : ℕ) (a q : K[X]) (factor : a * q = X ^ L - 1)
    (u y w : ℕ → K) (hy : aeval (shift K) q y = 0)
    (hw : aeval (shift K) q u = w) (n : ℕ) :
    (u-y) (n+L) - (u-y) n = aeval (shift K) a w n := by
  have h : aeval (shift K) q (u-y) = w := by rw [map_sub, hw, hy, sub_zero]
  rw [← h, ← mul_apply_eq_comp, ← map_mul, factor, map_sub (aeval (R := K) (shift K)), aeval_X_pow, map_one,
    LinearMap.sub_apply]
  change _ = (shift K ^ L) (u - y) n - (u - y) n
  rw [shift_power]

def weight (a : ℝ[X]) := ∑ i ∈ range (a.natDegree+1), |a.coeff i|

theorem geometric_filter (a : ℝ[X]) (w : ℕ → ℝ) (η : ℝ) (hη : 0 ≤ η)
    (hw : ∀ n : ℕ, |w n| ≤ η * (1/2)^n) (n : ℕ) :
    |aeval (shift ℝ) a w n| ≤ weight a * η * (1/2)^n := by
  rw [filter_sum, weight, mul_assoc, Finset.sum_mul]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
  rw [abs_mul]
  apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
  exact (hw (n+i)).trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_of_le_one (by norm_num) (by norm_num) (Nat.le_add_right _ _)) hη)

/-- A geometric reserve pays for every future step of length L. -/
theorem drift_bound (L : ℕ) (hL : 0 < L) (e : ℕ → ℝ) (b c : ℝ) (hc : 0 ≤ c)
    (first : ∀ i < L, |e i| ≤ b)
    (step : ∀ n : ℕ, |e (n+L) - e n| ≤ c * (1/2)^n) (n : ℕ) :
    |e n| ≤ b + 2*c := by
  have half : 0 ≤ (1/2 : ℝ) := by norm_num
  have reserve (i : ℕ) : |e i| + 2*c*(1/2)^i ≤ b + 2*c := by
    induction i using Nat.strong_induction_on with
    | ind i ih =>
      by_cases h : i < L
      · have hi := pow_le_pow_of_le_one half (by norm_num) (Nat.zero_le i)
        rw [pow_zero] at hi
        exact add_le_add (first i h) (mul_le_of_le_one_right (by linarith) hi)
      let j := i - L
      have ij : j + L = i := Nat.sub_add_cancel (le_of_not_gt h)
      have past := ih j (by omega)
      have next := step j
      rw [ij] at next
      have tail := pow_le_pow_of_le_one half (by norm_num) (show j+1 ≤ i by omega)
      rw [pow_succ] at tail
      have paid := mul_le_mul_of_nonneg_left tail hc
      have split := abs_add_le (e i - e j) (e j)
      rw [sub_add_cancel] at split
      linarith only [past, next, paid, split]
  exact (le_add_of_nonneg_right
    (mul_nonneg (by linarith) (pow_nonneg half n))).trans (reserve n)

/-- Uniform upper estimate conditional on the innovation and the first block. -/
theorem uniform_error (L : ℕ) (hL : 0 < L) (a q : ℝ[X]) (factor : a * q = X ^ L - 1)
    (u y w : ℕ → ℝ) (hy : aeval (shift ℝ) q y = 0) (hw : aeval (shift ℝ) q u = w)
    (b η : ℝ) (hη : 0 ≤ η) (first : ∀ i < L, |u i - y i| ≤ b)
    (small : ∀ n : ℕ, |w n| ≤ η * (1/2)^n) (n : ℕ) :
    |u n - y n| ≤ b + 2 * (weight a * η) := by
  have ha : 0 ≤ weight a := sum_nonneg fun i _ => abs_nonneg _
  apply drift_bound L hL (u - y) b (weight a * η) (mul_nonneg ha hη) first _ n
  intro i
  rw [drift_identity L a q factor u y w hy hw]
  exact geometric_filter a w η hη small i

/-- For a monic integral filter the completed errors lie in a specified
additive subgroup (in particular m times the local rationals) exactly when
their initial segment and all filtered errors do. -/
theorem residue_transfer (D : AddSubgroup ℚ) (q : ℚ[X]) (hq : q.Monic)
    (integral : ∀ i < q.natDegree, ∃ z : ℤ, q.coeff i = (z : ℚ))
    (e : ℕ → ℚ) :
    (∀ n, e n ∈ D) ↔ (∀ i < q.natDegree, e i ∈ D) ∧
      (∀ n, aeval (shift ℚ) q e n ∈ D) := by
  have equiv (n : ℕ) (past : ∀ i < q.natDegree, e (n+i) ∈ D) :
      aeval (shift ℚ) q e n ∈ D ↔ e (n+q.natDegree) ∈ D := by
    rw [filter_sum, sum_range_succ, hq.coeff_natDegree, one_mul]
    have hist : ∑ i ∈ range q.natDegree, q.coeff i * e (n+i) ∈ D := by
      apply D.sum_mem
      intro i hi
      obtain ⟨z, hz⟩ := integral i (mem_range.mp hi)
      rw [hz, ← zsmul_eq_mul]
      exact D.zsmul_mem (past i (mem_range.mp hi)) z
    exact D.add_mem_cancel_left hist
  constructor
  · exact fun h => ⟨fun i _ => h i, fun n => (equiv n (fun i _ => h _)).mpr (h _)⟩
  rintro ⟨initial, filtered⟩ n
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    by_cases h : n < q.natDegree
    · exact initial n h
    let j := n - q.natDegree
    have hj : j + q.natDegree = n := Nat.sub_add_cancel (le_of_not_gt h)
    rw [← hj]
    exact (equiv j (fun i hi => ih (j+i) (by omega))).mp (filtered j)

end
end ATF.Round7C.Language
