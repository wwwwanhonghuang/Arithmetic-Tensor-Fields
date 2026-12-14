import Mathlib.FieldTheory.Finite.Extension
import Mathlib.LinearAlgebra.Dimension.Constructions

/-! I and VIII. Counting on finite vector spaces. -/
namespace ATF.Boundary
open Finset Module
variable {K V W : Type} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

def translate (F : V →ₗ[K] W) (x : V) :
    { y // F y = F x } ≃ F.ker where
  toFun := fun y => ⟨y.val - x, by rw [LinearMap.mem_ker, map_sub, y.property, sub_self]⟩
  invFun := fun y => ⟨y.val + x, by rw [map_add, LinearMap.mem_ker.mp y.property, zero_add]⟩
  left_inv := fun y => Subtype.ext (sub_add_cancel _ _)
  right_inv := fun y => Subtype.ext (add_sub_cancel_right _ _)

theorem fiber_size [Module.Finite K V] (F : V →ₗ[K] W) {w : W} (h : w ∈ F.range) :
    Nat.card { y // F y = w } = Nat.card K ^ finrank K F.ker := by
  obtain ⟨x,rfl⟩ := LinearMap.mem_range.mp h
  exact (Nat.card_congr (translate F x)).trans Module.natCard_eq_pow_finrank

/-- V can itself be the space of flat solutions including any matched interface. -/
theorem parity {A B : Type} [AddCommGroup A] [Module (ZMod 3) A] [Module.Finite (ZMod 3) A]
    [AddCommGroup B] [Module (ZMod 3) B] (F : A →ₗ[ZMod 3] B) (w : B)
    [Decidable (w ∈ F.range)] :
    (Nat.card { y // F y = w } : ZMod 2) = if w ∈ F.range then 1 else 0 := by
  split
  next h =>
    rw [fiber_size F h, Nat.card_zmod, Nat.cast_pow, Nat.cast_ofNat,
      show (3 : ZMod 2) = 1 by decide, one_pow]
  next h =>
    have : IsEmpty { y // F y = w } :=
      ⟨fun y => h (LinearMap.mem_range.mpr ⟨y.val,y.property⟩)⟩
    simp

/-- The two restrictions along the complete matched interface are imposed together. -/
def join (f : V →ₗ[K] W) {U : Type} [AddCommGroup U] [Module K U] (g : U →ₗ[K] W) :
    Submodule K (V × U) := (f.comp (LinearMap.fst K V U) - g.comp (LinearMap.snd K V U)).ker

theorem join_iff (f : V →ₗ[K] W) {U : Type} [AddCommGroup U] [Module K U] (g : U →ₗ[K] W)
    (x : V) (y : U) : (x,y) ∈ join f g ↔ f x = g y := by
  simp [join, sub_eq_zero]

/-- Run a detection protocol against either no relation (zero) or a single
relation v. Record just the spaces visited on the no-relation branch. -/
inductive Test (K V : Type) [Field K] [AddCommGroup V] [Module K V] where
  | stop (answer : Bool)
  | ask (U : Submodule K V) (miss hit : Test K V)

namespace Test
noncomputable section
open Classical

def run : Test K V → V → Bool
  | .stop b, _ => b
  | .ask U miss hit, v => if v ≠ 0 ∧ v ∈ U then run hit v else run miss v

def path : Test K V → List (Submodule K V)
  | .stop _ => []
  | .ask U miss _ => U :: path miss

theorem indistinguishable (t : Test K V) (v : V) (h : ∀ U ∈ t.path, v ∉ U) :
    t.run v = t.run 0 := by
  induction t with
  | stop b => rfl
  | ask U miss hit ih _ =>
    simp only [path, List.forall_mem_cons] at h
    simp [run, h.1, ih h.2]

variable [Fintype K] [Fintype V]

theorem budget (t : Test K V) (b : ℕ) (width : ∀ U ∈ t.path, finrank K U ≤ b)
    (correct : ∀ v : V, v ≠ 0 → t.run v ≠ t.run 0) :
    Fintype.card K ^ finrank K V - 1 ≤ t.path.length * (Fintype.card K ^ b - 1) := by
  let S := t.path.toFinset
  let P := fun U : Submodule K V => (univ.filter fun x : V => x ∈ U).erase 0
  have cover : univ.erase (0 : V) ⊆ S.biUnion P := by
    intro v hv
    have ne := (mem_erase.mp hv).1
    by_contra bad
    apply correct v ne
    apply indistinguishable
    intro U hu hv
    exact bad (mem_biUnion.mpr ⟨U,List.mem_toFinset.mpr hu,
      mem_erase.mpr ⟨ne, mem_filter.mpr ⟨mem_univ _,hv⟩⟩⟩)
  have bound (U) (hu : U ∈ S) : (P U).card ≤ Fintype.card K ^ b - 1 := by
    change #((univ.filter fun x : V => x ∈ U).erase 0) ≤ _
    rw [card_erase_of_mem (by simp), ← Fintype.card_subtype, Module.card_eq_pow_finrank (K := K)]
    exact Nat.sub_le_sub_right (Nat.pow_le_pow_right (Fintype.card_pos)
      (width U (List.mem_toFinset.mp hu))) _
  rw [← Module.card_eq_pow_finrank (K := K) (V := V), ← card_univ, ← card_erase_of_mem (mem_univ (0 : V))]
  calc
    _ ≤ #(S.biUnion P) := card_le_card cover
    _ ≤ ∑ U ∈ S, (P U).card := card_biUnion_le
    _ ≤ ∑ _U ∈ S, (Fintype.card K ^ b - 1) := sum_le_sum bound
    _ ≤ _ := by
      rw [sum_const, smul_eq_mul]
      exact Nat.mul_le_mul_right _ (List.toFinset_card_le _)
end
end Test
end ATF.Boundary
