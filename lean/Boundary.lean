import Std

/-!
A three-state transfer kernel and its three-arm boundary tensor.

All quantities below are integer numerators. One step divides by 7.
The boundary also has a uniform choice of centre, giving a factor of 1/3.
Parity is valid on these fractions because their denominators are odd.
-/
namespace ATF

inductive Label where
  | a | b | c
  deriving DecidableEq, Repr

open Label

def delta (i j : Label) : Nat := if i = j then 1 else 0
def weight (i j : Label) : Nat := 2 + delta i j

/-- Entries of the usual n-fold matrix product, with the identity at zero. -/
def walk : Nat → Label → Label → Nat
  | 0, i, j => delta i j
  | n+1, i, j =>
      weight i a * walk n a j + weight i b * walk n b j + weight i c * walk n c j

/-- Common off-diagonal numerator. -/
def off : Nat → Nat
  | 0 => 0
  | n+1 => 7 * off n + 2

theorem walk_formula (n : Nat) (i j : Label) :
    walk n i j = off n + delta i j := by
  induction n generalizing i j with
  | zero => simp [walk, off]
  | succ n ih =>
    simp only [walk, off, ih]
    cases i <;> cases j <;> simp [weight, delta] <;> omega

theorem off_total (n : Nat) : 3 * off n + 1 = 7 ^ n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [off, Nat.pow_succ]
    omega

theorem row_total (n : Nat) (i : Label) :
    walk n i a + walk n i b + walk n i c = 7 ^ n := by
  have h := off_total n
  cases i <;> simp [walk_formula, delta] <;> omega

theorem off_even (n : Nat) : off n % 2 = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [off]
    omega

theorem walk_parity (n : Nat) (i j : Label) :
    walk n i j % 2 = delta i j := by
  rw [walk_formula]
  have h := off_even n
  unfold delta
  split <;> omega

def arm (s : Label) (l m n : Nat) (i j k : Label) : Nat :=
  walk l s i * walk m s j * walk n s k

def boundary (l m n : Nat) (i j k : Label) : Nat :=
  arm a l m n i j k + arm b l m n i j k + arm c l m n i j k

def denominator (l m n : Nat) : Nat := 3 * 7^l * 7^m * 7^n

theorem pow_odd (n : Nat) : (7^n : Nat) % 2 = 1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Nat.pow_succ]
    omega

theorem denominator_odd (l m n : Nat) : denominator l m n % 2 = 1 := by
  unfold denominator
  rw [Nat.mul_mod, pow_odd, Nat.mul_mod  _ (7^m), pow_odd, Nat.mul_mod 3 (7^l), pow_odd]

theorem arm_parity (s : Label) (l m n : Nat) (i j k : Label) :
    arm s l m n i j k % 2 = ((delta s i * delta s j) % 2 * delta s k) % 2 := by
  unfold arm
  rw [Nat.mul_mod, walk_parity, Nat.mul_mod (walk l s i), walk_parity, walk_parity]

/-- Three lengths vary independently, including length zero. -/
theorem boundary_parity (l m n : Nat) (i j k : Label) :
    boundary l m n i j k % 2 = if i = j ∧ j = k then 1 else 0 := by
  unfold boundary
  rw [Nat.add_mod, arm_parity, Nat.add_mod (arm a l m n i j k), arm_parity, arm_parity]
  cases i <;> cases j <;> cases k <;> decide

#print axioms walk_formula
#print axioms row_total
#print axioms denominator_odd
#print axioms boundary_parity

end ATF
