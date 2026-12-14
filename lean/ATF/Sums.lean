import ATF.Enumeration

/-! Lemmas for the exact left fold in the finite evaluator. No algebraic instances
are inferred for the coefficient type. This permits multiple readings of Bool. -/
namespace ATF.P00
variable {S : Type} {r : Ops S} {α β : Type}

def total (r : Ops S) (xs : List α) (f : α → S) : S :=
  xs.foldl (fun z x => r.add z (f x)) r.zero

theorem Laws.addZero (h : Laws r) (x : S) : r.add x r.zero = x :=
  (h.addComm _ _).trans (h.zeroAdd _)
theorem Laws.mulZero (h : Laws r) (x : S) : r.mul x r.zero = r.zero :=
  (h.mulComm _ _).trans (h.zeroMul _)
theorem Laws.mulOne (h : Laws r) (x : S) : r.mul x r.one = x :=
  (h.mulComm _ _).trans (h.oneMul _)

theorem foldSeed (h : Laws r) (xs : List α) (f : α → S) (z : S) :
    xs.foldl (fun t i => r.add t (f i)) z = r.add z (total r xs f) := by
  induction xs generalizing z with
  | nil => exact (h.addZero z).symm
  | cons i xs ih =>
    simp only [total, List.foldl_cons, h.zeroAdd] at *
    rw [ih, h.addAssoc, ← ih (f i)]

theorem total_cons (h : Laws r) (i : α) (xs : List α) (f : α → S) :
    total r (i :: xs) f = r.add (f i) (total r xs f) := by
  unfold total
  rw [List.foldl_cons, h.zeroAdd]
  exact foldSeed h _ _ _

theorem total_zero (h : Laws r) (xs : List α) :
    total r xs (fun _ => r.zero) = r.zero := by
  induction xs with
  | nil => rfl
  | cons _ _ ih => rw [total_cons h, h.zeroAdd, ih]

theorem total_add (h : Laws r) (xs : List α) (f g : α → S) :
    total r xs (fun i => r.add (f i) (g i)) = r.add (total r xs f) (total r xs g) := by
  induction xs with
  | nil => exact (h.zeroAdd _).symm
  | cons i xs ih =>
    rw [total_cons h, total_cons h i xs f, total_cons h i xs g, ih,
        h.addAssoc, ← h.addAssoc (g i), h.addComm (g i), h.addAssoc, h.addAssoc]

theorem total_mul (h : Laws r) (xs : List α) (f : α → S) (z : S) :
    total r xs (fun i => r.mul (f i) z) = r.mul (total r xs f) z := by
  induction xs with
  | nil => exact (h.zeroMul z).symm
  | cons i xs ih =>
    rw [total_cons h, total_cons h i xs f, ih, h.mulComm _ z, h.mulComm _ z,
        h.mulComm _ z, h.distrib]

theorem mul_total (h : Laws r) (xs : List α) (z : S) (f : α → S) :
    total r xs (fun i => r.mul z (f i)) = r.mul z (total r xs f) := by
  simp only [h.mulComm z, total_mul h]

theorem total_swap (h : Laws r) (xs : List α) (ys : List β) (f : α → β → S) :
    total r xs (fun i => total r ys (f i)) =
    total r ys (fun j => total r xs (fun i => f i j)) := by
  induction xs with
  | nil => exact (total_zero h ys).symm
  | cons i xs ih => simp only [total_cons h, ih, total_add h]

theorem total_perm (h : Laws r) {xs ys : List α} (hp : xs.Perm ys) (f : α → S) :
    total r xs f = total r ys f := by
  apply hp.foldl_eq'
  intro i _ j _ z
  exact (h.addAssoc z (f i) (f j)).trans
    ((congrArg (r.add z) (h.addComm _ _)).trans (h.addAssoc z (f j) (f i)).symm)

theorem total_single (h : Laws r) [DecidableEq α] (xs : List α) (i : α)
    (hi : i ∈ xs) (hn : xs.Nodup) (z : S) :
    total r xs (fun j => if j = i then z else r.zero) = z := by
  have p := List.perm_cons_erase hi
  have hn' := (List.nodup_cons.mp (p.nodup_iff.mp hn)).1
  rw [total_perm h p, total_cons h, ite_eq_left rfl]
  have aux : ∀ l : List α, i ∉ l →
      total r l (fun j => if j = i then z else r.zero) = r.zero := by
    intro l
    induction l with
    | nil => intro _; rfl
    | cons j l ih =>
      intro hj
      rw [total_cons h, ite_eq_right (show j ≠ i from fun e => hj (List.mem_cons.mpr (.inl e.symm))),
          h.zeroAdd, ih (fun hmem => hj (List.mem_cons_of_mem _ hmem))]
  rw [aux _ hn', h.addZero]

theorem total_pair (h : Laws r) (xs : List α) (ys : List β) (f : α × β → S) :
    total r (xs.flatMap fun i => ys.map fun j => (i,j)) f =
    total r xs (fun i => total r ys fun j => f (i,j)) := by
  unfold total
  rw [List.foldl_flatMap]
  congr 1
  funext z i
  rw [List.foldl_map]
  exact foldSeed h ys (fun j => f (i,j)) z

theorem total_relabel (h : Laws r) {a b : Shape} (p : Relabel a b) (f : Idx b → S) :
    sumOver r b f = sumOver r a (fun i => f (p.toFun i)) := by
  change total r (indices b) f = _
  rw [← total_perm h p.enumerates]
  exact List.foldl_map

end ATF.P00
