import ATFProofs.Precision

/-! Independent checks on the interfaces of P00 (4), (5) and (7).
A history is represented by its list of local factors. Multiple occurrences
remain separate contributions even when the lists coincide. -/
namespace ATF.Audit
open ATF.P00 ATF.Precision

/-- Direct reduction agrees with every lower projection, including a single digit drop. -/
theorem project_reduce (p : ℕ) {k n : ℕ} (h : k ≤ n) (x : Local p) :
    ZMod.castHom (pow_dvd_pow p h) (ZMod (p^k)) (reduce p n x) = reduce p k x := by
  have e : (ZMod.castHom (pow_dvd_pow p h) (ZMod (p^k))).comp (reduce p n) = reduce p k :=
    IsLocalization.ringHom_ext (denominators p) (RingHom.ext_int _ _)
  exact DFunLike.congr_fun e x

variable {S T : Type} {r : Ops S} {s : Ops T} {f : S → T} {a b c : Shape}

def value (r : Ops S) (xs : List S) : S := xs.foldr r.mul r.one

abbrev Hist (S : Type) (a b : Shape) := Idx b → Idx a → List (List S)

def evaluate (r : Ops S) (H : Hist S a b) : Table S a b :=
  ⟨fun j i => total r (H j i) (value r)⟩

def join (G : Hist S b c) (H : Hist S a b) : Hist S a c :=
  fun k i => (indices b).flatMap fun j =>
    (G k j).flatMap fun y => (H j i).map fun x => y ++ x

private theorem append_value (h : Laws r) (x y : List S) :
    value r (x ++ y) = r.mul (value r x) (value r y) := by
  induction x with
  | nil => exact (h.oneMul _).symm
  | cons z x ih =>
    change r.mul z (value r (x ++ y)) = r.mul (r.mul z (value r x)) (value r y)
    rw [ih, h.mulAssoc]

private theorem flat_total (h : Laws r) {α β : Type} (xs : List α)
    (ys : α → List β) (g : β → S) :
    total r (xs.flatMap ys) g = total r xs (fun x => total r (ys x) g) := by
  unfold total
  rw [List.foldl_flatMap]
  congr 1
  funext z x
  exact foldSeed h _ _ _

/-- The complete matched choices form a Cartesian product at each label.
Additional constraints across the join would need an enlarged interface. -/
theorem evaluate_join (h : Laws r) (G : Hist S b c) (H : Hist S a b) :
    evaluate r (join G H) = glue r (evaluate r G) (evaluate r H) := by
  apply Table.ext
  funext k i
  change total r ((indices b).flatMap _) (value r) = _
  rw [flat_total h, entry_glue]
  apply congrArg (total r (indices b))
  funext j
  rw [flat_total h]
  change _ = r.mul (total r (G k j) (value r)) (total r (H j i) (value r))
  rw [← total_mul h]
  apply congrArg (total r (G k j))
  funext y
  rw [← mul_total h]
  simp only [total, List.foldl_map, append_value h]

theorem map_histories (h : Laws r) (g : Laws s) (u : Preserves r s f) (H : Hist S a b) :
    transport f (evaluate r H) =
      evaluate s (fun j i => (H j i).map (List.map f)) := by
  have val (xs : List S) : f (value r xs) = value s (xs.map f) := by
    induction xs with
    | nil => exact u.one
    | cons x xs ih =>
      change f (r.mul x (value r xs)) = s.mul (f x) (value s (xs.map f))
      rw [u.mul, ih]
  apply Table.ext
  funext j i
  change f (total r (H j i) (value r)) = total s _ (value s)
  rw [map_total h g u]
  simp only [total, List.foldl_map, val]

/-- Each generator supplies its already enumerated finite histories.
This syntax records how these generators are assembled. -/
inductive Program (Label : Shape → Shape → Type) : Shape → Shape → Type where
  | atom {i j} (x : Label i j) : Program Label i j
  | wire (i) : Program Label i i
  | seq {i j k} (g : Program Label j k) (h : Program Label i j) : Program Label i k
  | par {i j k l} (x : Program Label i j) (y : Program Label k l) :
      Program Label (.pair i k) (.pair j l)
  | alt {i j} (x y : Program Label i j) : Program Label i j
  | change {i j k l} (p : Relabel i j) (q : Relabel k l) (x : Program Label i k) :
      Program Label j l

variable {Label : Shape → Shape → Type}

abbrev Rules (S : Type) (Label : Shape → Shape → Type) :=
  ∀ {i j}, Label i j → Hist S i j

def run (r : Ops S) (rules : Rules S Label) :
    {i j : Shape} → Program Label i j → Table S i j
  | _, _, .atom x => evaluate r (rules x)
  | _, _, .wire i => ident r i
  | _, _, .seq g h => glue r (run r rules g) (run r rules h)
  | _, _, .par x y => beside r (run r rules x) (run r rules y)
  | _, _, .alt x y => alternatives r [run r rules x, run r rules y]
  | _, _, .change p q x => reindex p q (run r rules x)

def mapped (f : S → T) (rules : Rules S Label) : Rules T Label :=
  fun x j i => (rules x j i).map (List.map f)

theorem transport_program (h : Laws r) (g : Laws s) (u : Preserves r s f)
    (rules : Rules S Label) (x : Program Label a b) :
    transport f (run r rules x) = run s (mapped f rules) x := by
  induction x with
  | atom x => exact map_histories h g u (rules x)
  | wire i => exact map_ident u i
  | seq x y ih jh => rw [run, run, map_glue h g u, ih, jh]
  | par x y ih jh => rw [run, run, map_beside u, ih, jh]
  | alt x y ih jh =>
    rw [run, run, map_alternatives h g u]
    simp only [List.map_cons, List.map_nil, ih, jh]
  | change p q x ih => rw [run, run, map_reindex, ih]

end ATF.Audit
