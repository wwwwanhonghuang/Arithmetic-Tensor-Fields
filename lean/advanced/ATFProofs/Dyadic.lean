import Mathlib.NumberTheory.Multiplicity
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! VI and VII. Arithmetic at all positive precisions, including parity. -/
namespace ATF.Dyadic

theorem seven_order {n : ℕ} (hn : 0 < n) :
    multiplicity 2 (7^n-1 : ℕ) = if Even n then 3 + multiplicity 2 n else 1 := by
  split
  next he =>
    have h := Nat.multiplicity_pow_two_sub_one (by decide : 1 < 7) (by decide) hn.ne' he
    rw [show multiplicity 2 (7+1 : ℕ) = 3 from
          multiplicity_eq_of_dvd_of_not_dvd (by decide) (by decide),
        show multiplicity 2 (7-1 : ℕ) = 1 from
          multiplicity_eq_of_dvd_of_not_dvd (by decide) (by decide)] at h
    omega
  next ho =>
    obtain ⟨i,rfl⟩ := Nat.not_even_iff_odd.mp ho
    have h : 7^(2*i+1) ≡ 3 [MOD 4] := by
      rw [pow_succ, pow_mul]
      have sq : 7^2 ≡ 1 [MOD 4] := by decide
      simpa using ((sq.pow i).mul (by decide : 7 ≡ 3 [MOD 4]))
    change 7^(2*i+1) % 4 = 3 at h
    have low (x : ℕ) (hx : x % 4 = 3) : multiplicity 2 (x-1) = 1 := by
      apply multiplicity_eq_of_dvd_of_not_dvd
      · rw [Nat.dvd_iff_mod_eq_zero, pow_one]; omega
      · rw [Nat.dvd_iff_mod_eq_zero, show 2^(1+1) = 4 by rfl]; omega
    exact low _ h

theorem digits {n : ℕ} (hn : 0 < n) (k : ℕ) :
    (7 : ZMod (2^k))^n = 1 ↔ k ≤ if Even n then 3 + multiplicity 2 n else 1 := by
  have h7 := Nat.one_lt_pow hn.ne' (by decide : 1 < 7)
  have fin : FiniteMultiplicity 2 (7^n-1 : ℕ) := Nat.finiteMultiplicity_iff.mpr ⟨by decide, by omega⟩
  rw [← seven_order hn, ← fin.pow_dvd_iff_le_multiplicity,
      ← Nat.modEq_iff_dvd' h7.le, ← ZMod.natCast_eq_natCast_iff, eq_comm]
  simp

def period (k : ℕ) := if k ≤ 1 then 1 else 2^(max 1 (k-3))

theorem period_iff (n k : ℕ) : (7 : ZMod (2^k))^n = 1 ↔ period k ∣ n := by
  by_cases h : n = 0
  · simp [h]
  rw [digits (Nat.pos_of_ne_zero h)]
  unfold period
  split
  next he =>
    split
    · simp; omega
    next hk =>
      have fin : FiniteMultiplicity 2 n := Nat.finiteMultiplicity_iff.mpr ⟨by decide, Nat.pos_of_ne_zero h⟩
      have v : 1 ≤ multiplicity 2 n :=
        fin.pow_dvd_iff_le_multiplicity.mp (by rw [pow_one]; exact even_iff_two_dvd.mp he)
      rw [fin.pow_dvd_iff_le_multiplicity]; omega
  next ho =>
    split
    · simp_all
    next hk =>
      have h2 : 2 ∣ 2^max 1 (k-3) := dvd_pow_self _ (by omega)
      exact iff_of_false hk (fun hv => ho (even_iff_two_dvd.mpr (h2.trans hv)))

theorem seven_unit (k : ℕ) : IsUnit (7 : ZMod (2^k)) := by
  have h := (show Nat.Coprime 7 2 by decide).pow_right k
  simpa using (ZMod.isUnit_iff_coprime 7 (2^k)).mpr h

theorem residues (a b k : ℕ) :
    (7 : ZMod (2^k))^a = 7^b ↔ a ≡ b [MOD period k] := by
  have aux (u v : ℕ) (h : u ≤ v) :
      (7 : ZMod (2^k))^u = 7^v ↔ u ≡ v [MOD period k] := by
    rw [Nat.modEq_iff_dvd' h, ← period_iff, ← Nat.sub_add_cancel h] -- restore v in the power
    rw [pow_add, Nat.add_sub_cancel]
    exact ⟨fun e => ((seven_unit k).pow u).mul_right_cancel (e.symm.trans (one_mul _).symm),
      fun e => by rw [e, one_mul]⟩
  rcases le_total a b with h|h
  · exact aux _ _ h
  · rw [eq_comm, Nat.ModEq.comm]; exact aux _ _ h

end ATF.Dyadic
