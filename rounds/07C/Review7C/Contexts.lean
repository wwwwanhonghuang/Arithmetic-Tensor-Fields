import Mathlib.LinearAlgebra.Dimension.Constructions

/- Contexts and paired reachable spans, B01 and B02.
   Use one sort, arbitrary families of nullary, unary and ordered binary
   operations, and a common output module (after any scalar reduction).
   A sibling in a test is a tree. Extension to its span is proved below. -/
namespace ATF.Round7C.Contexts

variable {P U B T R V W O : Type} [CommRing R]
    [AddCommGroup V] [Module R V] [AddCommGroup W] [Module R W]
    [AddCommGroup O] [Module R O]

inductive Tree (P U B : Type) where
  | leaf (p : P)
  | step (u : U) (t : Tree P U B)
  | join (b : B) (s t : Tree P U B)

structure Model (P U B T R V O : Type) [CommRing R] [AddCommGroup V] [Module R V]
    [AddCommGroup O] [Module R O] where
  prep : P → V
  step : U → V →ₗ[R] V
  join : B → V →ₗ[R] V →ₗ[R] V
  read : T → V →ₗ[R] O

variable (M : Model P U B T R V O) (N : Model P U B T R W O)

def run : Tree P U B → V
  | .leaf p => M.prep p
  | .step u t => M.step u (run t)
  | .join b s t => M.join b (run s) (run t)

def reach := Submodule.span R (Set.range (run M))

inductive Hole (P U B T : Type) where
  | read (t : T)
  | step (c : Hole P U B T) (u : U)
  | left (c : Hole P U B T) (b : B) (s : Tree P U B)
  | right (c : Hole P U B T) (b : B) (s : Tree P U B)

def effect : Hole P U B T → V →ₗ[R] O
  | .read t => M.read t
  | .step c u => (effect c).comp (M.step u)
  | .left c b s => (effect c).comp ((M.join b).flip (run M s))
  | .right c b s => (effect c).comp (M.join b (run M s))

def equiv (x y : V) := ∀ c, effect M c x = effect M c y

theorem unary_respects {x y : V} (h : equiv M x y) (u : U) :
    equiv M (M.step u x) (M.step u y) := fun c => h (.step c u)

theorem binary_respects {x x' y y' : V} (hx : equiv M x x') (hy : equiv M y y')
    (rx : x' ∈ reach M) (ry : y ∈ reach M) (b : B) :
    equiv M (M.join b x y) (M.join b x' y') := by
  intro c
  have left : effect M c (M.join b x y) = effect M c (M.join b x' y) := by
    clear hy
    induction ry using Submodule.span_induction with
    | mem z h => obtain ⟨s,rfl⟩ := h; exact hx (.left c b s)
    | zero => simp
    | add z w _ _ hz hw => simp only [map_add, hz, hw]
    | smul r z _ hz => simp only [map_smul, hz]
  refine left.trans ?_
  clear left hx
  induction rx using Submodule.span_induction with
  | mem z h => obtain ⟨s,rfl⟩ := h; exact hy (.right c b s)
  | zero => simp
  | add z w _ _ hz hw => simp only [map_add, LinearMap.add_apply, hz, hw]
  | smul r z _ hz => simp only [map_smul, LinearMap.smul_apply, hz]

def pairRun (s : Tree P U B) := (run M s, run N s)
def paired := Submodule.span R (Set.range (pairRun M N))

theorem paired_prep (p : P) : (M.prep p, N.prep p) ∈ paired M N :=
  Submodule.subset_span ⟨.leaf p, rfl⟩

theorem paired_unary (u : U) {x : V × W} (hx : x ∈ paired M N) :
    (M.step u x.1, N.step u x.2) ∈ paired M N := by
  induction hx using Submodule.span_induction with
  | mem x h => obtain ⟨s,rfl⟩ := h; exact Submodule.subset_span ⟨.step u s,rfl⟩
  | zero => simp; exact (paired M N).zero_mem
  | add x y _ _ h k => simpa using (paired M N).add_mem h k
  | smul r x _ h => simpa using (paired M N).smul_mem r h

theorem paired_binary (b : B) {x y : V × W} (hx : x ∈ paired M N) (hy : y ∈ paired M N) :
    (M.join b x.1 y.1, N.join b x.2 y.2) ∈ paired M N := by
  induction hx, hy using Submodule.span_induction₂ with
  | mem_mem x y h k =>
    obtain ⟨s,rfl⟩ := h
    obtain ⟨t,rfl⟩ := k
    exact Submodule.subset_span ⟨.join b s t,rfl⟩
  | zero_left => simp; exact (paired M N).zero_mem
  | zero_right => simp; exact (paired M N).zero_mem
  | add_left x y z _ _ _ h k => simpa using (paired M N).add_mem h k
  | add_right x y z _ _ _ h k => simpa using (paired M N).add_mem h k
  | smul_left r x y _ _ h => simpa using (paired M N).smul_mem r h
  | smul_right r x y _ _ h => simpa using (paired M N).smul_mem r h

theorem paired_read (t : T) (same : ∀ s, M.read t (run M s) = N.read t (run N s))
    {x : V × W} (hx : x ∈ paired M N) : M.read t x.1 = N.read t x.2 := by
  induction hx using Submodule.span_induction with
  | mem x h => obtain ⟨s,rfl⟩ := h; exact same s
  | zero => simp
  | add x y _ _ h k => simp [h,k]
  | smul r x _ h => simp [h]

theorem paired_images :
    (paired M N).map (LinearMap.fst R V W) = reach M ∧
    (paired M N).map (LinearMap.snd R V W) = reach N := by
  unfold paired
  rw [Submodule.map_span, Submodule.map_span, ← Set.range_comp, ← Set.range_comp]
  exact ⟨rfl,rfl⟩

theorem onto_iff :
    (∀ y : W, ∃ x : V, (x,y) ∈ paired M N) ↔ reach N = ⊤ := by
  rw [← (paired_images M N).2, Submodule.eq_top_iff']
  constructor
  · intro h y
    obtain ⟨x,hx⟩ := h y
    exact Submodule.mem_map.mpr ⟨(x,y),hx,rfl⟩
  · intro h y
    obtain ⟨⟨x,w⟩,hx,e⟩ := Submodule.mem_map.mp (h y)
    change w = y at e
    exact ⟨x,e ▸ hx⟩

end ATF.Round7C.Contexts
