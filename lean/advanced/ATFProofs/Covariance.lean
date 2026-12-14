import ATFProofs.Dyadic
import Mathlib.LinearAlgebra.Matrix.Charpoly.Basic
import Mathlib.Tactic.LinearCombination

/-! VI-A. A 27-state kernel, grouped by total charge, difference and origin.
Counting measure on raw triples is built into matrix multiplication. -/
namespace ATF.Wire
open ATF.Dyadic

abbrev G := ZMod 3
abbrev X := (G × G) × G

def labels : X ≃ X where
  toFun := fun ((x,y),z) => ((x+y+z,x-y),x)
  invFun := fun ((s,d),x) => ((x,x-d),s-x-(x-d))
  left_inv := by rintro ⟨⟨x,y⟩,z⟩; simp; ring
  right_inv := by rintro ⟨⟨s,d⟩,x⟩; simp

def line (x : G) : ℤ := if x = 0 then 3 else 2
def raw (x y z : G) : ℤ :=
  line x * line y * line z + line (x+1) * line (y+1) * line (z+1) +
  line (x+2) * line (y+2) * line (z+2)

/-- Numerator of the shifted product at every offset, cleared by 27·7³. -/
theorem raw_offsets : ∀ x y z : G,
    9 * raw x y z = 342 + (if x+y+z = 0 then -18 else 0) +
      (if (x+y+z,x-y) = (0,0) then 63 else 0) := by decide

variable {R : Type} [CommRing R]

def blocks (a b c : R) : Matrix X X R := Matrix.of fun i j =>
  a + (if i.1.1 = j.1.1 then b else 0) + (if i.1 = j.1 then c else 0)

theorem blocks_mul (a b c d e f : R) :
    blocks a b c * blocks d e f =
      blocks (27*a*d + 9*(a*e+b*d) + 3*(a*f+c*d)) (9*b*e + 3*(b*f+c*e)) (3*c*f) := by
  ext ⟨⟨i,j⟩,u⟩ ⟨⟨k,l⟩,v⟩
  have col (x : R) (s : ZMod 3) :
      (∑ t : ZMod 3, ∑ _ : ZMod 3, ∑ _ : ZMod 3, if s = t then x else 0) = 9*x := by
    rw [Finset.sum_comm, Finset.sum_comm (f := fun t (_ : ZMod 3) => if s = t then x else 0)]
    simp [ZMod.card]; ring
  simp [Matrix.mul_apply, blocks, Fintype.sum_prod_type, Prod.mk.injEq, ite_and,
    add_mul, mul_add, ite_mul, mul_ite, Finset.sum_add_distrib, G, ZMod.card]
  split_ifs <;> simp [ZMod.card, col] <;> ring

def modes (w s t : R) := blocks (w^3*(1-t)) (w^2*(t-s)) (w*s)
def cov (w z : R) := modes w (z^2) (z^3)

theorem modes_mul {w : R} (hw : 3*w=1) (a b c d : R) :
    modes w a b * modes w c d = modes w (a*c) (b*d) := by
  unfold modes
  rw [blocks_mul]
  congr 1
  · linear_combination (9*w^5*(1-b)*(1-d) + 3*w^4*((1-b)*(d-c)+(b-a)*(1-d)) +
      3*w^4*(1-b)*(1-d) + w^3*((1-b)*c+a*(1-d)) +
      w^3*((1-b)*(d-c)+(b-a)*(1-d)) + w^3*(1-b)*(1-d)) * hw
  · linear_combination (3*w^3*(b-a)*(d-c) +
      w^2*((b-a)*(d-c)+(b-a)*c+a*(d-c))) * hw
  · linear_combination (w*a*c) * hw

