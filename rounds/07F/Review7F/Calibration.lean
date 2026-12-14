import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Binary observations with a bound on the odd denominator.
   Expectations are on ordered strings, including randomized decisions
   specified by their conditional probability at a terminal string. -/
namespace ATF.Round7F.Calibration

def mean : ℕ → ℚ → (List Bool → ℚ) → ℚ
  | 0, _, f => f []
  | n+1, p, f => p * mean n p (fun l => f (true :: l)) +
                  (1-p) * mean n p (fun l => f (false :: l))

theorem affine (n : ℕ) (p a b : ℚ) (f : List Bool → ℚ) :
    mean n p (fun l => a * f l + b) = a * mean n p f + b := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih =>
    rw [mean, mean, ih (fun l => f (true :: l)), ih (fun l => f (false :: l))]
    ring

theorem monotone (n : ℕ) (p : ℚ) (hp : 0 ≤ p) (hu : p ≤ 1)
    (f g : List Bool → ℚ) (h : ∀ l, f l ≤ g l) : mean n p f ≤ mean n p g := by
  induction n generalizing f g with
  | zero => exact h []
  | succ n ih =>
    rw [mean, mean]
    exact add_le_add (mul_le_mul_of_nonneg_left (ih _ _ (fun l => h (true :: l))) hp)
      (mul_le_mul_of_nonneg_left (ih _ _ (fun l => h (false :: l))) (sub_nonneg.mpr hu))

def excess (p q : ℚ) : ℚ := (q-p)^2 / (p*(1-p))

theorem one_step (p q a b : ℚ) (hp : 0 < p) (hu : p < 1) :
    (q*a + (1-q)*b)^2 ≤ (1 + excess p q) * (p*a^2 + (1-p)*b^2) := by
  have hv : 0 < 1 - p := sub_pos.mpr hu
  have ident :
      (1 + excess p q) * (p*a^2 + (1-p)*b^2) - (q*a + (1-q)*b)^2 =
        (p*(1-q)*a - (1-p)*q*b)^2 / (p*(1-p)) := by
    unfold excess
    field_simp
    ring
  apply sub_nonneg.mp
  rw [ident]
  positivity

theorem product_bound (n : ℕ) (p q : ℚ) (hp : 0 < p) (hu : p < 1)
    (f : List Bool → ℚ) :
    (mean n q f)^2 ≤ (1 + excess p q)^n * mean n p (fun l => (f l)^2) := by
  have hv : 0 < 1 - p := sub_pos.mpr hu
  have hx : 0 ≤ excess p q := by unfold excess; positivity
  induction n generalizing f with
  | zero => simp [mean]
  | succ n ih =>
    rw [mean, mean]
    apply le_trans (one_step p q _ _ hp hu)
    have h := add_le_add
      (mul_le_mul_of_nonneg_left (ih (fun l => f (true :: l))) hp.le)
      (mul_le_mul_of_nonneg_left (ih (fun l => f (false :: l))) hv.le)
    exact le_trans (mul_le_mul_of_nonneg_left h (by positivity : 0 ≤ 1 + excess p q))
      (by rw [pow_succ]; exact le_of_eq (by ring))

theorem growing (n : ℕ) (x : ℚ) (hx : 0 ≤ x) :
    (1 - n*x) * (1+x)^n ≤ 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.cast_succ, pow_succ]
    have hn : 0 ≤ (n+1:ℚ)*x^2*(1+x)^n := by positivity
    linarith only [ih, hn]

