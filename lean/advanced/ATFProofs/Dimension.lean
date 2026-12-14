import Mathlib.LinearAlgebra.Charpoly.Basic
import Mathlib.RingTheory.Int.Basic
import Mathlib.Tactic.Module
import Mathlib.Tactic.LinearCombination
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.RingTheory.Polynomial.Eisenstein.Criterion
import Mathlib.RingTheory.Polynomial.GaussLemma
import Mathlib.Tactic.NormNum

/-! D1 and D3. Work on the mass-zero space. An encoded contrast survives a split.
The only polynomial irreducibility input is proved here over the rationals. -/
namespace ATF.Dimension
open Polynomial Module

theorem eisenstein_seven (n : ℕ) (hn : 0 < n) :
    Irreducible ((X : ℚ[X])^n - C 7) := by
  have mon := monic_X_pow_sub_C (7 : ℤ) hn.ne'
  have h7 : Prime (7 : ℤ) := Int.prime_iff_natAbs_prime.mpr (by decide)
  have prim := mon.isPrimitive
  have irr : Irreducible ((X : ℤ[X])^n - C 7) := by
    apply irreducible_of_eisenstein_criterion
      ((Ideal.span_singleton_prime h7.ne_zero).mpr h7) _ _ _ _ prim
    · rw [mon.leadingCoeff, Ideal.mem_span_singleton]; norm_num
    · intro j hj
      rw [degree_X_pow_sub_C hn] at hj
      have hlt : j < n := by exact_mod_cast hj
      rw [Ideal.mem_span_singleton, coeff_sub, coeff_X_pow, ite_eq_right hlt.ne, coeff_C]
      split <;> norm_num
    · rw [degree_X_pow_sub_C hn]; exact_mod_cast hn
    · rw [Ideal.span_singleton_pow, Ideal.mem_span_singleton,
        coeff_sub, coeff_X_pow, ite_eq_right (Ne.symm hn.ne'), coeff_C_zero]
      norm_num
  simpa only [Polynomial.map_sub, Polynomial.map_pow, map_X, map_C,
    show (algebraMap ℤ ℚ) 7 = 7 by norm_num] using (prim.irreducible_iff_irreducible_map_fraction_map (K := ℚ)).mp irr

variable {V : Type} [AddCommGroup V] [Module ℚ V] [Module.Finite ℚ V]

private theorem degree_bound (B : End ℚ V) {n : ℕ} (hn : 0 < n)
    {v : V} (hv : v ≠ 0) (hp : (B^n) v = (7 : ℚ) • v) : n ≤ finrank ℚ V := by
  let P := (X : ℚ[X])^n - C 7
  have hz : aeval B P v = 0 := by
    simp only [P, map_sub, map_pow, aeval_X, aeval_C, Algebra.algebraMap_eq_smul_one,
      LinearMap.sub_apply, LinearMap.smul_apply, one_apply_eq_self, hp, sub_self]
  have hd : P ∣ B.charpoly := by
    by_contra bad
    obtain ⟨f,g,h⟩ := (eisenstein_seven n hn).coprime_iff_not_dvd.mpr bad
    have eq : aeval B (f*P+g*B.charpoly) v = (1 : End ℚ V) v := by
      rw [show f*P+g*B.charpoly = 1 from h, map_one]
    rw [map_add, map_mul, map_mul, B.aeval_self_charpoly, mul_zero, add_zero,
      mul_apply_eq_comp, hz, map_zero, one_apply_eq_self] at eq
    exact hv eq.symm
  simpa only [P, natDegree_X_pow_sub_C, LinearMap.charpoly_natDegree] using
    natDegree_le_of_dvd hd B.charpoly_monic.ne_zero

/-- The exact dimension obstruction needs a single nonzero visible contrast. -/
theorem full_lower (T : End ℚ V) {n : ℕ} (hn : 0 < n) {v : V}
    (hv : v ≠ 0) (he : (T^n) v = (1/7 : ℚ) • v) :
    n ≤ finrank ℚ V := by
  have it (i : ℕ) : ((T^n)^i) v = (1/7 : ℚ)^i • v := by
    induction i with
    | zero => simp
    | succ i ih => rw [pow_succ, mul_apply_eq_comp, he, map_smul, ih, smul_smul, pow_succ']
  apply degree_bound ((7 : ℚ) • T^(n-1)) hn hv
  rw [smul_pow, LinearMap.smul_apply, ← pow_mul, Nat.mul_comm, pow_mul, it, smul_smul]
  have nn : n = (n-1)+1 := by omega
  have eq : (7 : ℚ)^n * (1/7)^(n-1) = 7 := by
    rw [congrArg (fun u : ℕ => (7 : ℚ)^u) nn, pow_succ', mul_assoc, ← mul_pow]
    norm_num
  rw [eq]

variable {U : Type} [AddCommGroup U] [Module ℚ U] [Module.Finite ℚ U]

omit [Module.Finite ℚ V] in
/-- Generate one independent contrast space per observed time, including time zero.
The inductive witness is a linear embedding whose remaining outputs transform by c. -/
private theorem expand (A : End ℚ V) (E : U →ₗ[ℚ] V) (L : V →ₗ[ℚ] U) (c : ℚ)
    (inj : Function.Injective ⇑(A - c • (1 : End ℚ V))) (H : ℕ)
    (obs : ∀ j ≤ H, ∀ x, L ((A^j) (E x)) = c^j • x) :
    ∃ (W : Type) (_ : AddCommGroup W) (_ : Module ℚ W) (_ : Module.Finite ℚ W)
      (G : W →ₗ[ℚ] V), Function.Injective G ∧ finrank ℚ W = (H+1)*finrank ℚ U ∧
      ∀ j : ℕ, j+H ≤ H → ∀ y, L ((A^j) (G y)) = c^j • L (G y) := by
  have le (x : U) : L (E x) = x := by simpa using obs 0 (Nat.zero_le _) x
  suffices general : ∀ d ≤ H, ∃ (W : Type) (_ : AddCommGroup W) (_ : Module ℚ W)
      (_ : Module.Finite ℚ W) (G : W →ₗ[ℚ] V), Function.Injective G ∧
      finrank ℚ W = (d+1)*finrank ℚ U ∧
      ∀ j : ℕ, j+d ≤ H → ∀ y, L ((A^j) (G y)) = c^j • L (G y) from general H le_rfl
  intro d
  induction d with
  | zero =>
    intro _
    exact ⟨U, inferInstance, inferInstance, inferInstance, E, Function.LeftInverse.injective le,
      by simp, fun j hj y => by rw [le, obs j (by omega)]⟩
  | succ d ih =>
    intro hd
    obtain ⟨W, hW, mW, fW, G, hi, hr, ho⟩ := ih (by omega)
    let B := A - c • (1 : End ℚ V)
    let F : U × W →ₗ[ℚ] V := (E.comp (LinearMap.fst ℚ U W)) +
      B.comp (G.comp (LinearMap.snd ℚ U W))
    have eq (j : ℕ) (hj : j+(d+1) ≤ H) (x : U × W) : L ((A^j) (F x)) = c^j • x.1 := by
      change L ((A^j) (E x.1 + (A (G x.2) - c • G x.2))) = _
      rw [map_add, map_sub, map_smul, map_add, map_sub, map_smul, obs j (by omega),
        ← mul_apply_eq_comp, ← pow_succ, ho (j+1) (by omega), ho j (by omega), smul_smul,
        pow_succ' c, sub_self, add_zero]
    have base (x : U × W) : L (F x) = x.1 := by simpa using eq 0 (by omega) x
    refine ⟨U × W, inferInstance, inferInstance, inferInstance, F, ?_, ?_, ?_⟩
    · intro x y e
      have fst : x.1 = y.1 := by rw [← base x, e, base]
      change E x.1 + B (G x.2) = E y.1 + B (G y.2) at e
      rw [fst] at e
      exact Prod.ext fst (hi (inj (add_left_cancel e)))
    · rw [finrank_prod, hr, Nat.succ_mul (d+1), Nat.add_comm]
    · intro j hj x
      rw [base, eq j hj]

theorem horizon_lower (T : End ℚ V) (E : U →ₗ[ℚ] V) (L : V →ₗ[ℚ] U)
    {n : ℕ} (hn : 0 < n) (H : ℕ)
    (obs : ∀ j ≤ H, ∀ x, L ((T^(n*j)) (E x)) = (1/7 : ℚ)^j • x) :
    min n ((H+1) * finrank ℚ U) ≤ finrank ℚ V := by
  let B := T^n - (1/7 : ℚ) • (1 : End ℚ V)
  by_cases hinj : Function.Injective B
  · obtain ⟨W, hW, mW, fW, G, hi, hr, _⟩ := expand (T^n) E L (1/7) hinj H
      (fun j hj x => by rw [← pow_mul]; exact obs j hj x)
    exact le_trans (min_le_right _ _) (hr ▸ LinearMap.finrank_le_finrank_of_injective hi :
      (H+1)*finrank ℚ U ≤ finrank ℚ V)
  · rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot'] at hinj
    push Not at hinj
    obtain ⟨x,hx,hne⟩ := hinj
    change (T^n) x - (1/7 : ℚ) • x = 0 at hx
    exact le_trans (min_le_left _ _) (full_lower T hn hne (sub_eq_zero.mp hx))

/-- Physical state count, with the mass direction restored by rank-nullity.
The observer may be tested on the two independent differences of coarse inputs. -/
theorem states (T : End ℚ V) (E : U →ₗ[ℚ] V) (L : V →ₗ[ℚ] U)
    (u : U →ₗ[ℚ] ℚ) (v : V →ₗ[ℚ] ℚ) (dim : finrank ℚ U = 3)
    (onto : Function.Surjective u)
    (ht : ∀ x, v (T x) = v x) (he : ∀ x, v (E x) = u x) (hl : ∀ x, u (L x) = v x)
    {n : ℕ} (hn : 0 < n) (H : ℕ)
    (obs : ∀ j ≤ H, ∀ x, u x = 0 → L ((T^(n*j)) (E x)) = (1/7 : ℚ)^j • x) :
    min (max 3 (n+1)) (2*H+3) ≤ finrank ℚ V := by
  have onto' : Function.Surjective v := by
    intro z
    obtain ⟨x,hx⟩ := onto z
    exact ⟨E x, (he x).trans hx⟩
  have du := u.finrank_range_add_finrank_ker
  have dv := v.finrank_range_add_finrank_ker
  rw [LinearMap.range_eq_top.mpr onto, finrank_top, finrank_self, dim] at du
  rw [LinearMap.range_eq_top.mpr onto', finrank_top, finrank_self] at dv
  let A : End ℚ v.ker := T.restrict (fun x hx => (ht x).trans hx)
  let F : u.ker →ₗ[ℚ] v.ker := E.restrict (fun x hx => (he x).trans hx)
  let G : v.ker →ₗ[ℚ] u.ker := L.restrict (fun x hx => (hl x).trans hx)
  have pow_res (i : ℕ) (x : v.ker) : ((A^i) x).val = (T^i) x.val := by
    induction i with
    | zero => simp
    | succ i ih =>
      rw [pow_succ', pow_succ', mul_apply_eq_comp, mul_apply_eq_comp]
      exact congrArg T ih
  have ho (j : ℕ) (hj : j ≤ H) (x : u.ker) :
      G ((A^(n*j)) (F x)) = (1/7 : ℚ)^j • x := by
    apply Subtype.ext
    change L ((A^(n*j)) (F x)).val = (1/7 : ℚ)^j • x.val
    rw [pow_res]
    exact obs j hj x.val x.property
  have hi : Function.LeftInverse G F := fun x => by simpa using ho 0 (Nat.zero_le _) x
  have ds := LinearMap.finrank_le_finrank_of_injective hi.injective
  have b := horizon_lower A F G hn H ho
  rw [show finrank ℚ u.ker = 2 by omega] at b
  omega

/-- Full return on contrasts gives the unrestricted exact lower bound at every n. -/
theorem full_states (T : End ℚ V) (E : U →ₗ[ℚ] V) (L : V →ₗ[ℚ] U)
    (u : U →ₗ[ℚ] ℚ) (v : V →ₗ[ℚ] ℚ) (dim : finrank ℚ U = 3)
    (onto : Function.Surjective u)
    (ht : ∀ x, v (T x) = v x) (he : ∀ x, v (E x) = u x) (hl : ∀ x, u (L x) = v x)
    {n : ℕ} (hn : 0 < n) (split : ∀ x, L (E x) = x)
    (ret : ∀ x, u x = 0 → (T^n) (E x) = (1/7 : ℚ) • E x) :
    max 3 (n+1) ≤ finrank ℚ V := by
  have h (j : ℕ) (_ : j ≤ n) (x : U) (hx : u x = 0) :
      L ((T^(n*j)) (E x)) = (1/7 : ℚ)^j • x := by
    rw [pow_mul]
    suffices a : ((T^n)^j) (E x) = (1/7 : ℚ)^j • E x by rw [a, map_smul, split]
    clear ‹j ≤ n›
    induction j with
    | zero => simp
    | succ i ih => rw [pow_succ', mul_apply_eq_comp, ih, map_smul, ret x hx, smul_smul, pow_succ]
  have b := states T E L u v dim onto ht he hl hn n h
  omega

end ATF.Dimension
