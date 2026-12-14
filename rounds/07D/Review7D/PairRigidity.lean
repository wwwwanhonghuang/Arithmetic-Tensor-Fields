import Mathlib.LinearAlgebra.Matrix.Charpoly.Basic
import Mathlib.Algebra.Order.Archimedean.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A finite-sum proof of the two-state rigidity step for Paper IX.
   All observable entries are rational. If the target is the exchange matrix,
   the rows are first interchanged to place the target on the diagonal. -/
namespace ATF.Round7D.PairRigidity

abbrev Mat := Matrix (Fin 2) (Fin 2) ℚ

def near (X : Mat) : Prop := ∀ i j, |X i j - (1 : Mat) i j| ≤ 1/16

theorem near_unit {X : Mat} (h : near X) : IsUnit X := by
  have a := (abs_le.mp (h 0 0)).1
  have b := (abs_le.mp (h 1 1)).1
  have c := h 0 1
  have d := h 1 0
  simp at a b c d
  have diag : (15/16:ℚ)*(15/16) ≤ X 0 0 * X 1 1 :=
    mul_le_mul (by linarith) (by linarith) (by norm_num) (by linarith)
  have off : X 0 1 * X 1 0 ≤ (1/16:ℚ)*(1/16) := by
    apply le_trans (le_abs_self _)
    rw [abs_mul]
    simpa using mul_le_mul c d (abs_nonneg _) (by norm_num)
  rw [Matrix.isUnit_iff_isUnit_det, isUnit_iff_ne_zero, Matrix.det_fin_two]
  linarith

theorem bounded_drift (f : ℕ → ℚ) (b δ : ℚ)
    (bound : ∀ n, f n ≤ b) (step : ∀ n, δ ≤ f (n+1) - f n) : δ ≤ 0 := by
  by_contra! pos
  obtain ⟨n,hn⟩ := exists_nat_gt ((b - f 0) / δ)
  have high := (div_lt_iff₀ pos).mp hn
  have low (j : ℕ) : (j : ℚ) * δ ≤ f j - f 0 := by
    induction j with
    | zero => simp
    | succ j ih =>
      rw [Nat.cast_succ, add_mul, one_mul]
      linarith only [ih,step j]
  linarith only [high, low n, bound n]

theorem fixed_step (f : ℕ → ℚ) (c w : ℚ) (box : ∀ n, |f n - c| ≤ 1/16)
    (step : ∀ n, |(f (n+1) - f n) - w| ≤ |w|/8) : w = 0 := by
  have upper := bounded_drift f (c+1/16) (w-|w|/8)
    (fun n => by linarith only [(abs_le.mp (box n)).2])
    (fun n => by linarith only [(abs_le.mp (step n)).1])
  have lower := bounded_drift (fun i => -f i) (-c+1/16) (-w-|w|/8)
    (fun n => by linarith only [(abs_le.mp (box n)).1])
    (fun n => by linarith only [(abs_le.mp (step n)).2])
  rcases le_total 0 w with h|h
  · rw [abs_of_nonneg h] at upper
    linarith
  · rw [abs_of_nonpos h] at lower
    linarith

theorem largest_entry (X W : Mat) (h : near X) (i j : Fin 2)
    (big : ∀ k, |W i k| ≤ |W i j|) :
    |(W * X) i j - W i j| ≤ |W i j|/8 := by
  have eq : W * X - W = W * (X - 1) := by rw [mul_sub, mul_one]
  change |(W * X - W) i j| ≤ _
  rw [eq, Matrix.mul_apply, Fin.sum_univ_two]
  apply le_trans (abs_add_le _ _)
  have term (k : Fin 2) : |W i k * (X - 1) k j| ≤ |W i j| * (1/16) := by
    rw [abs_mul]
    exact mul_le_mul (big k) (h k j) (abs_nonneg _) (abs_nonneg _)
  linarith only [term 0, term 1]

theorem drift_zero (X : ℕ → Mat) (W : Mat)
    (h : ∀ n, near (X n)) (step : ∀ n, X (n+1) - X n = W * X n) : W = 0 := by
  apply Matrix.ext
  intro i k
  have maxcol : ∃ j, ∀ l, |W i l| ≤ |W i j| := by
    have two : ∀ l : Fin 2, l = 0 ∨ l = 1 := by decide +kernel
    rcases le_total |W i 0| |W i 1| with a|a
    · refine ⟨1, fun l => ?_⟩
      rcases two l with e|e <;> rw [e]
      exact a
    · refine ⟨0, fun l => ?_⟩
      rcases two l with e|e <;> rw [e]
      exact a
  obtain ⟨j,hj⟩ := maxcol
  have zero : W i j = 0 := by
    apply fixed_step (fun n => X n i j) ((1 : Mat) i j) _ (fun n => h n i j)
    intro n
    have z := largest_entry (X n) W (h n) i j hj
    rw [← step n] at z
    exact z
  have e := hj k
  rw [zero, abs_zero] at e
  exact abs_eq_zero.mp (le_antisymm e (abs_nonneg _))