/-- Multiply the covariance by 27·7³. The three classes are distinguished
by total charge and the first difference. -/
theorem raw_entry {w z : R} (hw : 3*w=1) (hz : 7*z=1) (x y u : G) :
    9261 * cov w z (labels ((x,y),u)) ((0,0),0) = 9 * (raw x y u : R) := by
  have wa : 27*w^3 = 1 := by rw [show (27 : R) = 3^3 by norm_num, ← mul_pow, hw, one_pow]
  have wb : 9*w^2 = 1 := by rw [show (9 : R) = 3^2 by norm_num, ← mul_pow, hw, one_pow]
  have za : 343*z^3 = 1 := by rw [show (343 : R) = 7^3 by norm_num, ← mul_pow, hz, one_pow]
  have zb : 49*z^2 = 1 := by rw [show (49 : R) = 7^2 by norm_num, ← mul_pow, hz, one_pow]
  have a : 9261*(w^3*(1-z^3)) = 342 := by linear_combination 342*wa - 27*w^3*za
  have b : 9261*(w^2*(z^3-z^2)) = -18 := by
    linear_combination -18*wb + 27*w^2*za - 189*w^2*zb
  have c : 9261*(w*z^2) = 63 := by linear_combination 63*hw + 189*w*zb
  have r := congrArg (Int.cast (R := R)) (raw_offsets x y u)
  push_cast at r
  simp only [cov, modes, blocks, labels, Equiv.coe_fn_mk, Matrix.of_apply,
    mul_add, mul_ite, mul_zero, a, b, c]
  simpa using r.symm

theorem all_entries {w z : R} (hw : 3*w=1) (hz : 7*z=1) (x y u a b c : G) :
    9261 * cov w z (labels ((x,y),u)) (labels ((a,b),c)) =
      9 * (raw (x-a) (y-b) (u-c) : R) := by
  rw [← raw_entry hw hz]
  have e : x-a+(y-b)+(u-c) = (x+y+u)-(a+b+c) := by ring
  have f : x-a-(y-b) = (x-y)-(a-b) := by ring
  simp [cov, modes, blocks, labels, e, f, sub_eq_zero]

theorem cov_pow {w : R} (hw : 3*w=1) (z : R) (n : ℕ) :
    cov w z ^ (n+1) = cov w (z^(n+1)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, ih]
    unfold cov
    rw [modes_mul hw, pow_succ z (n+1), mul_pow, mul_pow]

theorem distinguish {w a b : R} (hw : 3*w=1) (hb : IsUnit b) :
    cov w a = cov w b ↔ a = b := by
  refine ⟨fun h => ?_, fun e => e ▸ rfl⟩
  have hu : IsUnit w := (IsUnit.mul_iff.mp (show IsUnit (3*w) by rw [hw]; exact isUnit_one)).2
  have h0 := congrArg (fun K : Matrix X X R => K ((0,0),0) ((1,0),0)) h
  have h1 := congrArg (fun K : Matrix X X R => K ((0,0),0) ((0,1),0)) h
  simp [cov, modes, blocks, G] at h0 h1
  have h3 := sub_right_inj.mp ((hu.pow 3).mul_left_cancel h0)
  rw [h3] at h1
  have h2 := sub_right_inj.mp ((hu.pow 2).mul_left_cancel (add_left_cancel h1))
  rw [show (3 : ℕ) = 2+1 by rfl, pow_succ, pow_succ b 2, h2] at h3
  exact (hb.pow 2).mul_left_cancel h3

theorem bare {k : ℕ} {w z : ZMod (2^k)} (hw : 3*w=1) (hz : 7*z=1) (n : ℕ) :
    cov w z ^ (n+1) = cov w z ↔ period k ∣ n := by
  have hu : IsUnit z := (IsUnit.mul_iff.mp (show IsUnit (7*z) by rw [hz]; exact isUnit_one)).2
  rw [cov_pow hw, distinguish hw hu, pow_succ, ← period_iff]
  have mul : (7 : ZMod (2^k))^n * z^n = 1 := by rw [← mul_pow, hz, one_pow]
  constructor
  · intro h
    have e := hu.mul_right_cancel (h.trans (one_mul z).symm)
    rwa [e, mul_one] at mul
  · intro h
    rw [h, one_mul] at mul
    rw [mul, one_mul]

end ATF.Wire
