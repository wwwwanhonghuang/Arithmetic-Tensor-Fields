import Std

/- Binary trace tables of B10–11. Use the three nonzero inputs 1, ω, ω²
   coded by their exponents. A nonzero binary functional is indexed by
   the unique nonzero input it kills. Zero products can be omitted.
   A list is a sum over F₂, so repeated entries are allowed. -/
namespace ATF.Round7C.Rank

abbrev E := Fin 3
abbrev Triple := E × E × E
abbrev Quad := E × Triple

def survives (t : Triple) (s : Triple) : Bool :=
  s.1 != t.1 && s.2.1 != t.2.1 && s.2.2 != t.2.2

def trBit (u : E) (t : Triple) : Nat :=
  if u + t.1 + t.2.1 + t.2.2 = 0 then 0 else 1

def realizes3 (u : E) (L : List Triple) : Prop :=
  ∀ x y z : E, (L.filter (survives (x,y,z))).length % 2 = trBit u (x,y,z)

def slice (x : E) (L : List Quad) : List Triple :=
  (L.filter (fun t => t.1 != x)).map Prod.snd

def realizes4 (L : List Quad) : Prop :=
  ∀ x : E, realizes3 x (slice x L)

-- Every term survives exactly two of the three nonzero inputs in a slot.
theorem count_twice {α : Type} (p : α → E) (L : List α) :
    (L.filter (fun t => p t != 0)).length +
    (L.filter (fun t => p t != 1)).length +
    (L.filter (fun t => p t != 2)).length = 2 * L.length := by
  induction L with
  | nil => rfl
  | cons t L ih =>
    have casesE : ∀ a : E, a = 0 ∨ a = 1 ∨ a = 2 := by decide +kernel
    rcases casesE (p t) with e|e|e <;>
      simp only [List.filter_cons, e, List.length_cons] <;> simp <;> omega

-- If every choice in a second slot can be met, the first contraction
-- must leave at least two products.
theorem cover_two (L : List Triple) (p q : Triple → E) (x : E)
    (h : ∀ y : E, ∃ s ∈ L, p s ≠ x ∧ q s ≠ y) :
    2 ≤ (L.filter (fun s => p s != x)).length := by
  let C := L.filter (fun s => p s != x)
  have cover : ∀ y : E, ∃ s ∈ C, q s ≠ y := by
    intro y
    obtain ⟨s,hs,hp,hq⟩ := h y
    exact ⟨s, List.mem_filter.mpr ⟨hs, bne_iff_ne.mpr hp⟩, hq⟩
  change 2 ≤ C.length
  obtain ⟨s,hs,_⟩ := cover 0
  have h0 : C.length ≠ 0 := by
    intro h0
    rw [List.length_eq_zero_iff.mp h0] at hs
    contradiction
  have h1 : C.length ≠ 1 := by
    intro h1
    obtain ⟨v,hv⟩ := List.length_eq_one_iff.mp h1
    obtain ⟨w,hw,hn⟩ := cover (q v)
    rw [hv, List.mem_singleton] at hw
    exact hn (congrArg q hw)
  omega

-- A trace-one input must be covered by at least one active product.
theorem covered {u : E} {L : List Triple} (h : realizes3 u L)
    (x y z : E) (ht : trBit u (x,y,z) = 1) :
    ∃ s ∈ L, s.1 ≠ x ∧ s.2.1 ≠ y ∧ s.2.2 ≠ z := by
  have hn : L.filter (survives (x,y,z)) ≠ [] := by
    intro e
    have hh := h x y z
    rw [e, ht] at hh
    contradiction
  obtain ⟨s, hs⟩ := List.exists_mem_of_ne_nil _ hn
  obtain ⟨hs, he⟩ := List.mem_filter.mp hs
  simp [survives] at he
  exact ⟨s, hs, he.1.1, he.1.2, he.2⟩