/-- Uniform entrywise control forces the product of the two transitions
    to be the identity. Neither F nor E is assumed invertible. -/
theorem rigidity (F P E : Mat) (h : ∀ n : ℕ, near (F * P^n * E)) : P = 1 := by
  have fe : IsUnit (F * E) := by simpa using near_unit (h 0)
  have f : IsUnit F := by
    rw [Matrix.isUnit_iff_isUnit_det, Matrix.det_mul] at fe
    exact (Matrix.isUnit_iff_isUnit_det F).mpr (isUnit_of_mul_isUnit_left fe)
  have inv := Matrix.nonsing_inv_mul F ((Matrix.isUnit_iff_isUnit_det F).mp f)
  let X := fun n : ℕ => F * P^n * E
  let W := F * P * F⁻¹ - 1
  have step (n : ℕ) : X (n+1) - X n = W * X n := by
    unfold X W
    rw [sub_mul, one_mul, pow_succ', ← mul_assoc F P, ← mul_assoc _ _ E,
        ← mul_assoc _ F, mul_assoc (F * P) F⁻¹ F, inv, mul_one]
  have e : F * P * F⁻¹ = 1 := sub_eq_zero.mp (drift_zero X W h step)
  apply f.mul_left_cancel
  have eq := congrArg (fun M => M * F) e
  simpa only [mul_assoc (F*P) F⁻¹ F, inv, mul_one, one_mul] using eq

/-- If adding any two reachable siblings preserves the two targets, a
    width-two device has a common transition for all right siblings. -/
theorem sibling_independence {Y : Type} (F E : Mat) (A : Y → Mat)
    (h : ∀ y z, ∀ n : ℕ, near (F * (A y * A z)^n * E)) (y z : Y) :
    A y = A z := by
  have yz := rigidity F _ E (h y z)
  have zz := rigidity F _ E (h z z)
  calc
    A y = A y * (A z * A z) := by rw [zz, mul_one]
    _ = A z := by rw [← mul_assoc, yz, one_mul]

def matchesResidue (x : ℚ) (m a : ℤ) : Prop :=
  ∃ d z : ℤ, d % 2 = 1 ∧ (d : ℚ) * (x - a) = (m : ℚ) * z

theorem common_denominator {x : ℚ} {m a b : ℤ}
    (ha : matchesResidue x m a) (hb : matchesResidue x m b) :
    ∃ d z : ℤ, d % 2 = 1 ∧ d * (a - b) = m * z := by
  obtain ⟨d,u,od,ea⟩ := ha
  obtain ⟨e,v,oe,eb⟩ := hb
  refine ⟨d*e,d*v-e*u,?_,?_⟩
  · rw [Int.mul_emod, od, oe]; rfl
  · apply Int.cast_injective (α := ℚ)
    push_cast
    linarith only [congrArg (fun t : ℚ => t * e) ea, congrArg (fun t : ℚ => t * d) eb]

inductive Tree where
  | leaf
  | join (l r : Tree)
open ATF.Round7D.PairRigidity.Tree

abbrev Vec := Fin 2 → ℚ

-- An arbitrary matrix indexed by the right subtree includes the bilinear model.
def run (v : Vec) (A : Tree → Mat) : Tree → Vec
  | leaf => v
  | join s t => (A t).mulVec (run v A s)

def score (v l : Vec) (A : Tree → Mat) (t : Tree) := dotProduct l (run v A t)

def leaves : Tree → ℕ
  | leaf => 1
  | join s t => leaves s + leaves t

def depth : Tree → ℕ
  | leaf => 0
  | join s _ => depth s + 1

def even (n : ℕ) : ℚ := if n % 2 = 0 then 1 else 0

def insert (y z : Tree) : ℕ → Tree → Tree
  | 0,t => t
  | n+1,t => join (join (insert y z n t) z) y

