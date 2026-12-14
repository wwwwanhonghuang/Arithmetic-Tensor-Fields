import Std

/- B05. Integer representatives of the projected polynomial and its quotient.
   The input equation is (1−aY)(1−Y)h' + (a−1)h = 0 modulo m.
   No division by a coefficient index occurs. -/
namespace ATF.Round7C.ClosureSteps

/-- Coefficient n of (1−aY)h'. -/
def flux (a : Int) (h : Nat → Int) (n : Nat) : Int :=
  (n+1 : Int) * h (n+1) - a * n * h n

/-- Coefficients of the projected differential equation, including the constant. -/
def projected (m a : Int) (h : Nat → Int) : Prop :=
  m ∣ flux a h 0 + (a-1)*h 0 ∧
  ∀ n, m ∣ flux a h (n+1) - flux a h n + (a-1)*h (n+1)

/-- Coefficients of W = h(1−Y)/(1−aY), by unit-constant series division. -/
def w (a : Int) (h : Nat → Int) : Nat → Int
  | 0 => h 0
  | n+1 => a * w a h n + h (n+1) - h n

/-- Coefficient n of (1−aY)W'. -/
def step (a : Int) (h : Nat → Int) (n : Nat) : Int :=
  (n+1 : Int) * w a h (n+1) - a * n * w a h n

theorem quotient_step (a : Int) (h : Nat → Int) (n : Nat) :
    step a h (n+1) = a * step a h n +
      (flux a h (n+1) - flux a h n + (a-1)*h (n+1)) := by
  simp only [step, flux, w, Int.natCast_succ]
  grind

theorem step_vanishes {m a : Int} {h : Nat → Int} (eqn : projected m a h)
    (n : Nat) : m ∣ step a h n := by
  induction n with
  | zero =>
    have h0 : step a h 0 = flux a h 0 + (a-1)*h 0 := by
      simp only [step, flux, w, Int.natCast_zero]
      grind
    rw [h0]
    exact eqn.1
  | succ n ih =>
    rw [quotient_step]
    exact Int.dvd_add (Int.dvd_mul_of_dvd_right ih) (eqn.2 n)

theorem derivative_vanishes {m a : Int} {h : Nat → Int} (eqn : projected m a h)
    (n : Nat) : m ∣ (n : Int)*w a h n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have e : (↑(n+1 : Nat) : Int) * w a h (n+1) =
        a * (n * w a h n) + step a h n := by
      simp only [step, Int.natCast_succ]
      grind
    rw [e]
    exact Int.dvd_add (Int.dvd_mul_of_dvd_right ih) (step_vanishes eqn n)

theorem same_reduction {p a : Int} (ha : p ∣ a-1) (h : Nat → Int)
    (n : Nat) : p ∣ w a h n - h n := by
  induction n with
  | zero => simp [w]
  | succ n ih =>
    have e : w a h (n+1) - h (n+1) = (a-1) * w a h n + (w a h n - h n) := by
      rw [w]
      grind
    rw [e]
    exact Int.dvd_add (Int.dvd_mul_of_dvd_left ha) ih

/-- Partial sum through index n, including the constant coefficient. -/
def total (h : Nat → Int) : Nat → Int
  | 0 => h 0
  | n+1 => total h n + h (n+1)

theorem telescope {m a : Int} {h : Nat → Int} (eqn : projected m a h)
    (n : Nat) : m ∣ flux a h n + (a-1) * total h n := by
  induction n with
  | zero => exact eqn.1
  | succ n ih =>
    have e : flux a h (n+1) + (a-1)*total h (n+1) =
        flux a h n + (a-1)*total h n +
        (flux a h (n+1) - flux a h n + (a-1)*h (n+1)) := by
      rw [total]
      grind
    rw [e]
    exact Int.dvd_add ih (eqn.2 n)

/-- At a pair of consecutive terminal zeros, summation of the equation gives
    (a−1)h(1) = 0 mod p^k. One p factor cancels, leaving divisibility by p. -/