theorem slice_bounds {u : E} {L : List Triple} (h : realizes3 u L) (a : E) :
    2 ≤ (L.filter (fun t => t.1 != a)).length ∧
    2 ≤ (L.filter (fun t => t.2.1 != a)).length ∧
    2 ≤ (L.filter (fun t => t.2.2 != a)).length := by
  refine ⟨cover_two L Prod.fst (fun t => t.2.1) a ?_,
          cover_two L (fun t => t.2.1) (fun t => t.2.2) a ?_,
          cover_two L (fun t => t.2.2) Prod.fst a ?_⟩
  · intro b
    have completion : ∀ i x y : E, ∃ z : E, trBit i (x,y,z) = 1 := by decide +kernel
    obtain ⟨z,hz⟩ := completion u a b
    obtain ⟨s,hs,hx,hy,_⟩ := covered h a b z hz
    exact ⟨s,hs,hx,hy⟩
  · intro b
    have completion : ∀ i y z : E, ∃ x : E, trBit i (x,y,z) = 1 := by decide +kernel
    obtain ⟨x,hx⟩ := completion u a b
    obtain ⟨s,hs,_,hy,hz⟩ := covered h x a b hx
    exact ⟨s,hs,hy,hz⟩
  · intro b
    have completion : ∀ i z x : E, ∃ y : E, trBit i (x,y,z) = 1 := by decide +kernel
    obtain ⟨y,hy⟩ := completion u a b
    obtain ⟨s,hs,hx,_,hz⟩ := covered h b y a hy
    exact ⟨s,hs,hz,hx⟩

theorem rank3_lower {u : E} {L : List Triple} (h : realizes3 u L) :
    3 ≤ L.length := by
  have h0 := (slice_bounds h 0).1
  have h1 := (slice_bounds h 1).1
  have h2 := (slice_bounds h 2).1
  have count := count_twice (α := Triple) Prod.fst L
  omega
-- The kernel triple of any product in a length-three decomposition
-- is a zero of the contracted table. Both other products survive there.
theorem kernel_zero {u : E} {L : List Triple} (h : realizes3 u L)
    (hl : L.length = 3) {t : Triple} (ht : t ∈ L) : trBit u t = 0 := by
  have perm := List.perm_cons_erase ht
  have len := perm.length_eq
  rw [List.length_cons] at len
  have rest : (L.erase t).length = 2 := by omega
  have all (p : Triple → Bool) (hp : p t = false)
      (hs : 2 ≤ (L.filter p).length) : ∀ s ∈ L.erase t, p s = true := by
    have e := (perm.filter p).length_eq
    simp only [List.filter_cons, hp, Bool.false_eq_true, ↓reduceIte] at e
    have hu := List.length_filter_le p (L.erase t)
    exact List.length_filter_eq_length_iff.mp (by omega)
  have a := all (fun s => s.1 != t.1) (by simp) (slice_bounds h t.1).1
  have b := all (fun s => s.2.1 != t.2.1) (by simp) (slice_bounds h t.2.1).2.1
  have c := all (fun s => s.2.2 != t.2.2) (by simp) (slice_bounds h t.2.2).2.2
  have active : (L.erase t).filter (survives t) = L.erase t := by
    apply List.filter_eq_self.mpr
    intro s hs
    simp only [survives, a s hs, b s hs, c s hs, Bool.and_self]
  have e := (perm.filter (survives t)).length_eq
  have dead : survives t t = false := by simp [survives]
  simp only [List.filter_cons, dead, Bool.false_eq_true, ↓reduceIte, active, rest] at e
  have eq : (L.filter (survives t)).length % 2 = trBit u t := h t.1 t.2.1 t.2.2
  rw [← eq, e]

theorem disjoint_count {α : Type} (L : List α) (p q : α → Bool)
    (h : ∀ t ∈ L, p t = true → q t = true → False) :
    (L.filter p).length + (L.filter q).length ≤ L.length := by
  induction L with
  | nil => exact Nat.le_refl 0
  | cons a L ih =>
    have e := ih (fun t ht => h t (List.mem_cons_of_mem a ht))
    have no := h a (List.mem_cons_self)
    cases hp : p a <;> cases hq : q a <;>
      simp only [List.filter_cons, hp, hq, Bool.false_eq_true, ↓reduceIte, List.length_cons]
    all_goals first | omega | exact (no hp hq).elim

