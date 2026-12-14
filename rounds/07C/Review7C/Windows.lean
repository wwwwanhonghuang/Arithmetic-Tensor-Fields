import Std

/- B04. Finite windows in integer representatives modulo m.
   c i stores the coefficient of X^i for 1 ≤ i ≤ d. The constant term
   of P is fixed to one. The recurrence coefficients a are indexed from zero. -/
namespace ATF.Round7C.Windows

def lin : Nat → (Nat → Int) → (Nat → Int) → Int
  | 0, _, _ => 0
  | n+1, a, x => lin n a x + a n * x n

/-- A length D source recurrence, valid from the stated starting index. -/
def follows (m : Int) (D start : Nat) (a x : Nat → Int) : Prop :=
  ∀ n : Nat, start ≤ n → m ∣ x (n+D) - lin D a (fun j => x (n+j))

theorem lin_congr {n : Nat} {x y : Nat → Int} (a : Nat → Int)
    (h : ∀ i, i < n → x i = y i) : lin n a x = lin n a y := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [lin, ih (fun i hi => h i (by omega)), h n (by omega)]

theorem lin_mod {m : Int} {n : Nat} {x y : Nat → Int} (a : Nat → Int)
    (h : ∀ i, i < n → m ∣ x i - y i) : m ∣ lin n a x - lin n a y := by
  induction n with
  | zero => simp [lin]
  | succ n ih =>
    have e : lin (n+1) a x - lin (n+1) a y =
        (lin n a x - lin n a y) + a n*(x n - y n) := by
      simp only [lin]
      grind
    rw [e]
    exact Int.dvd_add (ih (fun i hi => h i (by omega)))
      (Int.dvd_mul_of_dvd_right (h n (by omega)))

theorem lin_combination (n : Nat) (a x y : Nat → Int) (b : Int) :
    lin n a (fun i => x i + b*y i) = lin n a x + b * lin n a y := by
  induction n with
  | zero => simp [lin]
  | succ n ih =>
    simp only [lin, ih]
    grind

theorem follows_combination {m : Int} {D start : Nat} {a x y : Nat → Int}
    (hx : follows m D start a x) (hy : follows m D start a y) (b : Int) :
    follows m D start a (fun i => x i + b*y i) := by
  intro n hn
  have he := Int.dvd_add (hx n hn) (Int.dvd_mul_of_dvd_right (b := b) (hy n hn))
  rw [lin_combination D a (fun i => x (n+i)) (fun i => y (n+i)) b]
  have e (x y z t : Int) : x + b*y - (z + b*t) = (x-z) + b*(y-t) := by grind
  rw [e]
  exact he

theorem follows_shift {m : Int} {D start : Nat} {a x : Nat → Int}
    (hx : follows m D start a x) (r s : Nat) (hr : start+r ≤ s) :
    follows m D s a (fun j => x (j-r)) := by
  intro n hn
  have shift (i : Nat) : n+i-r = n-r+i := by omega
  simp only [shift]
  exact hx _ (by omega)

/-- Coefficient of PF, used at indices j ≥ d. -/
def openCoeff (d : Nat) (c f : Nat → Int) (j : Nat) : Int :=
  f j + lin d (fun i => c (i+1)) (fun i => f (j-(i+1)))

/-- Coefficient at j ≥ 1 of PZ + XP'. The sum excludes the empty loop. -/
def traceCoeff (d : Nat) (c z : Nat → Int) (j : Nat) : Int :=
  z j + lin d (fun i => c (i+1)) (fun i => if i+1 < j then z (j-(i+1)) else 0)
    + (if j ≤ d then j*c j else 0)

theorem product_follows {m : Int} {D start : Nat} {a x : Nat → Int}
    (hx : follows m D start a x) (d : Nat) (c : Nat → Int) :
    follows m D (start+d) a (openCoeff d c x) := by
  induction d with
  | zero =>
    intro n hn
    simpa [openCoeff, lin] using hx n (by omega)
  | succ d ih =>
    have hprev : follows m D (start+(d+1)) a (openCoeff d c x) :=
      fun n hn => ih n (by omega)
    have shifted := follows_shift hx (d+1) (start+(d+1)) (by omega)
    have hcomb := follows_combination hprev shifted (c (d+1))
    unfold openCoeff
    simpa only [openCoeff, lin, Int.add_assoc] using hcomb

