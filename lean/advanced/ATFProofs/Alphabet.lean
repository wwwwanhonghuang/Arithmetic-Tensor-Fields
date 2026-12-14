import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Data.ZMod.Basic

/-! II-A. Scale the output table by the number of words so that every target
diagonal entry is one. A shared cause factors the flattening through D. -/
namespace ATF.Alphabet
open Matrix Finset
variable {I J D : Type} [Fintype I] [Fintype J] [Fintype D]
  [DecidableEq I] [DecidableEq J] [DecidableEq D] {M : ℕ} [NeZero M]

def errors (p : I ↪ J) (T : I → J → ZMod M) (i : I) : Finset J :=
  univ.filter fun j => T i j ≠ if p i = j then 1 else 0

/-- This proof uses cardinalities of finite modules even at composite modulus. -/
theorem shared_lower [Nonempty D] (hm : 1 < M) (p : I ↪ J) (T : I → J → ZMod M)
    (A : Matrix I D (ZMod M)) (B : J → D → ZMod M)
    (fac : ∀ i j, T i j = (A *ᵥ B j) i)
    (mass : (∑ i, ∑ j, T i j) = (Fintype.card I : ZMod M))
    (h : ℕ) (cost : (∑ i, (errors p T i).card) ≤ h) :
    Fintype.card I - h + (if M ∣ h then 0 else 1) ≤ Fintype.card D := by
  let : Fact (1 < M) := ⟨hm⟩
  let C := {i : I // (errors p T i).card = 0}
  let ok := fun i => (errors p T i).card = 0
  have clean (i : I) (hi : ok i) (j : J) : T i j = if p i = j then 1 else 0 := by
    by_contra bad
    have hj : j ∈ errors p T i := mem_filter.mpr ⟨mem_univ _,bad⟩
    rw [card_eq_zero.mp hi] at hj
    exact notMem_empty _ hj
  let R : Matrix C D (ZMod M) := Matrix.of fun i d => A i.val d
  let S : Matrix D C (ZMod M) := Matrix.of fun d i => B (p i.val) d
  have rs : R*S = 1 := by
    ext i j
    change (A *ᵥ B (p j.val)) i.val = _
    rw [← fac, clean _ i.property, Matrix.one_apply]
    simp only [p.injective.eq_iff, Subtype.val_inj]
  have surj : Function.Surjective R.mulVec := fun x =>
    ⟨S *ᵥ x, by rw [mulVec_mulVec, rs, one_mulVec]⟩
  have size := Fintype.card_le_of_surjective _ surj
  rw [Fintype.card_fun,Fintype.card_fun,ZMod.card] at size
  have lb := (Nat.pow_le_pow_iff_right hm).mp size
  have delta (i : I) (_ : i ∈ univ) :
      1 ≤ (if ok i then 1 else 0) + (errors p T i).card := by
    unfold ok; split <;> omega
  have count : (∑ i, if ok i then 1 else 0 : ℕ) = Fintype.card C := by
    rw [sum_boole, Nat.cast_id]
    exact (Fintype.card_subtype ok).symm
  have bound := sum_le_sum delta
  rw [sum_const, card_univ, smul_eq_mul, mul_one, sum_add_distrib, count] at bound
  split
  · omega
  next ndiv =>
    by_contra impossible
    have pos := Fintype.card_pos (α := D)
    have full : Fintype.card C = Fintype.card D := by omega
    have sat : Fintype.card I = Fintype.card C + h := by omega
    have one := (sum_eq_sum_iff_of_le delta).mp (by
      rw [sum_const, card_univ, smul_eq_mul, mul_one, sum_add_distrib, count]; omega)
    have inj : Function.Injective R.mulVec :=
      ((Fintype.bijective_iff_surjective_and_card _).mpr
        ⟨surj, by rw [Fintype.card_fun,Fintype.card_fun,full]⟩).1
    have row (i : I) : (∑ j, T i j) = if ok i then 1 else 0 := by
      split
      next hi => simp [clean i hi]
      next hi =>
        have z : R *ᵥ B (p i) = 0 := by
          funext x
          change (A *ᵥ B (p i)) x.val = 0
          have ne : x.val ≠ i := fun eq => hi (eq ▸ x.property)
          rw [← fac, clean _ x.property, ite_eq_right (p.injective.ne ne)]
        have zero := inj (z.trans R.mulVec_zero.symm)
        have bad : p i ∈ errors p T i := by
          simp [errors, fac, zero]
        have singleton : {p i} = errors p T i := by
          apply eq_of_subset_of_card_le (singleton_subset_iff.mpr bad)
          have b := one i (mem_univ _)
          rw [ite_eq_right hi] at b
          rw [card_singleton]; omega
        apply sum_eq_zero
        intro j _
        by_cases e : p i = j
        · subst j; rw [fac, zero, mulVec_zero]; rfl
        · by_contra neq
          have hj : j ∈ errors p T i := mem_filter.mpr ⟨mem_univ _, by rw [ite_eq_right e]; exact neq⟩
          rw [← singleton, mem_singleton] at hj
          exact e hj.symm
    apply ndiv
    rw [← ZMod.natCast_eq_zero_iff]
    have sumC : (∑ i, if ok i then (1 : ZMod M) else 0) = (Fintype.card C : ZMod M) := by
      rw [sum_boole, ← Fintype.card_subtype ok]
    simp_rw [row] at mass
    rw [sumC, sat, Nat.cast_add] at mass
    exact (add_left_cancel ((add_zero _).trans mass)).symm

end ATF.Alphabet
