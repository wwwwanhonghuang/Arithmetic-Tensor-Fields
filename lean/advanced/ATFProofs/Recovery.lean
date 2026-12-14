import ATFProofs.Dyadic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

/-! VII. The calibrated experiment with exact residues of the three pair
powers and the total power, and independent bounded real errors. -/
namespace ATF.Recovery
open ATF.Dyadic

noncomputable def corr (n : ℕ) : ℝ := (1/7 : ℝ)^n

def overlap (k : ℕ) (ε : ℝ) (a b : ℕ) : Prop :=
  (7 : ZMod (2^k))^a = 7^b ∧ ∃ y : ℝ, |y-corr a| ≤ ε ∧ |y-corr b| ≤ ε

def legal (D a b c : ℕ) : Prop :=
  0 < a ∧ 0 < b ∧ 0 < c ∧ a+b ≤ D ∧ a+c ≤ D ∧ b+c ≤ D

def identifies (D k : ℕ) (ε : ℝ) : Prop :=
  ∀ a b c u v w, legal D a b c → legal D u v w →
    overlap k ε (a+b) (u+v) → overlap k ε (a+c) (u+w) → overlap k ε (b+c) (v+w) →
    (7 : ZMod (2^k))^(a+b+c) = 7^(u+v+w) → a = u ∧ b = v ∧ c = w

theorem decreasing {a b : ℕ} (h : a ≤ b) : corr b ≤ corr a :=
  pow_le_pow_of_le_one (by norm_num) (by norm_num) h

