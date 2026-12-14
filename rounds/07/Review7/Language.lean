import ATFProofs.Grammar

/-! The marked history polynomial of Paper IX after the word/subset encoding. -/
namespace ATF.Review
open Finset ATF.Grammar

theorem marked {R : Type*} [CommSemiring R] (z : R) {n : ℕ} (u v w : Word n) :
    ∑ h ∈ histories u v w, z ^ h.card =
      if u = v ∧ u = w then (1+z)^u.card else 0 := by
  unfold histories
  split
  · simpa only [prod_const] using (prod_one_add (f := fun _ => z) u).symm
  · exact sum_empty

theorem aggregate {R : Type*} [CommSemiring R] (z : R) (n : ℕ) :
    ∑ u ∈ words n, ∑ h ∈ histories u u u, z ^ h.card = (2+z)^n := by
  simp only [marked, and_self, ↓reduceIte, words]
  simpa only [prod_const, card_univ, Fintype.card_fin, ← add_assoc, one_add_one_eq_two]
    using (prod_one_add (f := fun _ => 1 + z) (univ : Finset (Fin n))).symm

theorem total_histories (n : ℕ) :
    ∑ u ∈ words n, (histories u u u).card = 3^n := by
  simpa using aggregate (1 : ℕ) n

end ATF.Review
