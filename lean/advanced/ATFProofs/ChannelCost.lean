import Mathlib.RingTheory.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! IV-A. Clear the common denominator q and the target denominator Q.
In one ternary column the three singleton deviations determine TV. -/
namespace ATF.ChannelCost

abbrev Entries := Fin 3 → Bool → ℤ

def Fits (Q a q M : ℤ) (τ : ℚ) (b : Entries) : Prop :=
  (∀ i j, 0 ≤ b i j ∧ M ∣ Q*b i j - q*a ∧ |((Q*b i j-q*a : ℤ) : ℚ)| ≤ τ) ∧
  (∀ i, b i true + b i false ≤ q ∧
    |((Q*(b i true+b i false) - 2*q*a : ℤ) : ℚ)| ≤ τ)

private theorem gap {M z : ℤ} (hm : 2 ≤ M) (dv : M ∣ z) (small : -2 < z ∧ z < 2) : z = 0 :=
  Int.eq_zero_of_dvd_of_natAbs_lt_natAbs dv (by omega)

/-- q ≤ Q loses no minimizer because Q itself realizes the target.
Here τ = η q Q and a = (Q-1)/3. -/
theorem classify {Q a q M : ℤ} (target : Q = 3*a+1) (hm : 2 ≤ M)
    (even : 2 ∣ M) (cop : IsCoprime M Q) (odd : Odd q) (oddQ : Odd Q)
    (hq : 0 < q) (le : q ≤ Q)
    {τ : ℚ} (cap : 3*τ ≤ 2*q) (b : Entries) :
    Fits Q a q M τ b ↔ ∃ t : ℤ, (∀ i j, b i j = t) ∧ q = 3*t+1 ∧
      M ∣ t-a ∧ 2*((Q : ℚ)-q) ≤ 3*τ := by
  have pos : (0 : ℚ) < q := by exact_mod_cast hq
  have ord : (q : ℚ) ≤ Q := by exact_mod_cast le
  constructor
  · intro fit
    let t := b 0 true
    have common (i j) : b i j = t := by
      have dv : M ∣ Q*(b i j-t) := by
        rw [show Q*(b i j-t) = (Q*b i j-q*a) - (Q*t-q*a) by ring]
        exact dvd_sub (fit.1 i j).2.1 (fit.1 0 true).2.1
      have hi := abs_le.mp (fit.1 i j).2.2
      have ht : -τ ≤ ((Q*t-q*a : ℤ) : ℚ) ∧ ((Q*t-q*a : ℤ) : ℚ) ≤ τ :=
        abs_le.mp (fit.1 0 true).2.2
      push_cast at hi ht
      apply sub_eq_zero.mp
      apply gap hm (cop.dvd_of_dvd_mul_left dv)
      constructor
      · by_contra! bad
        have e : (b i j : ℚ) - t ≤ -2 := by exact_mod_cast bad
        nlinarith [mul_le_mul_of_nonneg_left e (pos.le.trans ord)]
      · by_contra! bad
        have e : 2 ≤ (b i j : ℚ) - t := by exact_mod_cast bad
        nlinarith [mul_le_mul_of_nonneg_left e (pos.le.trans ord)]
    have diag := abs_le.mp (fit.2 0).2
    rw [common 0 true, common 0 false] at diag
    have hQ : (Q : ℚ) = 3*a+1 := by exact_mod_cast target
    push_cast at diag
    have bound : -2 < q-3*t-1 ∧ q-3*t-1 < 2 := by
      constructor
      · by_contra! hf
        have e : (q : ℚ) - 3*t ≤ -1 := by exact_mod_cast (show q-3*t ≤ -1 by omega)
        nlinarith [mul_le_mul_of_nonneg_left e (pos.le.trans ord),
          congrArg (fun x : ℚ => x*q) hQ]
      · by_contra! hf
        have e : (3 : ℚ) ≤ q-3*t := by exact_mod_cast (show 3 ≤ q-3*t by omega)
        nlinarith [mul_le_mul_of_nonneg_left e (pos.le.trans ord),
          congrArg (fun x : ℚ => x*q) hQ]
    have dv : 2 ∣ Q*t-q*a := even.trans (fit.1 0 true).2.1
    obtain ⟨l,hl⟩ := odd
    obtain ⟨r,hr⟩ := oddQ
    have even_a : 2 ∣ a := by omega
    have even_t : 2 ∣ t := by
      have e : Q*t-q*a = 2*(r*t) + t - q*a := by rw [hr]; ring
      have ce := dvd_mul_of_dvd_right even_a q
      omega
    have eq : q = 3*t+1 := by omega
    have e : Q*t-q*a = t-a := by rw [target,eq]; ring
    have dv' : M ∣ Q*t-q*a := (fit.1 0 true).2.1
    rw [e] at dv'
    refine ⟨t, common, eq, dv', ?_⟩
    have hq' : (q : ℚ) = 3*t+1 := by exact_mod_cast eq
    nlinarith [congrArg (fun x : ℚ => x*t) hQ, congrArg (fun x : ℚ => x*a) hq']
  · rintro ⟨t,hb,eq,dv,lim⟩
    have e : Q*t-q*a = t-a := by rw [target,eq]; ring
    have hQ : (Q : ℚ) = 3*a+1 := by exact_mod_cast target
    have hq' : (q : ℚ) = 3*t+1 := by exact_mod_cast eq
    constructor
    · intro i j
      rw [hb, e]
      refine ⟨by omega, dv, ?_⟩
      rw [Int.cast_sub, abs_le]; constructor <;> linarith
    · intro i
      rw [hb,hb, show Q*(t+t)-2*q*a = 2*(t-a) by rw [target,eq]; ring]
      refine ⟨by omega, ?_⟩
      rw [abs_le]; push_cast; constructor <;> linarith

theorem feasible {Q a q M : ℤ} (target : Q = 3*a+1) (hm : 2 ≤ M)
    (even : 2 ∣ M) (cop : IsCoprime M Q) (odd : Odd q) (oddQ : Odd Q)
    (hq : 0 < q) (le : q ≤ Q) {τ : ℚ} (cap : 3*τ ≤ 2*q) :
    (∃ b, Fits Q a q M τ b) ↔ 3*M ∣ q-Q ∧ 2*((Q : ℚ)-q) ≤ 3*τ := by
  constructor
  · rintro ⟨b,h⟩
    obtain ⟨t,_,eq,⟨j,hj⟩,lim⟩ := (classify target hm even cop odd oddQ hq le cap b).mp h
    exact ⟨⟨j,by rw [eq,target,mul_assoc,← hj]; ring⟩,lim⟩
  · rintro ⟨⟨j,hj⟩,lim⟩
    let t := a + M*j
    refine ⟨fun _ _ => t, (classify target hm even cop odd oddQ hq le cap _).mpr
      ⟨t,fun _ _ => rfl,?_,⟨j,by unfold t; ring⟩,lim⟩⟩
    unfold t
    linarith

end ATF.ChannelCost