theorem zero_window {m : Int} {D s : Nat} {a x : Nat → Int}
    (hx : follows m D s a x) (init : ∀ j, s ≤ j → j < s+D → m ∣ x j) :
    ∀ j, s ≤ j → m ∣ x j := by
  intro j
  induction j using Nat.strongRecOn with
  | ind j ih =>
    intro hs
    by_cases hj : j < s+D
    · exact init j hs hj
    · have hd : j-D+D = j := by omega
      have prev := hx (j-D) (by omega)
      rw [hd] at prev
      have sum : m ∣ lin D a (fun i => x (j-D+i)) := by
        have hz : lin D a (fun _ => 0) = 0 := by
          clear prev hd hj hs ih hx init
          induction D with
          | zero => rfl
          | succ D ih => simp [lin, ih]
        have h := lin_mod (n := D) (x := fun i => x (j-D+i)) (y := fun _ => 0)
          (m := m) a (fun i hi => by simpa using ih (j-D+i) (by omega) (by omega))
        simpa [hz] using h
      exact (Int.dvd_iff_dvd_of_dvd_sub prev).mpr sum

theorem beyond_derivative (d : Nat) (c z : Nat → Int) (j : Nat) (hj : d < j) :
    traceCoeff d c z j = openCoeff d c z j := by
  unfold traceCoeff openCoeff
  rw [ite_eq_right (by omega : ¬j ≤ d), Int.add_zero]
  exact congrArg (fun t => z j + t) (lin_congr _ (fun i hi => ite_eq_left (by omega)))

/-- The two source recurrences can even have different coefficients. The
    candidate polynomial c must be the same in both observation channels. -/
theorem finite_windows {m : Int} {D : Nat} {a b f z : Nat → Int}
    (hf : follows m D 0 a f) (hz : follows m D 1 b z) (d : Nat) (c : Nat → Int) :
    ((∀ j, d ≤ j → j < d+D → m ∣ openCoeff d c f j) ∧
     (∀ j, 1 ≤ j → j ≤ d+D → m ∣ traceCoeff d c z j)) ↔
    ((∀ j, d ≤ j → m ∣ openCoeff d c f j) ∧
     (∀ j, 1 ≤ j → m ∣ traceCoeff d c z j)) := by
  constructor
  · rintro ⟨hopen,htrace⟩
    constructor
    · have ho : follows m D d a (openCoeff d c f) := by
        simpa using product_follows hf d c
      exact zero_window ho hopen
    · intro j hj
      by_cases small : j ≤ d
      · exact htrace j hj (by omega)
      · rw [beyond_derivative d c z j (by omega)]
        apply zero_window (product_follows hz d c) _ j (by omega)
        intro i hi hupper
        rw [← beyond_derivative d c z i (by omega)]
        exact htrace i (by omega) (by omega)
  · exact fun ⟨ho,ht⟩ => ⟨fun j hj _ => ho j hj, fun j hj _ => ht j hj⟩

/-- The unit constant coefficient makes every positive loop reading unique
    modulo m once the polynomial is given. No comparison at j=0 occurs. -/
theorem trace_unique {m : Int} {d : Nat} {c u v : Nat → Int}
    (hu : ∀ j, 1 ≤ j → m ∣ traceCoeff d c u j)
    (hv : ∀ j, 1 ≤ j → m ∣ traceCoeff d c v j) :
    ∀ j, 1 ≤ j → m ∣ u j - v j := by
  intro j
  induction j using Nat.strongRecOn with
  | ind j ih =>
    intro hj
    have prev : m ∣
        lin d (fun i => c (i+1)) (fun i => if i+1 < j then u (j-(i+1)) else 0) -
        lin d (fun i => c (i+1)) (fun i => if i+1 < j then v (j-(i+1)) else 0) := by
      apply lin_mod
      intro i _
      by_cases hi : i+1 < j
      · rw [ite_eq_left hi, ite_eq_left hi]
        exact ih _ (by omega) (by omega)
      · simp [hi]
    have h := Int.dvd_sub (Int.dvd_sub (hu j hj) (hv j hj)) prev
    have e (r s t x y : Int) : (r+x+t) - (s+y+t) - (x-y) = r-s := by omega
    unfold traceCoeff at h
    rw [e] at h
    exact h

/-- The d-term window f_n through f_{n+d−1}. -/
def state {d : Nat} (f : Nat → Int) (n : Nat) : Fin d → Int :=
  fun i => f (n+i.val)

/-- A companion shift. In the last coordinate the auxiliary index i runs
    from 0 to d−1 and reads the state in reverse order. -/
def companion {d : Nat} (c : Nat → Int) (v : Fin d → Int) (i : Fin d) : Int :=
  if h : i.val+1 < d then v ⟨i.val+1,h⟩ else
    -lin d (fun j => c (j+1)) (fun j => if h : j < d then
      v ⟨d-(j+1), by omega⟩ else 0)