theorem necessary (n : ℕ) (p q : ℚ) (hp : 0 < p) (hu : p < 1)
    (f : List Bool → ℚ) (box : ∀ l, 0 ≤ f l ∧ f l ≤ 1)
    (falsePos : mean n p f ≤ 1/3) (power : 2/3 ≤ mean n q f) :
    p*(1-p) ≤ 3*n*(q-p)^2 := by
  have hv : 0 < 1 - p := sub_pos.mpr hu
  have hx : 0 ≤ excess p q := by unfold excess; positivity
  let g := fun l => 3 * f l + 1
  have upper : mean n p (fun l => (g l)^2) ≤ 6 := by
    apply le_trans (monotone n p hp.le hu.le _ (fun l => 15 * f l + 1) ?_)
    · rw [affine]; linarith
    intro l
    have h := mul_nonneg (box l).1 (sub_nonneg.mpr (box l).2)
    unfold g
    linarith
  have lower : 3 ≤ mean n q g := by unfold g; rw [affine]; linarith
  have h := (product_bound n p q hp hu g).trans
    (mul_le_mul_of_nonneg_left upper (by positivity))
  have big : (3:ℚ)/2 ≤ (1 + excess p q)^n := by nlinarith only [h, lower]
  by_contra! hsmall
  have lt : (n:ℚ) * excess p q < 1/3 := by
    unfold excess
    rw [← mul_div_assoc, div_lt_iff₀ (by positivity)]
    linarith
  have bad := mul_le_mul_of_nonneg_left big (by linarith : 0 ≤ 1 - n*excess p q)
  linarith only [lt, bad, growing n _ hx]

/- Mean square loss and a uniform test for a separated finite grid. -/
def count : List Bool → ℚ
  | [] => 0
  | true :: l => 1 + count l
  | false :: l => count l

theorem count_mean (n : ℕ) (p : ℚ) : mean n p count = n*p := by
  induction n with
  | zero => simp [mean, count]
  | succ n ih =>
    rw [mean]
    simp only [count]
    rw [show (fun l => 1 + count l) = (fun l => 1 * count l + 1) from
      funext (fun _ => by ring), affine, ih, Nat.cast_succ]
    ring

theorem linear (n : ℕ) (p : ℚ) (f g : List Bool → ℚ) :
    mean n p (fun l => f l + g l) = mean n p f + mean n p g := by
  induction n generalizing f g with
  | zero => rfl
  | succ n ih =>
    rw [mean, mean, mean, ih (fun l => f (true :: l)) (fun l => g (true :: l)),
      ih (fun l => f (false :: l)) (fun l => g (false :: l))]
    ring

theorem shifted (n : ℕ) (p a : ℚ) :
    mean n p (fun l => (a + count l)^2) =
    mean n p (fun l => (count l)^2) + 2*a * (n*p) + a^2 := by
  rw [show (fun l => (a + count l)^2) =
      (fun l => (count l)^2 + (2*a*count l + a^2)) from funext (fun _ => by ring),
      linear n p (fun l => (count l)^2) (fun l => 2*a*count l + a^2), affine, count_mean]
  ring

theorem count_square (n : ℕ) (p : ℚ) :
    mean n p (fun l => (count l)^2) = (n*p)^2 + n*p*(1-p) := by
  induction n with
  | zero => simp [mean, count]
  | succ n ih =>
    rw [mean]
    simp only [count]
    rw [shifted, ih, Nat.cast_succ]
    ring

theorem centered (n : ℕ) (p : ℚ) :
    mean n p (fun l => (-(n*p) + count l)^2) = n*p*(1-p) := by
  rw [shifted, count_square]
  ring

/- On an error, the true grid point is at least half a gap away.
   err accepts any values in [0,1], e.g. conditional error on a tie. -/