-- Distinct first inputs cannot share a product if both slices are optimal.
theorem optimal_slices {L : List Quad} (h : realizes4 L) {x y : E} (hne : x ≠ y)
    (hx : (slice x L).length = 3) (hy : (slice y L).length = 3) :
    6 ≤ L.length := by
  have uniqueness : ∀ a b i j k : E, trBit a (i,j,k) = 0 → trBit b (i,j,k) = 0 → a = b := by
    decide +kernel
  have apart : (L.filter (fun t => t.1 != x)).length +
      (L.filter (fun t => t.1 != y)).length ≤ L.length := by
    apply disjoint_count
    intro t ht tx ty
    have sx : t.2 ∈ slice x L :=
      List.mem_map.mpr ⟨t, List.mem_filter.mpr ⟨ht, tx⟩, rfl⟩
    have sy : t.2 ∈ slice y L :=
      List.mem_map.mpr ⟨t, List.mem_filter.mpr ⟨ht, ty⟩, rfl⟩
    exact hne (uniqueness x y t.2.1 t.2.2.1 t.2.2.2
      (kernel_zero (h x) hx sx) (kernel_zero (h y) hy sy))
  simp only [slice, List.length_map] at hx hy
  omega

theorem rank4_lower {L : List Quad} (h : realizes4 L) : 6 ≤ L.length := by
  have h0 := rank3_lower (h 0)
  have h1 := rank3_lower (h 1)
  have h2 := rank3_lower (h 2)
  have count : (slice 0 L).length + (slice 1 L).length + (slice 2 L).length =
      2 * L.length := by
    simp only [slice, List.length_map]
    exact count_twice (α := Quad) Prod.fst L
  have e01 := optimal_slices h (x := 0) (y := 1) (by decide)
  have e02 := optimal_slices h (x := 0) (y := 2) (by decide)
  have e12 := optimal_slices h (x := 1) (y := 2) (by decide)
  omega

theorem rank3_exact :
    (∀ L, realizes3 0 L → 3 ≤ L.length) ∧
    (∃ L, realizes3 0 L ∧ L.length = 3) := by
  refine ⟨fun _ h => rank3_lower h, [(0,0,0),(1,1,1),(2,2,2)], ?_, rfl⟩
  unfold realizes3
  decide +kernel

theorem rank4_exact :
    (∀ L, realizes4 L → 6 ≤ L.length) ∧
    (∃ L, realizes4 L ∧ L.length = 6) := by
  refine ⟨fun _ h => rank4_lower h,
    [(0,0,0,1),(0,0,1,0),(0,1,0,0),(1,0,0,0),(1,1,1,1),(2,2,2,2)], ?_, rfl⟩
  unfold realizes4 realizes3
  decide +kernel
-- The nonzero vectors of F₂² are (1,0), (0,1), (1,1).
-- A binary row with entries a,b takes values a,b,a+b on that list.
def row (a b : Bool) (x : E) : Bool :=
  if x = 0 then a else if x = 1 then b else a ^^ b

theorem row_coding :
    (∀ a b : Bool, (a = false ∧ b = false) ∨
        ∃ k : E, ∀ x : E, row a b x = (x != k)) ∧
    (∀ k : E, ∃ a b : Bool, ∀ x : E, row a b x = (x != k)) := by
  decide +kernel

-- Representatives of nonzero conserved flows up to sign in the
-- (a,b,c) parametrization of 7A. Their first nonzero entry equals 1.
def orbits : List Triple :=
  [(0,0,1),(0,1,0),(0,1,1),(0,1,2),(1,0,0),(1,0,1),(1,0,2),
   (1,1,0),(1,1,1),(1,1,2),(1,2,0),(1,2,1),(1,2,2)]

def opposite (t : Triple) : Triple := (0-t.1,0-t.2.1,0-t.2.2)

-- Only vanishing of edge labels matters here, so end signs can be omitted.
def active (t : Triple) : Nat :=
  let (a,b,c) := t
  let d := 0-(a+b)
  let e := a-c
  let f := b+c
  ([(a,b,d),(a,c,e),(b,c,f),(d,e,f)].filter (fun v => v != (0,0,0))).length

theorem orbit_partition (a b c : E) :
    orbits.count (a,b,c) + orbits.count (opposite (a,b,c)) =
      (if (a,b,c) = (0,0,0) then 0 else 1) ∧
    active (a,b,c) = active (opposite (a,b,c)) := by
  revert a b c
  decide +kernel

theorem orbit_counts :
    orbits.length = 13 ∧
    (orbits.filter (fun t => active t == 3)).length = 4 ∧
    (orbits.filter (fun t => active t == 4)).length = 9 := by
  decide +kernel

-- A restricted model charges one constant term and requires a separate
-- trace table for every nonzero orbit. Different orbits may use different
-- lists. The model does not optimize a decomposition of their sum.
def feasible (U : Triple → List Triple) (V : Triple → List Quad) : Prop :=
  ∀ t ∈ orbits, if active t = 3 then realizes3 0 (U t) else realizes4 (V t)

