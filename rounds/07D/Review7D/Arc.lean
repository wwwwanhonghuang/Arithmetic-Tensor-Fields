import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Tactic.Ring

/- A three-product criterion for the one-block projection in B09.
   All vectors and matrices use fixed coordinates. -/
namespace ATF.Round7D.Arc
open Module
variable {K : Type} [Field K]

abbrev V (K : Type) := Fin 3 → K
abbrev M (K : Type) := Fin 3 → V K

def prod (x y : V K) : M K := fun j => y j • x
def tw (σ : K ≃+* K) (y : V K) : V K := fun j => σ (y j)

theorem rank_one_cols (A : Matrix (Fin 3) (Fin 3) K) (h : A.rank ≤ 1) :
    ∃ v : V K, ∀ i, ∃ c : K, ∀ j, A j i = c * v j := by
  rw [Matrix.rank_eq_finrank_span_cols, finrank_le_one_iff] at h
  obtain ⟨v,hv⟩ := h
  refine ⟨v.val, fun i => ?_⟩
  obtain ⟨c,hc⟩ := hv ⟨A.col i, Submodule.subset_span ⟨i,rfl⟩⟩
  exact ⟨c, fun j => (congrFun (congrArg Subtype.val hc) j).symm⟩

theorem triple (σ : K ≃+* K) (x y : Fin 3 → V K)
    (ind : LinearIndependent K (fun i => prod (x i) (tw σ (y i)))) :
    LinearIndependent K (fun i => prod (x i) (y i)) := by
  have nx (i : Fin 3) : x i ≠ 0 := by
    intro e
    have z := ind.ne_zero i
    simp [e] at z
    apply z
    ext
    simp [prod]
  have ny (i : Fin 3) : y i ≠ 0 := by
    intro e
    apply ind.ne_zero i
    ext
    simp [e,prod,tw]
  rw [Fintype.linearIndependent_iff] at ind ⊢
  intro a ha
  let A := Matrix.of (fun i j => a j * x j i)
  let B := Matrix.of (fun i j => y i j)
  have eq (r s : Fin 3) : ∑ i, a i * x i r * y i s = 0 := by
    have e := congrFun (congrFun ha s) r
    simpa only [Finset.sum_apply, Pi.smul_apply, prod, smul_eq_mul, Pi.zero_apply,
                mul_assoc, mul_comm (x _ r)] using e
  have ab : A * B = 0 := by
    ext r s
    rw [Matrix.mul_apply]
    exact eq r s
  have bound := Matrix.rank_mul_ge A B
  rw [ab, Matrix.rank_zero, Fintype.card_fin] at bound
  rcases (show A.rank ≤ 1 ∨ B.rank ≤ 1 by omega) with left|right
  · obtain ⟨v,hv⟩ := rank_one_cols A left
    choose c hc using hv
    change ∀ i j, a i * x i j = c i * v j at hc
    by_cases z : v = 0
    · intro i
      by_contra ne
      apply nx i
      ext j
      have h := hc i j
      simp [z,ne] at h
      exact h
    obtain ⟨j,hj⟩ : ∃ j, v j ≠ 0 := by
      by_contra! h
      exact z (funext h)
    have zero (s : Fin 3) : ∑ i, c i * y i s = 0 := by
      apply mul_left_cancel₀ hj
      rw [mul_zero, Finset.mul_sum, ← eq j s]
      exact Finset.sum_congr rfl fun i _ => by rw [hc]; ring
    let d := fun i => σ (c i) / c i * a i
    have rel : ∑ i, d i • prod (x i) (tw σ (y i)) = 0 := by
      ext s r
      simp only [Finset.sum_apply,Pi.smul_apply,prod,tw,smul_eq_mul,Pi.zero_apply]
      calc
        _ = v r * ∑ i, σ (c i * y i s) := by
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun i _ => ?_
          have huv : σ (c i) / c i * c i = σ (c i) := by
            by_cases hi : c i = 0
            · simp [hi]
            · exact div_mul_cancel₀ _ hi
          rw [map_mul]
          unfold d
          calc
            _ = σ (c i) / c i * (a i * x i r) * σ (y i s) := by ring
            _ = _ := by rw [hc, ← mul_assoc, huv]; ring
        _ = 0 := by rw [← map_sum, zero, map_zero, mul_zero]
    intro i
    by_cases hi : c i = 0
    · by_contra ne
      apply nx i
      ext r
      have h := hc i r
      simp [hi,ne] at h
      exact h
    have := ind d rel i
    simpa [d, hi] using this
  · rw [← Matrix.rank_transpose] at right
    obtain ⟨v,hv⟩ := rank_one_cols _ right
    choose c hc using hv
    change ∀ i j, y i j = c i * v j at hc
    have nz (i : Fin 3) : c i ≠ 0 := by
      intro h
      apply ny i
      ext j
      simp [hc,h]
    obtain ⟨j,hj⟩ : ∃ j, v j ≠ 0 := by
      by_contra! h
      apply ny 0
      ext j
      simp [hc,h]
    have zero (r : Fin 3) : ∑ i, a i * x i r * c i = 0 := by
      apply mul_right_cancel₀ hj
      rw [zero_mul, Finset.sum_mul, ← eq r j]
      exact Finset.sum_congr rfl fun i _ => by rw [hc]; ring
    let d := fun i => a i * c i / σ (c i)
    have rel : ∑ i, d i • prod (x i) (tw σ (y i)) = 0 := by
      ext s r
      simp only [Finset.sum_apply,Pi.smul_apply,prod,tw,smul_eq_mul,Pi.zero_apply]
      calc
        _ = (∑ i, a i * x i r * c i) * σ (v s) := by
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl fun i _ => ?_
          have huv : d i * σ (c i) = a i * c i := div_mul_cancel₀ _ (by simp [nz i])
          rw [hc, map_mul]
          calc
            _ = d i * σ (c i) * (σ (v s) * x i r) := by ring
            _ = _ := by rw [huv]; ring
        _ = 0 := by rw [zero, zero_mul]
    intro i
    have := ind d rel i
    simpa [d, nz i] using this


