import Std

/- B17/B20. Conditional reconstruction from exact single-depth precisions.
   The input is the formula from 7B, not a quantum operation. The promise L
   bounds finite ceilings. The link L = floor(log₂ D) for a common denominator
   at most D requires the separate numerator argument. Infinite ceilings use none.
   Only m > 1 is queried. At m ≤ 1 the Nat-valued formulas below are placeholders. -/
namespace ATF.Round7D.Profiles

structure Profile where
  order : Nat
  offset : Nat
  ceiling : Option Nat
  deriving DecidableEq

def Valid (p : Profile) : Prop :=
  (p.order = 1 ∨ p.order = 3) ∧ 1 ≤ p.offset ∧ p.offset ≤ 3 ∧
  (∀ c, p.ceiling = some c → 1 ≤ c)

def Bounded (p : Profile) (L : Nat) : Prop :=
  ∀ c, p.ceiling = some c → c ≤ L

def cap (C : Option Nat) (x : Nat) : Nat :=
  match C with
  | none => x
  | some c => min c x

def v2 (n : Nat) : Nat :=
  if n = 0 then 0 else if n % 2 = 0 then v2 (n / 2) + 1 else 0
termination_by n
decreasing_by omega

def depth (p : Profile) (m : Nat) : Nat :=
  let n := m - 1
  if p.order ∣ n then
    if n % 2 = 1 then 1 else cap p.ceiling (p.offset + v2 n)
  else 0

def long (L : Nat) := 1 + 3 * 2^(max 1 L)

def queries (p : Profile) (L : Nat) :=
  (depth p 2, depth p 7, depth p (long L))

structure Record where
  order : Nat
  g : Nat
  ceiling : Option Nat
  deriving DecidableEq

def decode (L : Nat) (answers : Nat × Nat × Nat) : Record :=
  ⟨if answers.1 = 0 then 3 else 1, answers.2.1,
    if answers.2.2 ≤ L then some answers.2.2 else none⟩

-- The middle coordinate of this canonical record is g = h(7).
def canonical (p : Profile) : Record :=
  ⟨p.order, cap p.ceiling (p.offset+1), p.ceiling⟩

def predict (record : Record) (m : Nat) : Nat :=
  let n := m-1
  if record.order ∣ n then
    if n % 2 = 1 then 1 else cap record.ceiling (record.g + v2 n - 1)
  else 0

theorem v2_double (x : Nat) (hx : 0 < x) :
    v2 (x*2) = v2 x + 1 := by
  rw [v2, ite_eq_right (show x*2 ≠ 0 by omega), ite_eq_left (show x*2%2=0 by omega),
      show x*2/2=x by omega]

theorem long_gap (j : Nat) :
    v2 (3*2^j) = j := by
  induction j with
  | zero => decide +kernel
  | succ j ih =>
    have pos : 0 < 3*2^j := Nat.mul_pos (by decide) (Nat.pow_pos (by decide))
    rw [Nat.pow_succ, ← Nat.mul_assoc, v2_double _ pos, ih]

theorem odd_or_level (n : Nat) (hn : 0 < n) (h : n%2 ≠ 1) :
    1 ≤ v2 n := by
  rw [v2, ite_eq_right (by omega), ite_eq_left (by omega)]
  omega

theorem decode_order (p : Profile) (hp : Valid p) :
    (if depth p 2 = 0 then 3 else 1) = p.order := by
  rcases hp.1 with h | h <;> simp [depth, h]

theorem seven (p : Profile) (hp : Valid p) :
    depth p 7 = cap p.ceiling (p.offset+1) := by
  have lev : v2 6 = 1 := by decide +kernel
  rcases hp.1 with h | h <;> simp [depth, h, lev]

theorem large_depth (p : Profile) (hp : Valid p) (j : Nat) (hj : 0 < j) :
    depth p (1+3*2^j) = cap p.ceiling (p.offset+j) := by
  have divides : p.order ∣ 3*2^j := by
    rcases hp.1 with h | h
    · rw [h]; exact Nat.one_dvd _
    · rw [h]; exact Nat.dvd_mul_right _ _
  have even : 3*2^j % 2 ≠ 1 := by
    cases j with
    | zero => omega
    | succ j => rw [Nat.pow_succ, ← Nat.mul_assoc]; omega
  simp only [depth, Nat.add_sub_cancel_left, ite_eq_left divides, ite_eq_right even, long_gap]

theorem decode_ceiling (p : Profile) (hp : Valid p) (L : Nat) (bound : Bounded p L) :
    (if depth p (long L) ≤ L then some (depth p (long L)) else none) = p.ceiling := by
  unfold long
  rw [large_depth p hp _ (by omega)]
  have offset := hp.2.1
  cases h : p.ceiling with
  | none =>
    exact ite_eq_right (show ¬ p.offset + max 1 L ≤ L by omega)
  | some c =>
    have hc := bound c h
    simp only [cap, Nat.min_eq_left (show c ≤ p.offset + max 1 L by omega), ite_eq_left hc]