def price (U : Triple → List Triple) (V : Triple → List Quad) : Nat :=
  1 + (orbits.map (fun t => if active t = 3 then (U t).length else (V t).length)).sum

theorem price_exact :
    (∀ U V, feasible U V → 67 ≤ price U V) ∧
    (∃ U V, feasible U V ∧ price U V = 67) := by
  let m : Triple → Nat := fun t => if active t = 3 then 3 else 6
  have total : 1 + (orbits.map m).sum = 67 := by decide +kernel
  constructor
  · intro U V h
    let f := fun t => if active t = 3 then (U t).length else (V t).length
    have pt : ∀ t ∈ orbits, m t ≤ f t := by
      intro t ht
      have e := h t ht
      dsimp only [m,f]
      split <;> rename_i he
      · rw [ite_eq_left he] at e
        exact rank3_lower e
      · rw [ite_eq_right he] at e
        exact rank4_lower e
    have bound (L : List Triple) (hs : ∀ t ∈ L, t ∈ orbits) :
        (L.map m).sum ≤ (L.map f).sum := by
      induction L with
      | nil => exact Nat.le_refl 0
      | cons a L ih =>
        rw [List.map_cons, List.map_cons, List.sum_cons, List.sum_cons]
        exact Nat.add_le_add (pt a (hs a List.mem_cons_self))
          (ih (fun t ht => hs t (List.mem_cons_of_mem a ht)))
    rw [← total]
    exact Nat.add_le_add_left (bound orbits (fun _ e => e)) 1
  · obtain ⟨U,hu,lu⟩ := rank3_exact.2
    obtain ⟨V,hv,lv⟩ := rank4_exact.2
    refine ⟨fun _ => U, fun _ => V, ?_, ?_⟩
    · intro t _
      split
      · exact hu
      · exact hv
    · simp only [price, lu, lv]
      exact total

-- Binary coordinates of 1, ω and ω² in the basis 1, ω.
abbrev Bits := Bool × Bool
def power (i : E) : Bits := (i != 1, i != 0)
def mulBits (x y : Bits) : Bits :=
  ((x.1 && y.1) ^^ (x.2 && y.2),
   (x.1 && y.2) ^^ (x.2 && y.1) ^^ (x.2 && y.2))

theorem nonzero_coordinates :
    (∀ x y : Bool, (x,y) = (false,false) ∨ ∃ i : E, power i = (x,y)) ∧
    (∀ i j : E, mulBits (power i) (power j) = power (i+j)) ∧
    (∀ i : E, (power i).2.toNat = if i = 0 then 0 else 1) := by
  decide +kernel

-- The binary trace of a+bω is b.  At u=0 this gives the three-input table.
theorem trace_coordinates (u x y z : E) :
    (mulBits (mulBits (mulBits (power u) (power x)) (power y)) (power z)).2.toNat =
      trBit u (x,y,z) := by
  revert u x y z
  decide +kernel

-- Separate integral upper identities in Z[ω], ω²+ω+1=0.
abbrev Pair := Int × Int
def mul (x y : Pair) : Pair :=
  (x.1*y.1 - x.2*y.2, x.1*y.2 + x.2*y.1 - x.2*y.2)
def trace (x : Pair) : Int := 2*x.1 - x.2
def term0 (x y : Pair) : Int := -x.2*y.2
def term1 (x y : Pair) : Int := -(x.1-x.2)*(y.1-y.2)
def term2 (x y : Pair) : Int := -x.1*y.1
def scale (x : Pair) : Pair := (2*x.1 - x.2,x.1+x.2)

theorem integral_three (x y z : Pair) :
    trace (mul (mul x y) z) =
      term0 x y * (2*z.1-z.2) + term1 x y * (-z.1-z.2) + term2 x y * (2*z.2-z.1) := by
  simp only [trace, mul, term0, term1, term2]
  grind

theorem integral_six (x y z w : Pair) :
    trace (mul (mul x y) (mul z w)) =
      term0 (scale x) y * term0 z w - term0 (scale x) y * term2 z w -
      term1 (scale x) y * term1 z w + term1 (scale x) y * term2 z w -
      term2 (scale x) y * term0 z w + term2 (scale x) y * term1 z w := by
  simp only [trace, mul, term0, term1, term2, scale]
  grind

end ATF.Round7C.Rank