theorem evaluation_at_one {p k n : Nat} {a u : Int} {h : Nat → Int}
    (hp : 1 < p) (hk : 2 ≤ k) (ha : a-1 = p*u) (hu : p.Coprime u.natAbs)
    (eqn : projected (↑(p^k : Nat)) a h)
    (hn : h n = 0) (hn' : h (n+1) = 0) : (p : Int) ∣ total h n := by
  have h0 := telescope eqn n
  have h2 := Int.dvd_trans (Int.ofNat_dvd.mpr (Nat.pow_dvd_pow p hk)) h0
  have hf : flux a h n = 0 := by simp [flux, hn, hn']
  rw [hf, Int.zero_add, ha, Int.mul_assoc, Nat.pow_two, Int.natCast_mul] at h2
  have h3 := (Int.mul_dvd_mul_iff_left (a := (p : Int)) (by omega)).mp h2
  rw [Int.ofNat_dvd_left, Int.natAbs_mul] at h3
  exact Int.ofNat_dvd_left.mpr (hu.dvd_of_dvd_mul_left h3)

/-- Every nonzero residue of h must lie on a multiple of the full precision. -/
theorem support {p k : Nat} {a : Int} {h : Nat → Int}
    (prime_test : ∀ x : Nat, ¬p ∣ x → p.Coprime x)
    (ha : (p : Int) ∣ a-1) (eqn : projected (↑(p^k : Nat)) a h)
    (i : Nat) (hi : ¬(p : Int) ∣ h i) : p^k ∣ i := by
  have hw : ¬p ∣ (w a h i).natAbs := by
    intro e
    exact hi ((Int.dvd_iff_dvd_of_dvd_sub (same_reduction ha h i)).mp
      (Int.ofNat_dvd_left.mpr e))
  have hd := derivative_vanishes eqn i
  rw [Int.ofNat_dvd_left, Int.natAbs_mul, Int.natAbs_natCast] at hd
  exact ((prime_test _ hw).pow_left k).dvd_of_dvd_mul_right hd

theorem sum_before_precision {p k : Nat} {a : Int} {h : Nat → Int}
    (prime_test : ∀ x : Nat, ¬p ∣ x → p.Coprime x)
    (ha : (p : Int) ∣ a-1) (eqn : projected (↑(p^k : Nat)) a h)
    (n : Nat) (hn : n < p^k) : (p : Int) ∣ total h n - h 0 := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    have div : (p : Int) ∣ h (n+1) := by
      apply Classical.byContradiction
      intro hu
      exact (Nat.not_le_of_gt hn)
        (Nat.le_of_dvd (Nat.succ_pos n) (support prime_test ha eqn _ hu))
    rw [total, show total h n + h (n+1) - h 0 = total h n - h 0 + h (n+1) by omega]
    exact Int.dvd_add (ih (by omega)) div

/-- A projected polynomial with constant term one and coefficient cutoff Ni < d
    forces the joint dimension bound. The projection and its differential
    equation remain hypotheses here. -/
theorem projected_degree_bound {p k N d : Nat} {a u : Int} {h : Nat → Int}
    (hp : 1 < p) (prime_test : ∀ x : Nat, ¬p ∣ x → p.Coprime x)
    (hk : 2 ≤ k) (ha : a-1 = p*u) (hu : p.Coprime u.natAbs)
    (h0 : h 0 = 1) (cutoff : ∀ i, d ≤ N*i → h i = 0)
    (eqn : projected (↑(p^k : Nat)) a h) : 1 + N*p^k ≤ d := by
  apply Classical.byContradiction
  intro hlt
  have low : d ≤ N*p^k := by omega
  have hn := cutoff _ low
  have hn' := cutoff (p^k+1) (Nat.le_trans low (Nat.mul_le_mul_left N (Nat.le_succ _)))
  have hs := evaluation_at_one hp hk ha hu eqn hn hn'
  have hq : 0 < p^k := Nat.pow_pos (by omega)
  have ht := sum_before_precision prime_test ⟨u,ha⟩ eqn (p^k-1) (by omega)
  have hts : total h (p^k-1) = total h (p^k) := by
    have e : (p^k - 1) + 1 = p^k := by omega
    have t : total h (p^k - 1 + 1) = total h (p^k - 1) + h (p^k - 1 + 1) := rfl
    rw [e, hn, Int.add_zero] at t
    exact t.symm
  rw [hts, h0] at ht
  have h1 := (Int.dvd_iff_dvd_of_dvd_sub ht).mp hs
  have hp1 : p ∣ 1 := Int.ofNat_dvd_left.mp h1
  exact (Nat.not_le_of_gt hp) (Nat.le_of_dvd (by decide) hp1)

/- The two arithmetic hypotheses on a follow from a(1+p)^N = 1 modulo p^k.
   In particular, they are uniform over all integer representatives. -/
theorem inverse_linear_term (p : Int) (n : Nat) :
    p*p ∣ 1 - (1+p)^n * (1 - p*n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have e : 1 - (1+p)^(n+1) * (1 - p*(↑(n+1 : Nat))) =
        1 - (1+p)^n * (1 - p*n) + p*p * ((n+1 : Int)*(1+p)^n) := by
      rw [Int.pow_succ, Int.natCast_succ]
      grind
    rw [e]
    exact Int.dvd_add ih (Int.dvd_mul_of_dvd_left (Int.dvd_refl _))

theorem first_digit {p k N : Nat} {a : Int}
    (prime_test : ∀ x : Nat, ¬p ∣ x → p.Coprime x)
    (hk : 2 ≤ k) (hN : ¬p ∣ N)
    (inv : (↑(p^k : Nat) : Int) ∣ a*(1+p)^N-1) :
    ∃ u : Int, a-1 = p*u ∧ p.Coprime u.natAbs := by
  have ha := Int.dvd_trans (Int.ofNat_dvd.mpr (Nat.pow_dvd_pow p hk)) inv
  rw [Nat.pow_two, Int.natCast_mul] at ha
  have hb : (p : Int)*p ∣ (a-1)+p*N := by
    have e : (a-1)+p*N =
        (a*(1+p)^N-1)*(1-p*N) + a*(1-(1+p)^N*(1-p*N)) := by grind
    rw [e]
    exact Int.dvd_add (Int.dvd_mul_of_dvd_left ha)
      (Int.dvd_mul_of_dvd_right (inverse_linear_term p N))
  obtain ⟨t,ht⟩ := hb
  refine ⟨p*t-N, ?_, prime_test _ ?_⟩
  · rw [Int.mul_sub, ← Int.mul_assoc]
    omega
  · intro hu
    have hdiv : (p : Int) ∣ (p:Int)*t :=
      Int.dvd_mul_of_dvd_left (Int.dvd_refl _)
    exact hN (Int.ofNat_dvd.mp ((Int.dvd_iff_dvd_of_dvd_sub
      (Int.ofNat_dvd_left.mpr hu)).mp hdiv))

/-- Coefficient j of (1−aX^N) XH'. For j < N the shifted term vanishes. -/
def sparseFlux (N : Nat) (a : Int) (H : Nat → Int) (j : Nat) : Int :=
  j*H j - a*(↑(j-N : Nat))*H (j-N)

/-- Coefficients at j+N of
    (1−X^N)(1−aX^N) XH' + N(a−1)X^N H, for j ≥ 0. -/
def cleared (m : Int) (N : Nat) (a : Int) (H : Nat → Int) : Prop :=
  ∀ j, m ∣ sparseFlux N a H (j+N) - sparseFlux N a H j + N*(a-1)*H j

theorem sparse_flux_scaling (N : Nat) (a : Int) (H : Nat → Int) (n : Nat) :
    sparseFlux N a H (N*n+N) =
      (N : Int) * flux a (fun i => H (N*i)) n := by
  simp only [sparseFlux, flux, Nat.add_sub_cancel, Nat.mul_add, Nat.mul_one,
    Int.natCast_add, Int.natCast_mul]
  grind

theorem cancel_spacing {p k N : Nat} {t : Int} (hN : p.Coprime N)
    (hm : (↑(p^k : Nat) : Int) ∣ N*t) : (↑(p^k : Nat) : Int) ∣ t := by
  rw [Int.ofNat_dvd_left, Int.natAbs_mul, Int.natAbs_natCast] at hm
  exact Int.ofNat_dvd_left.mpr ((hN.pow_left k).dvd_of_dvd_mul_left hm)

theorem projection {p k N : Nat} {a : Int} {H : Nat → Int} (hN : p.Coprime N)
    (identity : cleared (↑(p^k : Nat)) N a H) :
    projected (↑(p^k : Nat)) a (fun i => H (N*i)) := by
  constructor
  · have hz : sparseFlux N a H (N*0) = 0 := by simp [sparseFlux]
    have hh := identity (N*0)
    rw [sparse_flux_scaling, hz, Int.sub_zero, Int.mul_assoc, ← Int.mul_add] at hh
    exact cancel_spacing hN hh
  · intro n
    have hh := identity (N*(n+1))
    rw [sparse_flux_scaling, Nat.mul_succ N n, sparse_flux_scaling,
      ← Int.mul_sub, Int.mul_assoc, ← Int.mul_add, ← Nat.mul_succ N n] at hh
    exact cancel_spacing hN hh

/-- B05 lower bound directly from the cleared residual trace equation for H.
    Matrix-to-equation and existence of the matching upper construction
    remain separate obligations. -/
theorem cleared_degree_bound {p k N d : Nat} {a : Int} {H : Nat → Int}
    (hp : 1 < p) (prime_test : ∀ x : Nat, ¬p ∣ x → p.Coprime x)
    (hk : 2 ≤ k) (hN : ¬p ∣ N)
    (inv : (↑(p^k : Nat) : Int) ∣ a*(1+p)^N-1)
    (h0 : H 0 = 1) (cutoff : ∀ j, d ≤ j → H j = 0)
    (identity : cleared (↑(p^k : Nat)) N a H) : 1 + N*p^k ≤ d := by
  obtain ⟨u,ha,hu⟩ := first_digit prime_test hk hN inv
  exact projected_degree_bound hp prime_test hk ha hu
    (by simpa using h0) (fun i hi => cutoff (N*i) hi)
    (projection (prime_test _ hN) identity)

/- A second route starts one step earlier, with the product of H and the
   residual trace series sampled on the N-spaced coefficients. -/

/-- Geometric convolution g_n(t) = sum_{r=1}^n t^r h_{n-r}. -/
def geometric (t : Int) (h : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => t * (geometric t h n + h n)

/-- Coefficients at X^(N*n) in X H' + H times the residual trace series.
    The residual trace is N(a^r−1) at length N*r (r positive), zero elsewhere. -/
def traceSamples (m : Int) (N : Nat) (a : Int) (H : Nat → Int) : Prop :=
  ∀ n : Nat, m ∣ (↑(N*n : Nat))*H (N*n) +
    N*(geometric a (fun i => H (N*i)) n - geometric 1 (fun i => H (N*i)) n)

/-- Cancellation of N after sampling. -/
theorem sampled_equation {p k N : Nat} {a : Int} {H : Nat → Int}
    (hN : p.Coprime N) (samples : traceSamples (↑(p^k : Nat)) N a H) (n : Nat) :
    (↑(p^k : Nat) : Int) ∣ n*H (N*n) +
      (geometric a (fun i => H (N*i)) n - geometric 1 (fun i => H (N*i)) n) := by
  have he := samples n
  rw [Int.natCast_mul, Int.mul_assoc, ← Int.mul_add] at he
  exact cancel_spacing hN he

theorem first_difference {m a : Int} {h : Nat → Int}
    (samples : ∀ n : Nat, m ∣ n*h n + (geometric a h n - geometric 1 h n))
    (n : Nat) :
    m ∣ flux a h n + (a-1)*geometric 1 h (n+1) := by
  have e : flux a h n + (a-1)*geometric 1 h (n+1) =
      (↑(n+1 : Nat))*h (n+1) + (geometric a h (n+1) - geometric 1 h (n+1)) -
        a*(n*h n + (geometric a h n - geometric 1 h n)) := by
    simp only [flux, geometric, Int.natCast_succ]
    grind
  rw [e]
  exact Int.dvd_sub (samples (n+1)) (Int.dvd_mul_of_dvd_right (samples n))

theorem second_difference {m a : Int} {h : Nat → Int}
    (samples : ∀ n : Nat, m ∣ n*h n + (geometric a h n - geometric 1 h n)) :
    projected m a h := by
  constructor
  · simpa only [geometric, Int.zero_add, Int.one_mul] using first_difference samples 0
  · intro n
    have e : flux a h (n+1) - flux a h n + (a-1)*h (n+1) =
        (flux a h (n+1) + (a-1)*geometric 1 h (n+1+1)) -
        (flux a h n + (a-1)*geometric 1 h (n+1)) := by
      rw [geometric.eq_2 1 h (n+1)]
      grind
    rw [e]
    exact Int.dvd_sub (first_difference samples (n+1)) (first_difference samples n)

/-- Joint lower bound from the sampled convolution alone. No constraint on
    the coefficients outside the sampled progression is used beyond the cutoff. -/
theorem trace_degree_bound {p k N d : Nat} {a : Int} {H : Nat → Int}
    (hp : 1 < p) (prime_test : ∀ x : Nat, ¬p ∣ x → p.Coprime x)
    (hk : 2 ≤ k) (hN : ¬p ∣ N)
    (inv : (↑(p^k : Nat) : Int) ∣ a*(1+p)^N-1)
    (h0 : H 0 = 1) (cutoff : ∀ j, d ≤ j → H j = 0)
    (samples : traceSamples (↑(p^k : Nat)) N a H) : 1 + N*p^k ≤ d := by
  obtain ⟨u,ha,hu⟩ := first_digit prime_test hk hN inv
  have proj : projected (↑(p^k : Nat)) a (fun i => H (N*i)) :=
    second_difference (sampled_equation (prime_test _ hN) samples)
  exact projected_degree_bound hp prime_test hk ha hu
    (by simpa using h0) (fun i hi => cutoff (N*i) hi) proj

/-- At k=1 the constant H=1 fits all sampled coefficients in the ternary
    spacing example even though the higher-precision formula would give 7. -/
theorem one_digit_control :
    let H : Nat → Int := fun j => if j = 0 then 1 else 0
    (2 : Int) ∣ 1*(1+2)^3-1 ∧ H 0 = 1 ∧ (∀ j, 1 ≤ j → H j = 0) ∧
    traceSamples 2 3 1 H ∧ ¬1 + 3*2^1 ≤ (1 : Nat) := by
  dsimp
  refine ⟨by decide, by decide, fun j hj => ?_, ?_, by decide⟩
  · simp [show j ≠ 0 by omega]
  · intro n
    by_cases hn : 3*n = 0
    · simp [hn]
    · simp [hn]

end ATF.Round7C.ClosureSteps