/-- A single step is correct modulo m for every starting index. -/
theorem companion_step {m : Int} {d : Nat} {c f : Nat → Int}
    (hf : ∀ j, d ≤ j → m ∣ openCoeff d c f j) (n : Nat) (i : Fin d) :
    m ∣ state f (n+1) i - companion c (state f n) i := by
  unfold state companion
  by_cases h : i.val+1 < d
  · rw [dite_eq_left h, show n+1+i.val = n+(i.val+1) by omega]
    simp
  · rw [dite_eq_right h, Int.sub_neg, show n+1+i.val = n+d by omega]
    have eq : lin d (fun j => c (j+1)) (fun j => if ht : j < d then
          f (n+(d-(j+1))) else 0) =
        lin d (fun j => c (j+1)) (fun j => f (n+d-(j+1))) := by
      apply lin_congr
      intro j hj
      rw [dite_eq_left hj, show n+(d-(j+1)) = n+d-(j+1) by omega]
    rw [eq]
    exact hf _ (by omega)

theorem companion_mod {m : Int} {d : Nat} {u v : Fin d → Int}
    (c : Nat → Int) (h : ∀ i, m ∣ u i - v i) (i : Fin d) :
    m ∣ companion c u i - companion c v i := by
  unfold companion
  by_cases hi : i.val+1 < d
  · rw [dite_eq_left hi, dite_eq_left hi]
    exact h _
  · rw [dite_eq_right hi, dite_eq_right hi, show ∀ a b : Int, -a - -b = b-a by
      intro a b
      omega]
    apply lin_mod
    intro j _
    by_cases hj : j < d
    · rw [dite_eq_left hj, dite_eq_left hj]
      rw [show ∀ a b : Int, a-b = -(b-a) by intro a b; omega]
      exact Int.dvd_neg.mpr (h _)
    · simp [hj]

def run {d : Nat} (c : Nat → Int) (v : Fin d → Int) : Nat → Fin d → Int
  | 0 => v
  | n+1 => companion c (run c v n)

theorem run_window {m : Int} {d : Nat} {c f : Nat → Int}
    (hf : ∀ j, d ≤ j → m ∣ openCoeff d c f j) (n : Nat) (i : Fin d) :
    m ∣ state f n i - run c (state f 0) n i := by
  induction n generalizing i with
  | zero => simp [run]
  | succ n ih =>
    have h := Int.dvd_add (companion_step hf n i) (companion_mod c ih i)
    rw [show ∀ a b c : Int, a-b + (b-c) = a-c by intro a b c; omega] at h
    exact h

/-- A finite joint test implies all open readouts agree with the companion
    and every positive trace sequence solving the Newton equations agrees
    with the prescribed readings. The determinant identity for that
    companion is a separate mathematical obligation. -/
theorem readings {m : Int} {D d : Nat} {a b c f z : Nat → Int}
    (hf : follows m D 0 a f) (hz : follows m D 1 b z) (hd : 0 < d)
    (hopen : ∀ j, d ≤ j → j < d+D → m ∣ openCoeff d c f j)
    (htrace : ∀ j, 1 ≤ j → j ≤ d+D → m ∣ traceCoeff d c z j) :
    (∀ n, m ∣ f n - run c (state f 0) n ⟨0,hd⟩) ∧
    (∀ v : Nat → Int, (∀ j, 1 ≤ j → m ∣ traceCoeff d c v j) →
      ∀ j, 1 ≤ j → m ∣ z j - v j) := by
  obtain ⟨ho,ht⟩ := (finite_windows hf hz d c).mp ⟨hopen,htrace⟩
  exact ⟨fun n => run_window ho n ⟨0,hd⟩, fun _ hv => trace_unique ht hv⟩

/-- The tail alone misses XP'. For P = 1+X and identically zero loop
    readings, every coefficient above degree one vanishes while degree
    one fails modulo two. Both zero sequences satisfy a length-one recurrence. -/
theorem derivative_control :
    let x : Nat → Int := fun _ => 0
    let c : Nat → Int := fun _ => 1
    follows 2 1 0 x x ∧ follows 2 1 1 x x ∧
    (∀ j, 1 ≤ j → (2 : Int) ∣ openCoeff 1 c x j) ∧
    (∀ j, 1 < j → (2 : Int) ∣ traceCoeff 1 c x j) ∧
    ¬(2 : Int) ∣ traceCoeff 1 c x 1 := by
  dsimp
  refine ⟨?_, ?_, ?_, ?_, by decide⟩
  · simp [follows, lin]
  · simp [follows, lin]
  · simp [openCoeff, lin]
  · intro j hj
    rw [beyond_derivative _ _ _ _ hj]
    simp [openCoeff, lin]

end ATF.Round7C.Windows
