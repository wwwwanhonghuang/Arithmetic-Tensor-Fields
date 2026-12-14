import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Module

/-! D2. A direct argument over Z/4, using the subgroup of vectors killed by two.
No notion of field rank over the residue ring is required. -/
namespace ATF.Mixed
open Module
abbrev V (ι : Type) := ι → ZMod 4
variable {ι : Type}
abbrev Op (ι : Type) := End (ZMod 4) (V ι)

private theorem four (x : V ι) : x+x+(x+x) = 0 := by
  funext i
  exact (show ∀ z : ZMod 4, z+z+(z+z) = 0 by decide) (x i)

/-- Squaring behaves as in characteristic two on y if (1-T)y is killed by two. -/
theorem shifted (T : Op ι) (a : ℕ) (y : V ι) (hy : (1-T) (y+y) = 0) :
    ((1-T : Op ι)^(2^a : ℕ)) y = y - (T^(2^a)) y := by
  induction a generalizing y with
  | zero => simp
  | succ a ih =>
    let N : Op ι := 1-T
    let m : ℕ := 2^a
    have kill : (N^m) (y+y) = 0 := by
      obtain ⟨j,hj⟩ := Nat.exists_eq_succ_of_ne_zero (show m ≠ 0 by unfold m; positivity)
      rw [hj, pow_succ, mul_apply_eq_comp, show N (y+y) = 0 from hy, map_zero]
    have hz : (N^m) y + (N^m) y = 0 := by rw [← map_add, kill]
    rw [pow_succ, Nat.mul_two, pow_add, pow_add T, mul_apply_eq_comp, mul_apply_eq_comp]
    rw [ih _ (by rw [hz, map_zero]), ih y hy, map_sub]
    have h : (T^m) (y - (T^m) y) + (T^m) (y - (T^m) y) = 0 := by
      rw [← map_add, ← ih y hy, hz, map_zero]
    rw [map_sub] at h
    change y - (T^m) y - ((T^m) y - (T^m) ((T^m) y)) = y - (T^m) ((T^m) y)
    conv_rhs => rw [← sub_zero (y - _), ← h]
    abel

private theorem last_primitive (T : Op ι) (m b : ℕ) (v : V ι) (hv : v+v ≠ 0)
    (ret : (T^m) v = -v) (kill : ((1-T)^b) (v+v) = 0) :
    ∃ y, y+y ≠ 0 ∧ (T^m) y = -y ∧ (1-T) (y+y) = 0 := by
  induction b generalizing v with
  | zero => simp [hv] at kill
  | succ b ih =>
    by_cases h : (1-T) (v+v) = 0
    · exact ⟨v,hv,ret,h⟩
    rw [pow_succ, mul_apply_eq_comp] at kill
    rw [map_add] at h kill
    refine ih ((1-T) v) h ?_ kill
    have comm : Commute (T^m) (1-T) :=
      (Commute.one_right _).sub_right (Commute.self_pow T m).symm
    rw [← mul_apply_eq_comp, comm.eq, mul_apply_eq_comp, ret, map_neg]

/-- Encode independent bits on a nilpotent chain, with all outputs killed by two. -/
private theorem chain (N : Op ι) (n : ℕ) (x : V ι) (even : x+x = 0)
    (nz : (N^n) x ≠ 0) (stop : (N^(n+1)) x = 0) :
    ∃ f : (Fin (n+1) → Bool) → V ι, Function.Injective f ∧
      ∀ b, f b + f b = 0 ∧ (N^(n+1)) (f b) = 0 := by
  induction n generalizing x with
  | zero =>
    rw [pow_zero, one_apply_eq_self] at nz
    refine ⟨fun b => if b 0 then x else 0, ?_, ?_⟩
    · intro b c e
      funext i
      have : i = 0 := by omega
      rw [this]
      cases hb : b 0 <;> cases hc : c 0 <;> simp_all
    · intro b
      rw [show 0+1 = 1 by rfl, pow_one] at stop
      cases hb : b 0 <;> simp [hb,even,stop]
  | succ n ih =>
    obtain ⟨g,hg,bounds⟩ := ih (N x) (by rw [← map_add, even, map_zero])
      (by rwa [← mul_apply_eq_comp, ← pow_succ])
      (by rwa [← mul_apply_eq_comp, ← pow_succ])
    let f := fun b : Fin (n+2) → Bool => (if b 0 then x else 0) + g (Fin.tail b)
    have top (b) : (N^(n+1)) (f b) = if b 0 then (N^(n+1)) x else 0 := by
      rw [show f b = _ from rfl, map_add, (bounds _).2, add_zero]
      split <;> simp
    refine ⟨f,?_,?_⟩
    · intro b c e
      have heads : b 0 = c 0 := by
        have he := congrArg (N^(n+1)) e
        rw [top, top] at he
        cases hb : b 0 <;> cases hc : c 0 <;> simp_all
      unfold f at e
      rw [heads] at e
      have tails := hg (add_left_cancel e)
      exact (Fin.cons_self_tail b).symm.trans (by rw [heads, tails, Fin.cons_self_tail])
    · intro b
      constructor
      · unfold f
        rw [add_add_add_comm, (bounds _).1, add_zero]
        split <;> simp [even]
      · rw [pow_succ', mul_apply_eq_comp, top]
        split
        · rwa [← mul_apply_eq_comp, ← pow_succ']
        · exact map_zero _

theorem mixed_lower [Fintype ι] (T : Op ι) (a s : ℕ) (v : V ι)
    (prim : v+v ≠ 0) (ret : (T^(s*2^a)) v = -v) : 2^a ≤ Fintype.card ι := by
  classical
  rw [pow_mul] at ret
  let B := T^s
  let N : Op ι := 1-B
  have k : (N^(2^a)) (v+v) = 0 := by
    rw [shifted B a (v+v) (by rw [four, map_zero]), map_add, show (B^(2^a)) v = -v from ret]
    rw [← neg_add, sub_neg_eq_add, four]
  obtain ⟨y,hy,hr,last⟩ := last_primitive B _ _ v prim ret k
  have top : (N^(2^a)) y ≠ 0 := by
    rw [shifted B a y last, hr, sub_neg_eq_add]; exact hy
  have stop : (N^(2^a)) (N y) = 0 := by
    rw [← mul_apply_eq_comp, ← pow_succ, pow_succ', mul_apply_eq_comp,
      shifted B a y last, hr, sub_neg_eq_add]; exact last
  obtain ⟨n,hn⟩ := Nat.exists_eq_succ_of_ne_zero (show 2^a ≠ 0 by positivity)
  rw [hn, pow_succ, mul_apply_eq_comp] at top
  rw [hn] at stop ⊢
  obtain ⟨f,hf,ev⟩ := chain N n (N y) (by rw [← map_add]; exact last) top stop
  let mark := fun b i => decide (f b i = 0)
  have inj : Function.Injective mark := by
    intro b c h
    apply hf
    funext i
    exact (show ∀ x z : ZMod 4, x+x = 0 → z+z = 0 →
      decide (x = 0) = decide (z = 0) → x = z by decide)
      _ _ (congrFun (ev b).1 i) (congrFun (ev c).1 i) (congrFun h i)
  have count := Fintype.card_le_of_injective _ inj
  rw [Fintype.card_fun, Fintype.card_fun, Fintype.card_fin, Fintype.card_bool] at count
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp count

end ATF.Mixed
