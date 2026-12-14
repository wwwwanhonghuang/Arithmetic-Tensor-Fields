import Mathlib.NumberTheory.Padics.PadicNorm
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! IX-A. Pivot on one single-word factor. Delete the pivot from all modes.
The off-diagonal errors on its plane have small p-adic norm. -/
namespace ATF.Slices
open Finset

abbrev Cube (ι : Type) := ι → ι → ι → ℚ
variable {ι : Type} [DecidableEq ι] {p : ℕ} [Fact p.Prime]

def turn (T : Cube ι) : Cube ι := fun x y z => T z x y

def First (T : Cube ι) : Prop := ∃ (f : ι → ℚ) (g : ι → ι → ℚ), ∀ x y z, T x y z = f x * g y z

def Slice (T : Cube ι) : Prop := First T ∨ First (turn T) ∨ First (turn (turn T))

def cut (i : ι) (r : ι → ℚ) (T : Cube ι) : Cube ι :=
  fun x y z => T x y z - r x * T i y z

def Near (p : ℕ) (s : Finset ι) (d : ι → ℚ) (ε : ℚ) (T : Cube ι) : Prop :=
  ∀ x ∈ s, ∀ y ∈ s, ∀ z ∈ s,
    padicNorm p (T x y z - (if x = y ∧ x = z then d x else 0)) ≤ ε

omit [DecidableEq ι] in
theorem Slice.turn_closed {A : Cube ι} (h : Slice A) : Slice (turn A) := by
  rcases h with h|h|h
  · exact .inr (.inr h)
  · exact .inl h
  · exact .inr (.inl h)

omit [DecidableEq ι] in
theorem Slice.cut_closed {A : Cube ι} (h : Slice A) (i : ι) (r : ι → ℚ) :
    Slice (cut i r A) := by
  rcases h with ⟨f,g,h⟩ | ⟨f,g,h⟩ | ⟨f,g,h⟩
  · left
    refine ⟨fun x => f x - r x * f i, g, ?_⟩
    intro x y z
    simp only [cut, h]; ring
  · right; left
    refine ⟨f, fun y z => g y z - r z * g y i, ?_⟩
    intro x y z
    change turn A x y z - r z * turn A x y i = _
    rw [h, h]; ring
  · right; right
    refine ⟨f, fun y z => g y z - r y * g i z, ?_⟩
    intro x y z
    change turn (turn A) x y z - r y * turn (turn A) x i z = _
    rw [h, h]; ring

omit [DecidableEq ι] in
private theorem turns (L : List (Cube ι)) : (L.map turn).sum = turn L.sum := by
  induction L with
  | nil => rfl
  | cons A L ih => rw [List.map_cons, List.sum_cons, ih, List.sum_cons]; rfl

omit [DecidableEq ι] in
private theorem cuts (L : List (Cube ι)) (i : ι) (r : ι → ℚ) :
    (L.map (cut i r)).sum = cut i r L.sum := by
  induction L with
  | nil => funext x y z; simp [cut]
  | cons A L ih =>
    rw [List.map_cons, List.sum_cons, ih, List.sum_cons]
    funext x y z
    simp only [cut, Pi.add_apply]; ring

omit [Fact p.Prime] in
theorem Near.rotate {s : Finset ι} {d : ι → ℚ} {ε : ℚ} {T : Cube ι}
    (h : Near p s d ε T) : Near p s d ε (turn T) := by
  intro x hx y hy z hz
  have e : (if x = y ∧ x = z then d x else 0) = (if z = x ∧ z = y then d z else 0) := by
    split_ifs <;> grind
  rw [e]
  exact h z hz x hx y hy