theorem run_insert (v : Vec) (A : Tree → Mat) (y z : Tree) (n : ℕ) (t : Tree) :
    run v A (insert y z n t) = ((A y * A z)^n).mulVec (run v A t) := by
  induction n with
  | zero => rw [insert, pow_zero, Matrix.one_mulVec]
  | succ n ih =>
    rw [insert, run, run, ih, Matrix.mulVec_mulVec, Matrix.mulVec_mulVec, pow_succ']

def seed (j : Fin 2) := if j = 0 then leaf else join leaf leaf

def rowTest (i : Fin 2) (t : Tree) := if i = 0 then t else join t leaf

def inputs (v : Vec) (A : Tree → Mat) : Mat :=
  Matrix.of fun i j => run v A (seed j) i

def outputs (l : Vec) (A : Tree → Mat) : Mat :=
  Matrix.of fun i => if i = 0 then l else Matrix.vecMul l (A leaf)

theorem observation (v l : Vec) (A : Tree → Mat) (y z : Tree) (n : ℕ) (i j : Fin 2) :
    (outputs l A * (A y * A z)^n * inputs v A) i j =
      score v l A (rowTest i (insert y z n (seed j))) := by
  have eq (F M E : Mat) : (F * M * E) i j = dotProduct (F i) (M.mulVec (E.col j)) := by
    rw [Matrix.dotProduct_mulVec]
    rfl
  rw [eq]
  change dotProduct _ (((A y * A z)^n).mulVec (run v A (seed j))) = _
  rw [← run_insert, score, rowTest]
  change dotProduct (if i = 0 then l else Matrix.vecMul l (A leaf)) _ = _
  split
  · rfl
  · rw [run, Matrix.dotProduct_mulVec]

theorem shape_target (y z : Tree) (n : ℕ) (i j : Fin 2) :
    even (depth (rowTest i (insert y z n (seed j)))) = (1 : Mat) i j := by
  have dep (t : Tree) : depth (insert y z n t) = depth t + 2*n := by
    induction n with
    | zero => simp [insert]
    | succ n ih => rw [insert,depth,depth,ih]; omega
  have two : ∀ l : Fin 2, l = 0 ∨ l = 1 := by decide +kernel
  rcases two i with rfl|rfl <;> rcases two j with rfl|rfl <;>
    simp [even, rowTest, seed, dep, depth]; omega

theorem count_target (n : ℕ) (i j : Fin 2) :
    even (leaves (rowTest i (insert leaf leaf n (seed j)))) =
      (1 : Mat) i (1-j) := by
  have dep (t : Tree) : leaves (insert leaf leaf n t) = leaves t + 2*n := by
    induction n with
    | zero => simp [insert]
    | succ n ih => simp only [insert, leaves, ih]; omega
  rw [Matrix.one_apply]
  have two : ∀ l : Fin 2, l = 0 ∨ l = 1 := by decide +kernel
  rcases two i with rfl|rfl <;> rcases two j with rfl|rfl <;>
    simp [even, rowTest, seed, dep, leaves, show (1:Fin 2)-0=1 by rfl] <;> omega

/-- Every right-subtree-indexed two-state model satisfying the real
    structural test must fail the 4-residue test on at least one tree. -/
theorem shape_obstruction (v l : Vec) (A : Tree → Mat)
    (acc : ∀ t, |score v l A t - even (depth t)| ≤ 1/16)
    (arith : ∀ t, matchesResidue (score v l A t) 4 (3^leaves t)) : False := by
  have h (y z : Tree) (n : ℕ) :
      near (outputs l A * (A y * A z)^n * inputs v A) := by
    intro i j
    rw [observation, ← shape_target y z n]
    exact acc _
  have e := sibling_independence _ _ A h leaf (join leaf leaf)
  have eq : score v l A (join leaf leaf) = score v l A (join leaf (join leaf leaf)) := by
    simp only [score, run, e]
  have a : matchesResidue (score v l A (join leaf leaf)) 4 9 := arith _
  have b : matchesResidue (score v l A (join leaf (join leaf leaf))) 4 27 := arith _
  rw [eq] at a
  obtain ⟨d,z,od,im⟩ := common_denominator a b
  omega

theorem count_obstruction (v l : Vec) (A : Tree → Mat)
    (acc : ∀ t, |score v l A t - even (leaves t)| ≤ 1/16)
    (arith : ∀ t, matchesResidue (score v l A t) 16 (3^leaves t)) : False := by
  let E : Mat := Matrix.of fun i j => inputs v A i (1-j)
  have h (n : ℕ) : near (outputs l A * (A leaf * A leaf)^n * E) := by
    intro i j
    change |(outputs l A * (A leaf * A leaf)^n * inputs v A) i (1-j) - (1 : Mat) i j| ≤ _
    have ce := count_target n i (1-j)
    rw [sub_sub_cancel] at ce
    rw [observation, ← ce]
    exact acc _
  have e := rigidity _ _ _ h
  have eq : score v l A (join (join leaf leaf) leaf) = score v l A leaf := by
    simp only [score, run, Matrix.mulVec_mulVec, e, Matrix.one_mulVec]
  have a : matchesResidue (score v l A leaf) 16 3 := arith _
  have b : matchesResidue (score v l A (join (join leaf leaf) leaf)) 16 27 := arith _
  rw [eq] at b
  obtain ⟨d,z,od,im⟩ := common_denominator a b
  omega

end ATF.Round7D.PairRigidity
