import ATFProofs.Recovery

/-! VII-A. Removing the total residue preserves uniform identifiability. -/
namespace ATF.Audit
open ATF.Recovery ATF.Dyadic

def pairsIdentify (D k : ℕ) (ε : ℝ) : Prop :=
  ∀ a b c u v w, legal D a b c → legal D u v w →
    overlap k ε (a+b) (u+v) → overlap k ε (a+c) (u+w) → overlap k ε (b+c) (v+w) →
    a = u ∧ b = v ∧ c = w

/-- Turn any one collision into a swap of two arms with the same total. -/
theorem pairs_iff (D k : ℕ) (ε : ℝ) (he : 0 ≤ ε) :
    pairsIdentify D k ε ↔ identifies D k ε := by
  constructor
  · intro h a b c u v w hl hr h₁ h₂ h₃ _
    exact h a b c u v w hl hr h₁ h₂ h₃
  intro h
  have apart (x y : ℕ) (hx : 2 ≤ x) (hy : y ≤ D) (lt : x < y)
      (ov : overlap k ε x y) : False := by
    let b := x/2
    let a := x-b
    let c := b+(y-x)
    have ab : a+b = x := by omega
    have ac : a+c = y := by omega
    have same : overlap k ε (b+c) (c+b) := by
      rw [Nat.add_comm c b]
      exact ⟨rfl, corr (b+c), by simpa using he, by simpa using he⟩
    have eq := h a b c a c b (by unfold legal; omega) (by unfold legal; omega)
      (by rw [ab, ac]; exact ov) (by rw [ab, ac]; exact overlap_symm ov) same
      (by rw [show a+b+c = a+c+b by omega])
    omega
  have unique (x y : ℕ) (ov : overlap k ε x y) (hx : 2 ≤ x ∧ x ≤ D)
      (hy : 2 ≤ y ∧ y ≤ D) : x = y :=
    le_antisymm (le_of_not_gt (fun lt => apart y x hy.1 hx.2 lt (overlap_symm ov)))
      (le_of_not_gt (fun lt => apart x y hx.1 hy.2 lt ov))
  intro a b c u v w hl hr h₁ h₂ h₃
  unfold legal at hl hr
  have f := unique _ _ h₁ (by omega) (by omega)
  have g := unique _ _ h₂ (by omega) (by omega)
  have i := unique _ _ h₃ (by omega) (by omega)
  omega

theorem pairs_sharp (D k : ℕ) (ε : ℝ) (he : 0 ≤ ε) :
    pairsIdentify D k ε ↔ D < period k + 2 ∨
      2*ε < corr (D-period k) - corr D :=
  (pairs_iff D k ε he).trans (sharp D k ε he)

end ATF.Audit
