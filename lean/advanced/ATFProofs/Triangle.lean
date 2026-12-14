import ATFProofs.Grammar

/-! IX-A. From pairwise indices to the arithmetic lower bound. Different
alternatives can use different index types and different cheapest cuts. -/
namespace ATF.Triangle
open Finset ATF.Slices ATF.Grammar
variable {ι α β γ : Type}

def Packed (T : Cube ι) (r : ℕ) : Prop :=
  ∃ L : List (Cube ι), (∀ A ∈ L, Slice A) ∧ L.sum = T ∧ L.length = r

private theorem combine (s : Finset α) (T : α → Cube ι) (r : α → ℕ)
    (h : ∀ i, Packed (T i) (r i)) : Packed (∑ i ∈ s, T i) (∑ i ∈ s, r i) := by
  classical
  induction s using Finset.induction with
  | empty => exact ⟨[],by simp,by simp,by simp⟩
  | @insert i s hi ih =>
    obtain ⟨A,ha,sa,ra⟩ := h i
    obtain ⟨B,hb,sb,rb⟩ := ih
    refine ⟨A++B, ?_, ?_, ?_⟩
    · intro x hx
      exact (List.mem_append.mp hx).elim (ha x) (hb x)
    · rw [List.sum_append,sa,sb,sum_insert hi]
    · rw [List.length_append,ra,rb,sum_insert hi]

private theorem pack_pair [Fintype α] [Fintype β] (F : α → β → Cube ι)
    (h : ∀ i j, Slice (F i j)) :
    Packed (∑ i, ∑ j, F i j) (Fintype.card α * Fintype.card β) := by
  have a (i) (j) : Packed (F i j) 1 := ⟨[F i j], by simpa using h i j, by simp, rfl⟩
  have b (i) := combine univ (F i) (fun _ => 1) (a i)
  simpa using combine univ _ _ b

variable [Fintype α] [Fintype β] [Fintype γ]

def network (A : ι → α → β → ℚ) (B : ι → β → γ → ℚ) (C : ι → γ → α → ℚ) : Cube ι :=
  fun x y z => ∑ i, ∑ j, ∑ k, A x i j * B y j k * C z k i

def cost (a b c : ℕ) := min (a*b) (min (b*c) (c*a))

private theorem pointwise {κ : Type} (s : Finset κ) (f : κ → Cube ι) (x y z : ι) :
    (∑ i ∈ s, f i) x y z = ∑ i ∈ s, f i x y z := by
  classical
  induction s using Finset.induction with
  | empty => simp
  | insert i s h ih => simp only [sum_insert h, Pi.add_apply, ih]

theorem to_slices (A : ι → α → β → ℚ) (B : ι → β → γ → ℚ) (C : ι → γ → α → ℚ) :
    Packed (network A B C) (cost (Fintype.card α) (Fintype.card β) (Fintype.card γ)) := by
  unfold cost
  cases min_choice (Fintype.card α * Fintype.card β)
      (min (Fintype.card β * Fintype.card γ) (Fintype.card γ * Fintype.card α)) with
  | inl h =>
    let F := fun i j x y z => A x i j * ∑ k, B y j k * C z k i
    have eq : network A B C = ∑ i, ∑ j, F i j := by
      funext x y z
      simp only [network, F, pointwise, mul_sum, mul_assoc]
    rw [h,eq]
    exact pack_pair F fun i j => .inl ⟨fun x => A x i j, fun y z => ∑ k, B y j k * C z k i,
      fun _ _ _ => rfl⟩
  | inr h =>
    rw [h]
    rcases min_choice (Fintype.card β * Fintype.card γ) (Fintype.card γ * Fintype.card α) with e|e
    · let F := fun j k x y z => B y j k * ∑ i, C z k i * A x i j
      have eq : network A B C = ∑ j, ∑ k, F j k := by
        funext x y z
        simp only [network, F, pointwise, mul_sum]
        rw [sum_comm]
        apply sum_congr rfl; intro j _
        rw [sum_comm]
        apply sum_congr rfl; intro k _
        apply sum_congr rfl; intro i _; ring
      rw [e,eq]
      exact pack_pair F fun j k => .inr (.inl ⟨fun y => B y j k, fun z x => ∑ i, C z k i * A x i j,
        fun _ _ _ => rfl⟩)
    · let F := fun k i x y z => C z k i * ∑ j, A x i j * B y j k
      have eq : network A B C = ∑ k, ∑ i, F k i := by
        funext x y z
        simp only [network, F, pointwise, mul_sum]
        symm
        rw [sum_comm]
        apply sum_congr rfl; intro i _
        rw [sum_comm]
        apply sum_congr rfl; intro j _
        apply sum_congr rfl; intro k _; ring
      rw [e,eq]
      exact pack_pair F fun k i => .inr (.inr ⟨fun z => C z k i, fun x y => ∑ j, A x i j * B y j k,
        fun _ _ _ => rfl⟩)

theorem cost_cube (a b c : ℕ) : cost a b c ^ 3 ≤ (a*b*c)^2 := by
  let x := cost a b c
  have ha : x ≤ a*b := min_le_left _ _
  have hb : x ≤ b*c := le_trans (min_le_right _ _) (min_le_left _ _)
  have hc : x ≤ c*a := le_trans (min_le_right _ _) (min_le_right _ _)
  calc
    _ = x*x*x := by ring
    _ ≤ a*b*(b*c)*(c*a) := Nat.mul_le_mul (Nat.mul_le_mul ha hb) hc
    _ = _ := by ring

theorem alternatives {n k : ℕ} (T : α → Cube (Word n)) (r : α → ℕ)
    (pack : ∀ i, Packed (T i) (r i))
    (near : ∀ u v w, padicNorm 2 ((∑ i, T i) u v w - ((histories u v w).card : ℚ)) ≤
      (1/2 : ℚ)^k) :
    (∑ t ∈ range (n+1), if t < k then n.choose t else 0) ≤ ∑ i, r i := by
  obtain ⟨L,h,eq,len⟩ := combine univ T r pack
  rw [← len]
  apply grammar_lower k L h
  rwa [eq]

end ATF.Triangle
