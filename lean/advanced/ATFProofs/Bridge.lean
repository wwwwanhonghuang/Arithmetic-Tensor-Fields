import ATF.Return
import Mathlib.LinearAlgebra.Matrix.Charpoly.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/-! Concrete bridge from the P00 evaluator to finite matrices over a chosen semiring. -/
namespace ATF.P00
variable {R S : Type} {a b c : Shape}

def ringOps (R : Type) [Semiring R] : Ops R := ⟨0,1,(· + ·),(· * ·)⟩

theorem ringLaws (R : Type) [CommSemiring R] [Nontrivial R] : Laws (ringOps R) :=
  ⟨add_assoc, add_comm, zero_add, mul_assoc, mul_comm, one_mul,
    zero_mul, mul_add, zero_ne_one⟩

theorem hom_preserves [Semiring R] [Semiring S] (f : R →+* S) :
    Preserves (ringOps R) (ringOps S) f :=
  ⟨map_zero f, map_one f, map_add f, map_mul f⟩

instance idxDecidable (a : Shape) : DecidableEq (Idx a) := indexEq a
instance idxFintype (a : Shape) : Fintype (Idx a) := Fintype.ofList _ (covers a)

theorem evaluator_sum [Semiring R] (a : Shape) (f : Idx a → R) :
    sumOver (ringOps R) a f = ∑ i, f i := by
  have u : (Finset.univ : Finset (Idx a)) = (indices a).toFinset :=
    Finset.ext fun i => by simp [covers a i]
  rw [u, List.sum_toFinset f (uniqueIndices a), List.sum_eq_foldl, List.foldl_map]
  rfl

def mat (x : Table R a b) : Matrix (Idx b) (Idx a) R := Matrix.of x.entry

theorem mat_injective : Function.Injective (mat (R := R) (a := a) (b := b)) :=
  fun _ _ h => Table.ext (congrArg Matrix.of.symm h)

theorem mat_glue [Semiring R] (x : Table R a b) (y : Table R b c) :
    mat (glue (ringOps R) y x) = mat y * mat x := by
  ext i j
  exact evaluator_sum b (fun k => y i k * x k j)

theorem mat_ident [Semiring R] :
    mat (ident (ringOps R) a) = (1 : Matrix (Idx a) (Idx a) R) := by
  ext i j
  exact Matrix.one_apply.symm

theorem mat_steps [Semiring R] (x : Table R a a) (n : ℕ) :
    mat (steps (ringOps R) x n) = (mat x)^n := by
  induction n with
  | zero => rw [steps, mat_ident, pow_zero]
  | succ n ih => rw [steps, mat_glue, ih, pow_succ']

theorem full_matrix [Semiring R] (k : Table R a a) (t : Table R b b) (e : Table R a b) (n : ℕ) :
    FullReturn (ringOps R) k t e n ↔ mat t ^ n * mat e = mat e * mat k := by
  unfold FullReturn
  rw [← mat_injective.eq_iff, mat_glue, mat_glue, mat_steps]

end ATF.P00