/-- A pencil with base vector u. The infinity line and the affine slopes
    cover every point. Each equation has a nonzero evaluation. -/
theorem pencil (u : V K) (hu : u ≠ 0) :
    ∃ lines : Option K → V K →ₗ[K] K,
    (∀ a, lines a u = 0 ∧ ∃ z, lines a z ≠ 0) ∧
    (∀ x, ∃ a, lines a x = 0) := by
  obtain ⟨j,hj⟩ : ∃ j, u j ≠ 0 := by
    by_contra! h
    exact hu (funext h)
  obtain ⟨k,l,hk,hl,hkl⟩ := (show ∀ i : Fin 3, ∃ a b : Fin 3,
    a ≠ i ∧ b ≠ i ∧ a ≠ b by decide +kernel) j
  let P : Fin 3 → V K →ₗ[K] K := fun i => LinearMap.proj i
  let f := u j • P k - u k • P j
  let g := u j • P l - u l • P j
  let w : V K := Pi.single l 1
  have f0 : f u = 0 := by simp [f,P,mul_comm]
  have g0 : g u = 0 := by simp [g,P,mul_comm]
  have fw : f w = 0 := by simp [f,P,w,hkl,Ne.symm hl]
  have gw : g w = u j := by simp [g,P,w,Ne.symm hl]
  refine ⟨fun a => match a with | none => f | some t => g - t • f, ?_, ?_⟩
  · intro a
    cases a with
    | none => exact ⟨f0, Pi.single k 1, by simpa [f,P,Pi.single_apply,Ne.symm hk]⟩
    | some t => exact ⟨by simp [f0,g0],w,by simpa [fw,gw]⟩
  · intro x
    by_cases h : f x = 0
    · exact ⟨none,h⟩
    · refine ⟨some (g x / f x), ?_⟩
      simp [div_mul_cancel₀ _ h]

