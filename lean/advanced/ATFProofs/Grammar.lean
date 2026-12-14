import ATFProofs.Slices
import Mathlib.Tactic.NormNum

/-! IX-A. Record a binary word by the positions of its ones.
A derivation marks the positions at which the second rule for one was used. -/
namespace ATF.Grammar
open Finset ATF.Slices

abbrev Word (n : ℕ) := Finset (Fin n)
variable {n : ℕ}

def histories (u v w : Word n) : Finset (Word n) :=
  if u = v ∧ u = w then u.powerset else ∅

theorem count (u v w : Word n) :
    (histories u v w).card = if u = v ∧ u = w then 2^u.card else 0 := by
  unfold histories
  split <;> simp

theorem same_language (u v w : Word n) :
    (histories u v w).Nonempty ↔ u = v ∧ u = w := by
  rw [← Finset.card_pos, count]; split <;> simp_all; grind

def words (n : ℕ) : Finset (Word n) := (univ : Finset (Fin n)).powerset

theorem energy (n : ℕ) :
    ∑ u ∈ words n, (histories u u u).card ^ 2 = 5^n := by
  have h := sum_powerset_apply_card (x := (univ : Finset (Fin n))) (fun t => 4^t : ℕ → ℕ)
  have e (u : Word n) : (histories u u u).card ^ 2 = 4^u.card := by
    rw [count, ite_eq_left (by simp), ← pow_mul, Nat.mul_comm, pow_mul, show (2 : ℕ)^2 = 4 by decide]
  simp_rw [e]
  rw [words, h, card_fin, show (5 : ℕ) = 4+1 by decide, add_pow]
  simp [mul_comm]

def surviving (n k : ℕ) := (words n).filter (fun u => u.card < k)

theorem visible_count (n k : ℕ) :
    (surviving n k).card = ∑ t ∈ range (n+1), if t < k then n.choose t else 0 := by
  rw [surviving, card_filter, words,
    sum_powerset_apply_card (fun t => if t < k then 1 else 0 : ℕ → ℕ), card_fin]
  apply sum_congr rfl
  intro i _
  split <;> simp

theorem weight_norm (t : ℕ) : padicNorm 2 ((2 : ℚ)^t) = (1/2 : ℚ)^t := by
  induction t with
  | zero => simp
  | succ t ih =>
    have two : padicNorm 2 2 = 1/2 := by
      simpa using (padicNorm.padicNorm_p_of_prime (p := 2))
    rw [pow_succ, padicNorm.mul, ih, two, pow_succ]

/-- Precision k tests the complete count table. Slice factors can have
arbitrary rational denominators. At k = 0 this bound is vacuous. -/
theorem grammar_lower (k : ℕ) (L : List (Cube (Word n))) (ls : ∀ A ∈ L, Slice A)
    (near : ∀ u v w, padicNorm 2 (L.sum u v w - ((histories u v w).card : ℚ)) ≤
      (1/2 : ℚ)^k) :
    (∑ t ∈ range (n+1), if t < k then n.choose t else 0) ≤ L.length := by
  rw [← visible_count]
  apply robust_diagonal (p := 2) (d := fun u => 2^u.card) (ε := (1/2 : ℚ)^k) _ _ L ls
  · intro u _ v _ w _
    simpa [count] using near u v w
  · intro u hu
    rw [weight_norm]
    exact pow_lt_pow_right_of_lt_one₀ (by norm_num) (by norm_num) (mem_filter.mp hu).2

end ATF.Grammar