theorem sufficient (n : ℕ) (p d : ℚ) (hp : 0 ≤ p) (hu : p ≤ 1) (hd : 0 < d)
    (large : 3 ≤ n*d^2) (err : List Bool → ℚ) (box : ∀ l, err l ≤ 1)
    (sep : ∀ l, 0 < err l → (n*d)^2 ≤ 4 * (-(n*p) + count l)^2) :
    mean n p err ≤ 1/3 := by
  have hn : 0 < (n:ℚ) := by
    by_contra! bad
    have h := mul_nonpos_of_nonpos_of_nonneg bad (sq_nonneg d)
    linarith
  have h := monotone n p hp hu (fun l => (n*d)^2 * err l + 0)
    (fun l => 4 * (-(n*p) + count l)^2 + 0) (by
      intro l
      by_cases h : 0 < err l
      · exact add_le_add_left (le_trans
          (mul_le_of_le_one_right (sq_nonneg _) (box l)) (sep l h)) _
      · have he := mul_nonpos_of_nonneg_of_nonpos (sq_nonneg ((n:ℚ)*d)) (le_of_not_gt h)
        linarith only [he, sq_nonneg (-(n*p) + count l)])
  rw [affine, affine, centered] at h
  have hpq := mul_nonneg hn.le (sq_nonneg (2*p-1))
  apply le_of_mul_le_mul_left _ (by positivity : 0 < (n*d)^2)
  linarith only [h, hpq, mul_le_mul_of_nonneg_left large hn.le]

/- The cap and known-grid witnesses have consecutive numerators. -/
theorem capped_witness (r : ℕ) (hr : 0 < r) :
    (r:ℚ)/(2*r+1) - (r-1:ℚ)/(2*r-1) = 1/((2*r+1)*(2*r-1)) := by
  have hr' : (1:ℚ) ≤ r := by exact_mod_cast hr
  have h : 0 < 2*(r:ℚ)-1 := by linarith
  have sub (x y : ℚ) (hx : x ≠ 0) (hy : y ≠ 0) :
      (r:ℚ)/x - (r-1:ℚ)/y = (r*y - (r-1:ℚ)*x)/(x*y) := by
    field_simp
  rw [sub _ _ (by positivity) h.ne']
  congr 1
  ring

theorem fixed_witness (r : ℕ) :
    (r+1:ℚ)/(2*r+1) - (r:ℚ)/(2*r+1) = 1/(2*r+1) := by
  field_simp
  ring

theorem different_digit (r : ℕ) : (r+1)%2 ≠ r%2 := by omega

theorem denominator_product (a b D : ℕ) (ha : Odd a) (hb : Odd b)
    (lt : a < b) (cap : b ≤ D) : a*b ≤ D*(D-2) := by
  obtain ⟨i, hi⟩ := ha
  obtain ⟨j, hj⟩ := hb
  rw [Nat.mul_comm a]
  exact Nat.mul_le_mul cap (by omega)

theorem separation (a b c d M : ℕ) (hb : 0 < b) (hd : 0 < d)
    (h : a*d < c*b) (bound : b*d ≤ M) :
    1/(M:ℚ) ≤ (c:ℚ)/d - (a:ℚ)/b := by
  have hm : 0 < M := lt_of_lt_of_le (Nat.mul_pos hb hd) bound
  have gap : (1:ℚ) + a*d ≤ (c:ℚ)*b := by exact_mod_cast (by omega : 1 + a*d ≤ c*b)
  have bd : (b:ℚ)*d ≤ M := by exact_mod_cast bound
  field_simp
  nlinarith only [bd, mul_le_mul_of_nonneg_right gap (Nat.cast_nonneg (α := ℚ) M)]

theorem grid_lower (n : ℕ) (p q D H : ℚ)
    (central : 2*D*p = D-1)
    (gap : (q-p)^2 * (D*H)^2 = 1)
    (stat : p*(1-p) ≤ 3*n*(q-p)^2) :
    (D^2-1)*H^2 ≤ 12*n := by
  have ident : D^2-1 = 4*D^2*p*(1-p) := by
    have h := congrArg (fun a : ℚ => a * (2*D-a)) central
    linarith
  rw [ident]
  have hw := mul_le_mul_of_nonneg_right stat (sq_nonneg (D*H))
  linarith only [hw, congrArg (fun x : ℚ => (12*n)*x) gap]

end ATF.Round7F.Calibration