theorem collinear {n : Nat} (large : 6 < n+1) [Fintype K] (card : Fintype.card K = 4)
    (x : Fin (n+1) → V K) (hx : x 0 ≠ 0) :
    ∃ (f : V K →ₗ[K] K) (p : Fin 3 → Fin (n+1)),
      (∃ z, f z ≠ 0) ∧ Function.Injective p ∧ ∀ i, f (x (p i)) = 0 := by
  classical
  obtain ⟨lines,h,all⟩ := pencil (x 0) hx
  choose angle ha using (fun i => all (x i))
  have small : (Finset.univ : Finset (Option K)).card <
      (Finset.univ.erase (0 : Fin (n+1))).card := by
    rw [Finset.card_erase_of_mem (Finset.mem_univ _)]
    simp [card]; omega
  obtain ⟨i,hi,j,hj,hij,eq⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to
    (f := angle) small (fun _ _ => Finset.mem_univ _)
  have ni := (Finset.mem_erase.mp hi).1
  have nj := (Finset.mem_erase.mp hj).1
  let p : Fin 3 → Fin (n+1) := ![0,i,j]
  have e : ∀ n : Fin 3, n = 0 ∨ n = 1 ∨ n = 2 := by decide +kernel
  refine ⟨lines (angle i), p, (h _).2, ?_, ?_⟩
  · intro a b hab
    rcases e a with rfl|rfl|rfl <;> rcases e b with rfl|rfl|rfl <;>
      simp [p] at hab ⊢ <;> omega
  · intro n
    rcases e n with rfl|rfl|rfl
    · exact (h _).1
    · exact ha i
    · rw [eq]
      exact ha j

def test (f : V K →ₗ[K] K) : M K →ₗ[K] V K where
  toFun m := fun j => f (m j)
  map_add' a b := by ext; simp
  map_smul' r a := by ext; simp

theorem on_prod (f : V K →ₗ[K] K) (x y : V K) :
    test f (prod x y) = f x • y := by
  ext i
  change f (y i • x) = f x * y i
  rw [map_smul,smul_eq_mul,mul_comm]

theorem onto (σ : K ≃+* K) (x y : Fin 9 → V K)
    (ind : LinearIndependent K (fun i => prod (x i) (tw σ (y i))))
    (W : Submodule K (M K)) (mem : ∀ i, prod (x i) (y i) ∈ W)
    (f : V K →ₗ[K] K) (hf : ∃ z, f z ≠ 0) :
    LinearMap.range ((test f).domRestrict W) = ⊤ := by
  let R := LinearMap.range ((test f).domRestrict W)
  have h : ∀ m ∈ Submodule.span K (Set.range (fun i => prod (x i) (tw σ (y i)))),
      tw σ.symm (test f m) ∈ R := by
    intro m hm
    induction hm using Submodule.span_induction with
    | mem a ha =>
      obtain ⟨i,rfl⟩ := ha
      rw [on_prod]
      by_cases zero : f (x i) = 0
      · simp [zero, show tw σ.symm 0 = 0 by ext; simp [tw]]
      have old : f (x i) • y i ∈ R := ⟨⟨_,mem i⟩,on_prod f _ _⟩
      have eq : tw σ.symm (f (x i) • tw σ (y i)) =
          (σ.symm (f (x i)) / f (x i)) • (f (x i) • y i) := by
        rw [smul_smul,div_mul_cancel₀ _ zero]
        ext j
        simp [tw]
      rw [eq]
      exact R.smul_mem _ old
    | zero => rw [map_zero,show tw σ.symm 0 = 0 by ext; simp [tw]]; exact R.zero_mem
    | add a b _ _ ha hb =>
      rw [map_add,show ∀ u v, tw σ.symm (u+v) = tw σ.symm u + tw σ.symm v by
        intros; ext; simp [tw]]
      exact R.add_mem ha hb
    | smul r a _ ha =>
      rw [map_smul,show ∀ v, tw σ.symm (r • v) = σ.symm r • tw σ.symm v by
        intro; ext; simp [tw]]
      exact R.smul_mem _ ha
  have size : Fintype.card (Fin 9) = finrank K (M K) := by
    rw [finrank_pi_fintype]
    simp [V]
  rw [ind.span_eq_top_of_card_eq_finrank size] at h
  obtain ⟨z,hz⟩ := hf
  apply Submodule.eq_top_iff'.mpr
  intro v
  have e := h (prod ((f z)⁻¹ • z) (tw σ v)) (by simp)
  rw [on_prod,map_smul,smul_eq_mul,inv_mul_cancel₀ hz,one_smul,
      show tw σ.symm (tw σ v) = v by ext; simp [tw]] at e
  exact e


