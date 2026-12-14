import Std

/-!
Binary arithmetic in the basis (1, X, X²) of 𝔽₂[X]/(X³+X+1).
The columns under test are 1, Xⁿ, X²ⁿ. Each Bool is one coefficient.
This checks the modular basis step of the interpolation argument in III.
-/

namespace ATF.Review.Time

abbrev Triple := Bool × Bool × Bool

def one : Triple := (true, false, false)
def zero : Triple := (false, false, false)

def plus (v w : Triple) : Triple :=
  (v.1 ^^ w.1, v.2.1 ^^ w.2.1, v.2.2 ^^ w.2.2)

def scale (a : Bool) (v : Triple) : Triple := if a then v else zero

/-- Multiply by X, using X³ = X + 1 in this binary quotient. -/
def step (v : Triple) : Triple := (v.2.2, v.1 ^^ v.2.2, v.2.1)

def power : Nat → Triple
  | 0 => one
  | n + 1 => step (power n)

def combine (v w c : Triple) : Triple :=
  plus (scale c.1 one) (plus (scale c.2.1 v) (scale c.2.2 w))

theorem period (n : Nat) : power (n + 7) = power n := by
  induction n with
  | zero => decide +kernel
  | succ n ih => exact congrArg step ih

theorem reduce (n : Nat) : power n = power (n % 7) := by
  have many (r k : Nat) : power (r + 7*k) = power r := by
    induction k with
    | zero => rfl
    | succ k ih =>
      rw [Nat.mul_succ, ← Nat.add_assoc, period, ih]
  have h := many (n % 7) (n / 7)
  rwa [Nat.mod_add_div] at h

theorem finiteTest : ∀ r : Fin 7, r.val ≠ 0 → ∀ a b d : Bool,
    combine (power r.val) (power (2*r.val)) (a,b,d) = zero → (a,b,d) = zero := by
  decide +kernel

/-- Every vanishing binary linear combination has zero coefficients. -/
theorem independent (n : Nat) (hn : n % 7 ≠ 0) (c : Triple)
    (hc : combine (power n) (power (2*n)) c = zero) : c = zero := by
  have h : power (2*n) = power (2*(n%7)) := by
    rw [reduce (2*n), reduce (2*(n%7)), Nat.mul_mod_mod]
  rw [reduce n, h] at hc
  exact finiteTest ⟨n % 7, Nat.mod_lt _ (by decide)⟩ hn c.1 c.2.1 c.2.2 hc

theorem twelve (c : Triple)
    (hc : combine (power 12) (power 24) c = zero) : c = zero :=
  independent 12 (by decide) c hc

end ATF.Review.Time
