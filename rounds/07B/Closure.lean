import Std

/- Integer core of the degree obstruction for the joint open/loop test.
   For every index in a finite list, w gives a coefficient representative.
   The derivative supplies q | i*w(i), where q=p^k. The polynomial at one
   gives a sum congruent to -1 modulo p. The reduction from a device to
   those premises is a written argument, not assumed to be formalized here. -/
namespace ATF.Closure7B

theorem derivative_support {p k i a : Nat}
    (unit : p.Coprime a) (vanish : p^k ∣ i*a) : p^k ∣ i :=
  (unit.pow_left k).dvd_of_dvd_mul_right vanish

theorem sum_divisible (p : Nat) (w : Nat → Nat) (indices : List Nat)
    (each : ∀ i ∈ indices, p ∣ w i) : p ∣ (indices.map w).sum := by
  induction indices with
  | nil => exact Nat.dvd_zero p
  | cons i is ih =>
    simp only [List.map_cons, List.sum_cons]
    apply Nat.dvd_add
    · exact each i (by simp)
    · exact ih (fun j hj => each j (by simp [hj]))

theorem degree_obstruction (p k N d : Nat) (w : Nat → Nat) (indices : List Nat)
    (p_large : 1 < p)
    (prime_test : ∀ a : Nat, ¬p ∣ a → p.Coprime a)
    (degree : ∀ i ∈ indices, 0 < i ∧ N*i < d)
    (derivative : ∀ i ∈ indices, p^k ∣ i*w i)
    (at_one : p ∣ 1 + (indices.map w).sum) :
    1 + N*p^k ≤ d := by
  by_cases h : ∀ i ∈ indices, p ∣ w i
  · have ha := sum_divisible p w indices h
    have h1 : p ∣ 1 := (Nat.dvd_add_iff_left ha).mpr at_one
    have := Nat.le_of_dvd (by decide : 0 < 1) h1
    omega
  · have witness : ∃ i ∈ indices, ¬ p ∣ w i := by
      apply Classical.byContradiction
      intro hn
      apply h
      intro i hi
      apply Classical.byContradiction
      intro hw
      exact hn ⟨i, hi, hw⟩
    obtain ⟨i,hi,hw⟩ := witness
    have di := degree i hi
    have hi' := derivative_support (prime_test (w i) hw) (derivative i hi)
    have hq := Nat.mul_le_mul_left N (Nat.le_of_dvd di.1 hi')
    omega

-- Numerical example of the arithmetic premises, independent of any companion matrix.
theorem example_at_three_digits :
    (8 ∣ 8*7) ∧ (2 ∣ 1 + 7) ∧ (1 + 3*2^3 = 25) := by decide +kernel

end ATF.Closure7B
