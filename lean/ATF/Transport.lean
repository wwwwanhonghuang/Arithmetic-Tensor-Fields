import ATF.Composition

/-! F03. From the executable folds to a necessity-and-sufficiency theorem. -/
namespace ATF.P00
variable {S T : Type} {r : Ops S} {s : Ops T} {f : S → T}
variable {a b c d : Shape}

theorem map_total (h : Laws r) (k : Laws s) (u : Preserves r s f)
    {α : Type} (l : List α) (g : α → S) :
    f (total r l g) = total s l (fun i => f (g i)) := by
  induction l with
  | nil => exact u.zero
  | cons i l ih => rw [total_cons h, total_cons k, u.add, ih]

theorem map_glue (h : Laws r) (k : Laws s) (u : Preserves r s f)
    (y : Table S b c) (x : Table S a b) :
    transport f (glue r y x) = glue s (transport f y) (transport f x) := by
  apply Table.ext
  funext j i
  change f (glue r y x j i) = _
  rw [entry_glue, map_total h k u, entry_glue]
  exact congrArg (total s (indices b)) (funext fun l => u.mul (y j l) (x l i))

theorem gluingLaw (r : Ops S) (s : Ops T) (f : S → T) : GluingLaw r s f :=
  fun h k u _ _ _ x y => map_glue h k u y x

theorem map_beside (u : Preserves r s f) (x : Table S a b) (y : Table S c d) :
    transport f (beside r x y) = beside s (transport f x) (transport f y) :=
  Table.ext (funext fun j => funext fun i => u.mul (x j.1 i.1) (y j.2 i.2))

theorem map_alternatives (h : Laws r) (k : Laws s) (u : Preserves r s f)
    (l : List (Table S a b)) :
    transport f (alternatives r l) = alternatives s (l.map (transport f)) := by
  apply Table.ext
  funext j i
  change f (total r l fun x => x j i) = _
  rw [map_total h k u]
  exact (List.foldl_map (f := transport f) (g := fun z (t : Table T a b) => s.add z (t j i))
    (l := l) (init := s.zero)).symm

theorem map_ident (u : Preserves r s f) (a : Shape) :
    transport f (ident r a) = ident s a := by
  apply Table.ext
  funext i j
  letI : DecidableEq (Idx a) := indexEq a
  change f (if i = j then r.one else r.zero) = (if i = j then s.one else s.zero)
  by_cases e : i = j <;> simp [e, u.one, u.zero]

theorem map_reindex (f : S → T) (p : Relabel a b) (q : Relabel c d) (x : Table S a c) :
    transport f (reindex p q x) = reindex p q (transport f x) := rfl

theorem map_steps (h : Laws r) (k : Laws s) (u : Preserves r s f)
    (x : Table S a a) (n : Nat) :
    transport f (steps r x n) = steps s (transport f x) n := by
  induction n with
  | zero => exact map_ident u a
  | succ n ih => rw [steps, steps, map_glue h k u, ih]

def scalar (x : S) : Table S .empty .empty := ⟨fun _ _ => x⟩

def Compatible (r : Ops S) (s : Ops T) (f : S → T) : Prop :=
  transport f (scalar r.zero) = scalar s.zero ∧
  transport f (scalar r.one) = scalar s.one ∧
  (∀ (a b : Shape) (x y : Table S a b),
    transport f (alternatives r [x,y]) = alternatives s [transport f x, transport f y]) ∧
  (∀ (a b c : Shape) (x : Table S a b) (y : Table S b c),
    transport f (glue r y x) = glue s (transport f y) (transport f x))

theorem transport_iff (h : Laws r) (k : Laws s) (f : S → T) :
    Compatible r s f ↔ Preserves r s f := by
  constructor
  · rintro ⟨z, o, add, mul⟩
    let atUnit := fun t : Table T .empty .empty => t () ()
    refine ⟨congrArg atUnit z, congrArg atUnit o, ?_, ?_⟩
    · intro x y
      have v := congrArg atUnit (add _ _ (scalar x) (scalar y))
      change f (r.add (r.add r.zero x) y) = s.add (s.add s.zero (f x)) (f y) at v
      rwa [h.zeroAdd, k.zeroAdd] at v
    · intro x y
      have v := congrArg atUnit (mul _ _ _ (scalar y) (scalar x))
      change f (r.add r.zero (r.mul x y)) = s.add s.zero (s.mul (f x) (f y)) at v
      rwa [h.zeroAdd, k.zeroAdd] at v
  · intro u
    exact ⟨congrArg scalar u.zero, congrArg scalar u.one, fun _ _ x y =>
      map_alternatives h k u [x,y], fun _ _ _ x y => map_glue h k u y x⟩

end ATF.P00