theorem reconstruct (p : Profile) (hp : Valid p) (L : Nat) (bound : Bounded p L) :
    decode L (queries p L) = canonical p := by
  unfold decode queries canonical
  dsimp only
  rw [decode_order p hp, seven p hp, decode_ceiling p hp L bound]

theorem canonical_prediction (p : Profile) (m : Nat) (hm : 1 < m) :
    predict (canonical p) m = depth p m := by
  simp only [predict, canonical, depth]
  by_cases h : (m-1)%2 = 1
  · simp [h]
  have pos := odd_or_level (m-1) (by omega) h
  have lemma1 : cap p.ceiling (cap p.ceiling (p.offset+1) + v2 (m-1) - 1)
      = cap p.ceiling (p.offset + v2 (m-1)) := by
    cases p.ceiling <;> simp only [cap] <;> omega
  rw [lemma1]
  rfl

theorem three_depths (p : Profile) (hp : Valid p) (L : Nat) (bound : Bounded p L)
    (m : Nat) (hm : 1 < m) : predict (decode L (queries p L)) m = depth p m := by
  rw [reconstruct p hp L bound, canonical_prediction p m hm]

theorem same_queries (p q : Profile) (hp : Valid p) (hq : Valid q) (L : Nat)
    (bp : Bounded p L) (bq : Bounded q L) (same : queries p L = queries q L)
    (m : Nat) (hm : 1 < m) : depth p m = depth q m := by
  rw [← three_depths p hp L bp m hm, ← three_depths q hq L bq m hm, same]

-- It suffices to exhibit one bounded, nonzero coordinate divisible by 2^c.
theorem bound_of_witness (p : Profile) (D L : Nat) (hD : D < 2^(L+1))
    (witness : ∀ c, p.ceiling = some c → ∃ d, 0 < d ∧ d ≤ D ∧ 2^c ∣ d) :
    Bounded p L := by
  intro c hc
  obtain ⟨d, hd, small, div⟩ := witness c hc
  have lower := Nat.le_of_dvd hd div
  apply Nat.le_of_not_gt
  intro h
  have step : 2^(L+1) ≤ (2:Nat)^c := Nat.pow_le_pow_right (by decide) (by omega)
  omega

-- With L = 4, the long depth is 49. The first two queries alone agree.
theorem finite_vs_infinite :
    queries ⟨3,3,some 4⟩ 4 = (0,4,4) ∧ queries ⟨3,3,none⟩ 4 = (0,4,7) := by
  decide +kernel

-- A finite ceiling can mask the original offset at every permitted depth.
theorem masked_offset (m : Nat) (hm : 1 < m) :
    depth ⟨1,1,some 2⟩ m = depth ⟨1,3,some 2⟩ m := by
  have e : canonical ⟨1,1,some 2⟩ = canonical ⟨1,3,some 2⟩ := by decide
  rw [← canonical_prediction _ m hm, ← canonical_prediction _ m hm, e]

theorem v2_le (n : Nat) : v2 n ≤ n := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    rw [v2]
    split
    · omega
    · split
      · have := ih (n/2) (by omega)
        omega
      · omega

-- Without a uniform bound on finite ceilings no finite depth horizon suffices.
theorem finite_horizon (N : Nat) :
    ∃ p q, Valid p ∧ Valid q ∧
      (∀ m, 1 < m → m ≤ N → depth p m = depth q m) ∧
      (∃ m, N < m ∧ depth p m ≠ depth q m) := by
  let p : Profile := ⟨1,3,some (N+3)⟩
  let q : Profile := ⟨1,3,some (N+4)⟩
  have hp : Valid p := by simp [Valid,p]
  have hq : Valid q := by simp [Valid,q]
  have agree : ∀ m, 1 < m → m ≤ N → depth p m = depth q m := by
    intro m hm le
    have hv := v2_le (m-1)
    have h1 : 3 + v2 (m-1) ≤ N+3 := by omega
    have h2 : 3 + v2 (m-1) ≤ N+4 := by omega
    simp only [depth,p,q,cap,Nat.min_eq_right h1,Nat.min_eq_right h2]
  let m := 1+3*2^(N+1)
  have neq : depth p m ≠ depth q m := by
    unfold m
    rw [large_depth p hp _ (by omega),large_depth q hq _ (by omega)]
    simp only [p,q,cap]
    omega
  have hm : 1 < m := Nat.lt_add_of_pos_right (Nat.mul_pos (by decide) (Nat.pow_pos (by decide)))
  exact ⟨p,q,hp,hq,agree,m,Nat.lt_of_not_ge (fun h => neq (agree m hm h)),neq⟩

end ATF.Round7D.Profiles