/-- Nine independent products after twisting one factor force a span of dimension
    at least six before twisting. The pencil produces three independent vectors
    in the kernel, and the range has dimension three. -/
theorem six [Fintype K] (card : Fintype.card K = 4) (σ : K ≃+* K) (x y : Fin 9 → V K)
    (ind : LinearIndependent K (fun i => prod (x i) (tw σ (y i))))
    (W : Submodule K (M K)) (mem : ∀ i, prod (x i) (y i) ∈ W) :
    6 ≤ finrank K W := by
  have nx : x 0 ≠ 0 := by
    intro e
    apply ind.ne_zero 0
    ext
    simp [prod,e]
  obtain ⟨f,p,hf,hp,hz⟩ := collinear (n := 8) (by decide) card x nx
  have ti := triple σ (x ∘ p) (y ∘ p) (ind.comp p hp)
  let F := (test f).domRestrict W
  let kp := LinearMap.ker F
  have inside (i : Fin 3) : (⟨_,mem (p i)⟩ : W) ∈ kp := by
    change test f (prod (x (p i)) (y (p i))) = 0
    rw [on_prod,hz,zero_smul]
  let v : Fin 3 → kp := fun i => ⟨⟨_, mem (p i)⟩,inside i⟩
  have lin : LinearIndependent K v := by
    apply LinearIndependent.of_comp (W.subtype.comp kp.subtype)
    exact ti
  have a := lin.fintype_card_le_finrank
  rw [Fintype.card_fin] at a
  change 3 ≤ finrank K (LinearMap.ker F) at a
  have b := F.finrank_range_add_finrank_ker
  have sur : F.range = ⊤ := onto σ x y ind W mem f hf
  rw [sur,finrank_top,finrank_pi,Fintype.card_fin] at b
  omega

/-- The cut bound given the two block witnesses and rank comparisons.
    The passage from a tensor to these hypotheses is external. -/
theorem projected_bound [Fintype K] (card : Fintype.card K = 4) (σ : K ≃+* K)
    {r : Nat} {ι κ : Type} [Fintype κ]
    (X : Matrix ι (Fin r) K) (Y : Matrix (Fin r) κ K)
    (cut : (X*Y).rank = 27)
    (x y z w : Fin 9 → V K)
    (left : LinearIndependent K (fun i => prod (x i) (tw σ (y i))))
    (right : LinearIndependent K (fun i => prod (z i) (tw σ (w i))))
    (U W : Submodule K (M K))
    (hx : ∀ i, prod (x i) (y i) ∈ U)
    (hz : ∀ i, prod (z i) (w i) ∈ W)
    (ux : 27 + finrank K U ≤ X.rank) (wy : 27 + finrank K W ≤ Y.rank) :
    39 ≤ r := by
  have a := six card σ x y left U hx
  have b := six card σ z w right W hz
  have h := Matrix.rank_mul_ge X Y
  rw [cut,Fintype.card_fin] at h
  omega
end ATF.Round7D.Arc