private theorem remove_first {s : Finset ι} (hs : s.Nonempty) {d : ι → ℚ} {ε : ℚ}
    {A : Cube ι} {L : List (Cube ι)} (h : First A) (ls : ∀ B ∈ L, Slice B)
    (near : Near p s d ε (A+L.sum)) :
    ∃ (i : ι) (M : List (Cube ι)), i ∈ s ∧ M.length = L.length ∧
      (∀ B ∈ M, Slice B) ∧ Near p (s.erase i) d ε M.sum := by
  obtain ⟨f,g,hf⟩ := h
  obtain ⟨i,hi,hm⟩ := s.exists_max_image (fun x => padicNorm p (f x)) hs
  let r := fun x => f x / f i
  have elim (x : ι) (hx : x ∈ s) : f x = r x * f i := by
    by_cases z : f i = 0
    · have low := hm x hx
      rw [z, padicNorm.zero] at low
      rw [z, mul_zero]
      exact padicNorm.zero_of_padicNorm_eq_zero (le_antisymm low (padicNorm.nonneg _))
    · exact (div_mul_cancel₀ _ z).symm
  have small (x : ι) (hx : x ∈ s) : padicNorm p (r x) ≤ 1 := by
    unfold r
    by_cases z : f i = 0
    · rw [z, div_zero, padicNorm.zero]; exact zero_le_one
    rw [padicNorm.div]
    exact (div_le_one₀ (lt_of_le_of_ne (padicNorm.nonneg _) (padicNorm.ne_zero z).symm)).mpr (hm _ hx)
  refine ⟨i,L.map (cut i r),hi,List.length_map _, ?_,?_⟩
  · intro B hb
    obtain ⟨C,hc,rfl⟩ := List.mem_map.mp hb
    exact (ls _ hc).cut_closed _ _
  rw [cuts]
  intro x hx y hy z hz
  obtain ⟨_,hx⟩ := mem_erase.mp hx
  obtain ⟨nyi,hy⟩ := mem_erase.mp hy
  obtain ⟨_,hz⟩ := mem_erase.mp hz
  have other := near i hi y hy z hz
  rw [ite_eq_right (fun h => nyi h.1.symm), sub_zero] at other
  have keep := near x hx y hy z hz
  have bound : padicNorm p (r x * (A+L.sum) i y z) ≤ ε := by
    rw [padicNorm.mul]
    exact (mul_le_of_le_one_left (padicNorm.nonneg _) (small _ hx)).trans other
  have e : cut i r L.sum x y z = (A+L.sum) x y z - r x * (A+L.sum) i y z := by
    simp only [cut, Pi.add_apply, hf]
    rw [elim x hx]; ring
  rw [e, sub_right_comm]
  exact padicNorm.sub.trans (max_le keep bound)

private theorem remove_slice {s : Finset ι} (hs : s.Nonempty) {d : ι → ℚ} {ε : ℚ}
    {A : Cube ι} {L : List (Cube ι)} (h : Slice A) (ls : ∀ B ∈ L, Slice B)
    (near : Near p s d ε (A+L.sum)) :
    ∃ (i : ι) (M : List (Cube ι)), i ∈ s ∧ M.length = L.length ∧
      (∀ B ∈ M, Slice B) ∧ Near p (s.erase i) d ε M.sum := by
  have spin (Xs : List (Cube ι)) (hXs : ∀ B ∈ Xs, Slice B) :
      ∀ B ∈ Xs.map turn, Slice B := by
    intro B hb
    obtain ⟨C,hc,rfl⟩ := List.mem_map.mp hb
    exact (hXs _ hc).turn_closed
  rcases h with h|h|h
  · exact remove_first hs h ls near
  · simpa only [List.length_map] using remove_first hs h (spin _ ls)
      (by rw [turns]; exact near.rotate : Near p s d ε (turn A + (L.map turn).sum))
  · simpa only [List.length_map] using remove_first hs h (spin _ (spin _ ls))
      (by rw [turns, turns]; exact near.rotate.rotate :
        Near p s d ε (turn (turn A) + ((L.map turn).map turn).sum))

/-- An arbitrary rational sum of mixed slices within a p-adic error radius
needs at least one slice per diagonal entry strictly outside the radius. -/
theorem robust_diagonal {d : ι → ℚ} {ε : ℚ} (s : Finset ι)
    (visible : ∀ x ∈ s, ε < padicNorm p (d x)) (L : List (Cube ι))
    (ls : ∀ A ∈ L, Slice A) (near : Near p s d ε L.sum) :
    s.card ≤ L.length := by
  generalize n : L.length = r
  induction r generalizing s L with
  | zero =>
    have hl := List.eq_nil_of_length_eq_zero n
    subst L
    by_cases hs : s.Nonempty
    · obtain ⟨i,hi⟩ := hs
      have h := near i hi i hi i hi
      simp [padicNorm.neg] at h
      exact (not_le_of_gt (visible _ hi) h).elim
    · simp [not_nonempty_iff_eq_empty.mp hs]
  | succ r ih =>
    by_cases hs : s.Nonempty
    · cases L with
      | nil => simp at n
      | cons A L =>
        rw [List.sum_cons] at near
        obtain ⟨i,M,hi,len,ms,b⟩ := remove_slice hs (ls _ (by simp))
          (fun B hb => ls B (by simp [hb])) near
        have h := ih (s.erase i) (fun x hx => visible x (mem_erase.mp hx).2)
          M ms b (by simpa [len] using n)
        rw [card_erase_of_mem hi] at h
        omega
    · simp [not_nonempty_iff_eq_empty.mp hs]

end ATF.Slices
