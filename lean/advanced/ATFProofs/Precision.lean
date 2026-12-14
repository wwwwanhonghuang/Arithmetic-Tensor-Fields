import ATFProofs.Bridge
import Mathlib.Data.ZMod.Basic
import Mathlib.RingTheory.Localization.AtPrime.Basic

/-! F04. Denominators are integers coprime to the base p. For prime p this is
the usual localized ring. Arithmetic does not require reducing a non-unit. -/
namespace ATF.Precision
open ATF.P00
noncomputable section

def denominators (p : ℕ) : Submonoid ℤ where
  carrier := {z | z.natAbs.Coprime p}
  one_mem' := by simp
  mul_mem' := by
    intro a b ha hb
    change Nat.Coprime _ _ at ha hb
    change (a*b).natAbs.Coprime p
    rw [Int.natAbs_mul]
    exact ha.mul_left hb

abbrev Local (p : ℕ) := Localization (denominators p)

private theorem integer_unit (x : ℤ) (n : ℕ) :
    IsUnit (x : ZMod n) ↔ x.natAbs.Coprime n := by
  rw [← ZMod.isUnit_iff_coprime]
  have hc : ((x.natAbs : ℤ) : ZMod n) = (x.natAbs : ZMod n) := by simp
  rw [← hc, Int.natCast_natAbs]
  rcases le_total 0 x with hx | hx
  · rw [abs_of_nonneg hx]
  · rw [abs_of_nonpos hx, Int.cast_neg, IsUnit.neg_iff]

theorem denom_unit (p k : ℕ) (z : denominators p) :
    IsUnit (algebraMap ℤ (ZMod (p^k)) z.val) := by
  change IsUnit (z.val : ZMod (p^k))
  rw [integer_unit]
  exact (show z.val.natAbs.Coprime p from z.property).pow_right k

def reduce (p k : ℕ) : Local p →+* ZMod (p^k) :=
  IsLocalization.lift (denom_unit p k)

@[simp] theorem reduce_integer (p k : ℕ) (x : ℤ) :
    reduce p k (algebraMap ℤ (Local p) x) = (x : ZMod (p^k)) :=
  IsLocalization.lift_eq (denom_unit p k) x

