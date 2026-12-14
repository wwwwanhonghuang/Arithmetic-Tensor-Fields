import ATFProofs.Bridge

/-! Quantitative F05. The column bound is stated for every column, so it
also works for empty index types and requires no choice of a maximizer. -/
open Matrix
namespace ATF.Channel
variable {A B C : Type} [Fintype A] [Fintype B] [Fintype C]
variable {R : Type} [Ring R]

theorem defect_sum [DecidableEq A] [DecidableEq B] (U : Matrix B B R)
    (K : Matrix A A R) (E : Matrix B A R) (j : ℕ) :
    U^j * E - E * K^j =
      ∑ i ∈ Finset.range j, U^(j-1-i) * (U * E - E * K) * K^i := by
  induction j with
  | zero => simp
  | succ j ih =>
    have step : U^(j+1) * E - E * K^(j+1) =
        U * (U^j * E - E * K^j) + (U * E - E * K) * K^j := by
      rw [pow_succ' U, pow_succ' K, Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_assoc,
        ← Matrix.mul_assoc E, Matrix.mul_assoc U E]
      exact (sub_add_sub_cancel _ _ _).symm
    rw [step, ih, Matrix.mul_sum, Finset.sum_range_succ, Nat.add_sub_cancel,
      Nat.sub_self, pow_zero, Matrix.one_mul]
    congr 1
    apply Finset.sum_congr rfl
    intro i hi
    have hij := Finset.mem_range.mp hi
    rw [show j-i = (j-1-i)+1 by omega, pow_succ' U, Matrix.mul_assoc U, Matrix.mul_assoc U]

def Stochastic (M : Matrix B A ℝ) : Prop :=
  (∀ i j, 0 ≤ M i j) ∧ ∀ j, ∑ i, M i j = 1

def Bound (M : Matrix B A ℝ) (ε : ℝ) : Prop := ∀ j, ∑ i, |M i j| ≤ ε

omit [Fintype A] in
theorem Stochastic.comp {M : Matrix C B ℝ} {N : Matrix B A ℝ}
    (h : Stochastic M) (g : Stochastic N) : Stochastic (M * N) := by
  constructor
  · intro i j
    rw [Matrix.mul_apply]
    exact Finset.sum_nonneg fun k _ => mul_nonneg (h.1 i k) (g.1 k j)
  · intro j
    simp only [Matrix.mul_apply]
    rw [Finset.sum_comm]
    simp only [← Finset.sum_mul, h.2, one_mul, g.2]

theorem Stochastic.power [DecidableEq A] {K : Matrix A A ℝ} (h : Stochastic K) (n : ℕ) :
    Stochastic (K^n) := by
  induction n with
  | zero =>
    rw [pow_zero]
    constructor
    · intro i j
      rw [Matrix.one_apply]
      split <;> simp
    · intro j; simp [Matrix.one_apply]
  | succ j ih => rw [pow_succ]; exact ih.comp h

omit [Fintype A] in
private theorem abs_column (X : Matrix C B ℝ) (Y : Matrix B A ℝ) (j : A) :
    ∑ i, |(X*Y) i j| ≤ ∑ k, (∑ i, |X i k|) * |Y k j| := by
  calc
    _ ≤ ∑ i, ∑ k, |X i k * Y k j| := by
      apply Finset.sum_le_sum
      intro i _
      rw [Matrix.mul_apply]
      exact Finset.abs_sum_le_sum_abs _ _
    _ = _ := by rw [Finset.sum_comm]; simp only [abs_mul, Finset.sum_mul]

omit [Fintype A] in
theorem Bound.left {X : Matrix C B ℝ} {Y : Matrix B A ℝ} {ε : ℝ}
    (b : Bound Y ε) (s : Stochastic X) : Bound (X*Y) ε := by
  intro j
  apply (abs_column X Y j).trans
  simpa only [abs_of_nonneg (s.1 _ _), s.2, one_mul] using b j

omit [Fintype A] in
theorem Bound.right {X : Matrix C B ℝ} {Y : Matrix B A ℝ} {ε : ℝ}
    (b : Bound X ε) (s : Stochastic Y) : Bound (X*Y) ε := by
  intro j
  apply (abs_column X Y j).trans
  calc
    _ ≤ ∑ k, ε * |Y k j| := Finset.sum_le_sum fun k _ =>
      mul_le_mul_of_nonneg_right (b k) (abs_nonneg _)
    _ = ε := by simp only [abs_of_nonneg (s.1 _ _), ← Finset.mul_sum, s.2, mul_one]

/-- A stochastic full defect bounded by ε per column accumulates at most j ε. -/
theorem error_after [DecidableEq A] [DecidableEq B]
    {T : Matrix B B ℝ} {K : Matrix A A ℝ} (E : Matrix B A ℝ) (n j : ℕ)
    (ht : Stochastic T) (hk : Stochastic K) {ε : ℝ} (b : Bound (T^n * E - E * K) ε) :
    Bound (T^(n*j) * E - E * K^j) (j*ε) := by
  rw [pow_mul, defect_sum]
  intro x
  simp only [Matrix.sum_apply]
  calc
    _ ≤ ∑ i, ∑ s ∈ Finset.range j, |((T^n)^(j-1-s) * (T^n * E - E * K) * K^s) i x| :=
      Finset.sum_le_sum fun _ _ => Finset.abs_sum_le_sum_abs _ _
    _ = ∑ s ∈ Finset.range j, ∑ i, |((T^n)^(j-1-s) * (T^n * E - E * K) * K^s) i x| :=
      Finset.sum_comm
    _ ≤ ∑ _s ∈ Finset.range j, ε :=
      Finset.sum_le_sum fun s _ =>
        ((b.left ((ht.power n).power _)).right (hk.power s)) x
    _ = _ := by simp

theorem decoded_error [DecidableEq A] [DecidableEq B]
    {T : Matrix B B ℝ} {K : Matrix A A ℝ} {E : Matrix B A ℝ} {L : Matrix A B ℝ}
    (n j : ℕ) (ht : Stochastic T) (hk : Stochastic K) (hl : Stochastic L) (sp : L * E = 1)
    {ε : ℝ} (b : Bound (T^n * E - E * K) ε) :
    Bound (L * (T^(n*j) * E) - K^j) (j*ε) := by
  have q := (error_after E n j ht hk b).left hl
  rwa [Matrix.mul_sub, ← Matrix.mul_assoc L E, sp, Matrix.one_mul] at q

end ATF.Channel