private theorem gap {a b D k : ℕ} (ha : 2 ≤ a) (hab : a < b) (hd : b ≤ D)
    (same : (7 : ZMod (2^k))^a = 7^b) :
    period k + 2 ≤ D ∧ corr (D-period k) - corr D ≤ corr a - corr b := by
  let m := period k
  have h : m ≤ b-a := Nat.le_of_dvd (by omega)
    ((Nat.modEq_iff_dvd' hab.le).mp ((residues _ _ _).mp same))
  have diff (i : ℕ) (hi : m ≤ i) : corr (i-m) - corr i = corr (i-m) * (1-corr m) := by
    have eq : corr (i-m) * corr m = corr i := by
      unfold corr
      rw [← pow_add, Nat.sub_add_cancel hi]
    rw [mul_sub, mul_one, eq]
  have low := decreasing (show a ≤ b-m by omega)
  have ge := decreasing (show b-m ≤ D-m by omega)
  have hn : 0 ≤ 1-corr m := sub_nonneg.mpr (pow_le_one₀ (by norm_num) (by norm_num))
  change m+2 ≤ D ∧ corr (D-m) - _ ≤ _
  refine ⟨by omega, ?_⟩
  rw [diff D (by omega)]
  exact (mul_le_mul_of_nonneg_right ge hn).trans
    (by rw [← diff b (by omega)]; linarith)

theorem overlap_symm {a b k : ℕ} {ε : ℝ} (h : overlap k ε a b) : overlap k ε b a :=
  ⟨h.1.symm, by obtain ⟨y,ha,hb⟩ := h.2; exact ⟨y,hb,ha⟩⟩

/-- Strict inequality is necessary. Equality allows a common midpoint. -/
theorem sharp (D k : ℕ) (ε : ℝ) (he : 0 ≤ ε) :
    identifies D k ε ↔ D < period k + 2 ∨
      2*ε < corr (D-period k) - corr D := by
  constructor
  · intro id
    by_contra! bad
    obtain ⟨hd,wide⟩ := bad
    let m := period k
    have pm : 0 < m := by unfold m period; split <;> positivity
    have lo : m+2 ≤ D := hd
    let b := (D-m)/2
    let a := D-m-b
    let c := b+m
    have op : overlap k ε (D-m) D := by
      refine ⟨(residues _ _ _).mpr ((Nat.modEq_iff_dvd' (by omega)).mpr ?_), ?_⟩
      · rw [show D-(D-m) = m by omega]
      · change corr (D-m) - corr D ≤ 2*ε at wide
        have ord := decreasing (show D-m ≤ D by omega)
        refine ⟨(corr (D-m) + corr D)/2, ?_, ?_⟩ <;> rw [abs_le] <;> constructor <;> linarith
    have ab : a+b = D-m := by omega
    have ac : a+c = D := by omega
    have same : overlap k ε (b+c) (c+b) := by
      rw [Nat.add_comm c b]
      exact ⟨rfl, corr (b+c), by simpa using he, by simpa using he⟩
    have eq := id a b c a c b (by unfold legal; omega) (by unfold legal; omega)
      (by rw [ab,ac]; exact op) (by rw [ab,ac]; exact overlap_symm op) same
      (by rw [show a+b+c = a+c+b by omega])
    omega
  · intro good a b c u v w hl hr h1 h2 h3 _
    have apart (x y : ℕ) (hx : 2 ≤ x) (hy : y ≤ D) (lt : x < y) (h : overlap k ε x y) : False := by
      obtain ⟨fit,g⟩ := gap hx lt hy h.1
      obtain ⟨z,hz,ht⟩ := h.2
      rw [abs_le] at hz ht
      rcases good with short|tight
      · omega
      · linarith
    have unique (x y : ℕ) (h : overlap k ε x y) (hx : 2 ≤ x ∧ x ≤ D)
        (hy : 2 ≤ y ∧ y ≤ D) : x = y :=
      le_antisymm (le_of_not_gt (fun lt => apart y x hy.1 hx.2 lt (overlap_symm h)))
        (le_of_not_gt (fun lt => apart x y hx.1 hy.2 lt h))
    unfold legal at hl hr
    have e := unique _ _ h1 (by omega) (by omega)
    have f := unique _ _ h2 (by omega) (by omega)
    have g := unique _ _ h3 (by omega) (by omega)
    omega

abbrev Label := ZMod 3
def tag (x : Label) : ℤ := if x = 0 then 2 else -1

private theorem pair_tag : ∀ x y : Label,
    tag x*tag y + tag (x+1)*tag (y+1) + tag (x+2)*tag (y+2) = 3*tag (x-y) := by decide

private theorem triple_tag : ∀ x y z : Label,
    tag x*tag y*tag z + tag (x+1)*tag (y+1)*tag (z+1) +
    tag (x+2)*tag (y+2)*tag (z+2) = 3*tag (x+y+z) := by decide

variable {R : Type} [CommRing R]

def expanded (a b c d : R) (x y z : Label) : R :=
  1 + tag (x-y)*a + tag (x-z)*b + tag (y-z)*c + tag (x+y+z)*d

def arm (t : R) (x : Label) : R := 1 + tag x * t

/-- Three unnormalized products sum to 81 times the joint probability. -/
theorem center (a b c : R) (x y z : Label) :
    arm a x * arm b y * arm c z +
    arm a (x+1) * arm b (y+1) * arm c (z+1) +
    arm a (x+2) * arm b (y+2) * arm c (z+2) =
      3 * expanded (a*b) (a*c) (b*c) (a*b*c) x y z := by
  have single (i : Label) : (tag i : R) + tag (i+1) + tag (i+2) = 0 := by
    have e := congrArg (Int.cast (R := R)) ((show ∀ j : Label, tag j + tag (j+1) + tag (j+2) = 0 by decide) i)
    push_cast at e; exact e
  have pair (i j : Label) : (tag i : R)*tag j + (tag (i+1) : R)*tag (j+1) +
      (tag (i+2) : R)*tag (j+2) = 3*tag (i-j) := by
    have e := congrArg (Int.cast (R := R)) (pair_tag i j)
    push_cast at e; exact e
  have e := congrArg (Int.cast (R := R)) (triple_tag x y z)
  push_cast at e
  unfold arm expanded
  linear_combination a * single x + b * single y + c * single z +
    a*b * pair x y + a*c * pair x z + b*c * pair y z + a*b*c * e

theorem separate (h : IsUnit (3 : R)) (a b c d u v w t : R) :
    expanded a b c d = expanded u v w t ↔ a = u ∧ b = v ∧ c = w ∧ d = t := by
  constructor
  · intro H
    let F := fun x y z => congrFun (congrFun (congrFun H x) y) z
    have A := F 0 0 1
    have B := F 0 1 0
    have C := F 1 0 0
    have D := F 0 1 2
    have t0 : tag 0 = 2 := by decide
    have t1 : tag 1 = -1 := by decide
    norm_num [expanded, t0, t1, show tag (-1) = -1 by decide, show tag (-2) = -1 by decide,
      show tag 3 = 2 by decide] at A B C D
    refine ⟨h.mul_left_cancel ?_, h.mul_left_cancel ?_, h.mul_left_cancel ?_, ?_⟩
    · linear_combination -B - C - D
    · linear_combination -A - C - D
    · linear_combination -A - B - D
    · apply h.mul_left_cancel
      linear_combination -A - B - C
  · rintro ⟨rfl,rfl,rfl,rfl⟩; rfl

def scaled (z : R) (a b c : ℕ) :=
  expanded (z^(a+b)) (z^(a+c)) (z^(b+c)) (z^(a+b+c))

theorem residue_table {k : ℕ} {z : ZMod (2^k)} (hz : 7*z=1) (a b c u v w : ℕ) :
    scaled z a b c = scaled z u v w ↔
      (7 : ZMod (2^k))^(a+b) = 7^(u+v) ∧
      (7 : ZMod (2^k))^(a+c) = 7^(u+w) ∧
      (7 : ZMod (2^k))^(b+c) = 7^(v+w) ∧
      (7 : ZMod (2^k))^(a+b+c) = 7^(u+v+w) := by
  have unit : IsUnit (3 : ZMod (2^k)) := by
    simpa using (ZMod.isUnit_iff_coprime 3 (2^k)).mpr
      ((show Nat.Coprime 3 2 by decide).pow_right k)
  have cancel (x y : ZMod (2^k)) (h : x*y=1) (i j : ℕ) (e : x^i=x^j) : y^i=y^j := by
    have hu := (IsUnit.mul_iff.mp (show IsUnit (x*y) by rw [h]; exact isUnit_one)).1
    apply (hu.pow i).mul_left_cancel
    rw [← mul_pow, h, one_pow, e, ← mul_pow, h, one_pow]
  have eq (i j : ℕ) : z^i = z^j ↔ (7 : ZMod (2^k))^i = 7^j :=
    ⟨cancel z 7 ((mul_comm _ _).trans hz) i j, cancel 7 z hz i j⟩
  simp only [scaled, separate unit, eq]

end ATF.Recovery