theorem reduce_fraction (p k : ℕ) (x : ℤ) (z : denominators p) :
    reduce p k (IsLocalization.mk' (Local p) x z) =
      (x : ZMod (p^k)) * (z.val : ZMod (p^k))⁻¹ := by
  have hz : IsUnit (z.val : ZMod (p^k)) := denom_unit p k z
  have h := congrArg (reduce p k) (IsLocalization.mk'_spec (Local p) x z)
  rw [map_mul, reduce_integer, reduce_integer] at h
  exact hz.mul_right_cancel (by rw [h, mul_assoc, mul_comm _ (z.val : ZMod _),
    ZMod.mul_inv_of_unit _ hz, mul_one])

/-- A localized element is a unit exactly when its image is invertible at positive precision. -/
theorem unit_iff {p k : ℕ} (hk : 0 < k) (x : Local p) :
    IsUnit (reduce p k x) ↔ IsUnit x := by
  refine ⟨fun hx => ?_, fun hx => hx.map _⟩
  obtain ⟨⟨a,b⟩,hab⟩ := IsLocalization.surj (denominators p) x
  change x * algebraMap ℤ (Local p) b.val = algebraMap ℤ (Local p) a at hab
  have hu := hx.mul ((IsLocalization.map_units (Local p) b).map (reduce p k))
  rw [← map_mul, hab, reduce_integer, integer_unit, Nat.coprime_pow_right_iff hk] at hu
  have h := IsLocalization.map_units (Local p) (⟨a, hu⟩ : denominators p)
  change IsUnit (algebraMap ℤ (Local p) a) at h
  rw [← hab] at h
  exact (IsUnit.mul_iff.mp h).1

theorem normalize {p : ℕ} (k : ℕ) {x y z : Local p} (hz : IsUnit z) (hy : y*z=x) :
    reduce p k y = reduce p k x * (reduce p k z)⁻¹ := by
  rw [← hy, map_mul, mul_assoc, ZMod.mul_inv_of_unit _ (hz.map _), mul_one]

theorem reduce_glue {p k : ℕ} (hp : 1 < p) (hk : 0 < k) {a b c : Shape}
    (y : Table (Local p) b c) (x : Table (Local p) a b) :
    transport (reduce p k) (glue (ringOps (Local p)) y x) =
    glue (ringOps (ZMod (p^k))) (transport (reduce p k) y) (transport (reduce p k) x) := by
  let : Fact (1 < p^k) := ⟨one_lt_pow₀ hp hk.ne'⟩
  let : Nontrivial (Local p) := (reduce p k).domain_nontrivial
  exact map_glue (ringLaws _) (ringLaws _) (hom_preserves _) _ _

private theorem zero_iff {p : ℕ} (k : ℕ) {x : Local p} {a : ℤ}
    {z : denominators p} (h : x * algebraMap ℤ (Local p) z.val = algebraMap ℤ (Local p) a) :
    reduce p k x = 0 ↔ (↑(p^k : ℕ) : ℤ) ∣ a := by
  have u := (IsLocalization.map_units (Local p) z).map (reduce p k)
  rw [← ZMod.intCast_zmod_eq_zero_iff_dvd, ← reduce_integer p k a, ← h, map_mul]
  exact ⟨fun e => by rw [e, zero_mul], fun e => u.mul_right_cancel (e.trans (zero_mul _).symm)⟩

theorem cancel_digits {p : ℕ} (hp : 0 < p) (a k : ℕ) (x y : Local p) :
    reduce p (k+a) ((p : Local p)^a * x) = reduce p (k+a) ((p : Local p)^a * y) ↔
    reduce p k x = reduce p k y := by
  rw [← sub_eq_zero, ← map_sub, ← mul_sub, ← sub_eq_zero (a := reduce p k x), ← map_sub]
  obtain ⟨⟨b,z⟩,h⟩ := IsLocalization.surj (denominators p) (x-y)
  change (x-y) * algebraMap ℤ (Local p) z.val = algebraMap ℤ (Local p) b at h
  have hs : (p : Local p)^a * (x-y) * algebraMap ℤ (Local p) z.val =
      algebraMap ℤ (Local p) ((p : ℤ)^a * b) := by rw [mul_assoc, h]; simp
  rw [zero_iff (z := z) _ hs, zero_iff (z := z) _ h, Nat.cast_pow, Nat.cast_pow,
      add_comm k, pow_add]
  exact mul_dvd_mul_iff_left (pow_ne_zero a (by exact_mod_cast hp.ne'))

/-- Numerator and total are supplied separately. Their unit parts may differ. -/
theorem quotient_precision {p : ℕ} (hp : 0 < p) (a k : ℕ) (x y u v : Local p)
    (hu : IsUnit u)
    (den : reduce p (k+a) ((p : Local p)^a * u) = reduce p (k+a) ((p : Local p)^a * v))
    (num : reduce p (k+a) ((p : Local p)^a * (u*x)) =
      reduce p (k+a) ((p : Local p)^a * (v*y))) :
    reduce p k x = reduce p k y := by
  have e := (cancel_digits hp a k _ _).mp den
  have t := (cancel_digits hp a k _ _).mp num
  rw [map_mul, map_mul, ← e] at t
  exact (hu.map (reduce p k)).mul_left_cancel t

/-- With k+1 output digits, losing one input digit makes 0 and p^k indistinguishable. -/
theorem one_digit_short {p : ℕ} (hp : 1 < p) (a k : ℕ) :
    reduce p (k+a) ((p : Local p)^a * (p : Local p)^k) = reduce p (k+a) 0 ∧
    reduce p (k+1) ((p : Local p)^k) ≠ reduce p (k+1) 0 := by
  have key (d t : ℕ) :
      reduce p d ((p : Local p)^t) = reduce p d 0 ↔ p^d ∣ p^t := by
    rw [map_pow, map_natCast, map_zero, ← Nat.cast_pow, ZMod.natCast_eq_zero_iff]
  rw [← pow_add, add_comm a k, key, ne_eq, key]
  exact ⟨dvd_refl _, Nat.not_dvd_of_pos_of_lt (by positivity)
    (Nat.pow_lt_pow_right hp (Nat.lt_succ_self _))⟩
end
end ATF.Precision
