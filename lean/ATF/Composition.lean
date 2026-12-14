import ATF.Sums

/-! F02. Exact laws for typed composition, parallel product and changes of boundary. -/
namespace ATF.P00
variable {S : Type} {r : Ops S} {a b c d e f : Shape}

theorem entry_glue (r : Ops S) (y : Table S b c) (x : Table S a b) (k : Idx c) (i : Idx a) :
    glue r y x k i = total r (indices b) (fun j => r.mul (y k j) (x j i)) := rfl

theorem glue_assoc (h : Laws r) (z : Table S c d) (y : Table S b c) (x : Table S a b) :
    glue r (glue r z y) x = glue r z (glue r y x) := by
  apply Table.ext
  funext l i
  simp only [entry_glue]
  simp only [← total_mul h, ← mul_total h, h.mulAssoc]
  exact total_swap h (indices b) (indices c)
    (fun j k => r.mul (z l k) (r.mul (y k j) (x j i)))

private theorem pickLeft (h : Laws r) (a : Shape) (f : Idx a → S) (i : Idx a) :
    total r (indices a) (fun j => r.mul (ident r a i j) (f j)) = f i := by
  letI : DecidableEq (Idx a) := indexEq a
  refine Eq.trans ?_ (total_single h (indices a) i (covers _ _) (uniqueIndices _) (f i))
  apply congrArg (total r (indices a))
  funext j
  change r.mul (if i = j then r.one else r.zero) (f j) = _
  by_cases he : i = j
  · subst j; simp [h.oneMul]
  · simp [he, Ne.symm he, h.zeroMul]

private theorem pickRight (h : Laws r) (a : Shape) (f : Idx a → S) (i : Idx a) :
    total r (indices a) (fun j => r.mul (f j) (ident r a j i)) = f i := by
  letI : DecidableEq (Idx a) := indexEq a
  refine Eq.trans ?_ (total_single h (indices a) i (covers _ _) (uniqueIndices _) (f i))
  apply congrArg (total r (indices a))
  funext j
  change r.mul (f j) (if j = i then r.one else r.zero) = _
  by_cases he : j = i
  · subst j; simp [h.mulOne]
  · simp [he, h.mulZero]

theorem ident_glue (h : Laws r) (x : Table S a b) : glue r (ident r b) x = x := by
  apply Table.ext
  exact funext fun j => funext fun i => pickLeft h b (fun u => x u i) j

theorem glue_ident (h : Laws r) (x : Table S a b) : glue r x (ident r a) = x := by
  apply Table.ext
  exact funext fun j => funext fun i => pickRight h a (x j) i

theorem interchange (h : Laws r)
    (x : Table S a b) (y : Table S b c) (u : Table S d e) (v : Table S e f) :
    glue r (beside r y v) (beside r x u) = beside r (glue r y x) (glue r v u) := by
  apply Table.ext
  funext l i
  let g := fun j : Idx b × Idx e =>
    r.mul (r.mul (y l.1 j.1) (v l.2 j.2)) (r.mul (x j.1 i.1) (u j.2 i.2))
  refine (total_pair h (indices b) (indices e) g).trans ?_
  change _ = r.mul (glue r y x l.1 i.1) (glue r v u l.2 i.2)
  rw [entry_glue, entry_glue, ← total_mul h]
  apply congrArg (total r (indices b))
  funext j
  rw [← mul_total h]
  apply congrArg (total r (indices e))
  funext k
  dsimp [g]
  rw [h.mulAssoc, ← h.mulAssoc (v _ _), h.mulComm (v _ _), h.mulAssoc, h.mulAssoc]

def permutation (r : Ops S) (p : Relabel a b) : Table S a b :=
  ⟨fun j i => ident r b j (p.toFun i)⟩

theorem permutation_refl (r : Ops S) (a : Shape) :
    permutation r (Relabel.refl a) = ident r a := rfl

theorem permutation_comp (h : Laws r) (q : Relabel b c) (p : Relabel a b) :
    glue r (permutation r q) (permutation r p) = permutation r (q.comp p) := by
  apply Table.ext
  exact funext fun j => funext fun i => pickRight h b (permutation r q j) (p.toFun i)

theorem permutation_inverse (h : Laws r) (p : Relabel a b) :
    glue r (permutation r p.inverse) (permutation r p) = ident r a := by
  rw [permutation_comp h]
  apply Table.ext
  funext j i
  exact congrArg (ident r a j) (p.left i)

def reindex (p : Relabel a b) (q : Relabel c d) (x : Table S a c) : Table S b d :=
  ⟨fun j i => x (q.invFun j) (p.invFun i)⟩

theorem reindex_glue (h : Laws r) (p : Relabel a b) (q : Relabel c d) (t : Relabel e f)
    (y : Table S c e) (x : Table S a c) :
    glue r (reindex q t y) (reindex p q x) = reindex p t (glue r y x) := by
  apply Table.ext
  funext j i
  exact (total_relabel h q.inverse
    (fun k => r.mul (y (t.invFun j) k) (x k (p.invFun i)))).symm

theorem reindex_permutation (h : Laws r) (p : Relabel a b) (q : Relabel c d)
    (x : Table S a c) :
    reindex p q x = glue r (permutation r q) (glue r x (permutation r p.inverse)) := by
  apply Table.ext
  funext j i
  let g := glue r x (permutation r p.inverse)
  have hq : ∀ k, permutation r q j k = ident r c (q.invFun j) k := by
    intro k
    letI : DecidableEq (Idx c) := indexEq c
    letI : DecidableEq (Idx d) := indexEq d
    change (if j = q.toFun k then r.one else r.zero) =
      (if q.invFun j = k then r.one else r.zero)
    have iff : j = q.toFun k ↔ q.invFun j = k :=
      ⟨fun s => (congrArg q.invFun s).trans (q.left k),
       fun s => (q.right j).symm.trans (congrArg q.toFun s)⟩
    simp only [iff]
  change x (q.invFun j) (p.invFun i) = glue r (permutation r q) g j i
  rw [entry_glue]
  simp only [hq]
  exact ((pickLeft h c (fun k => g k i) (q.invFun j)).trans
    (pickRight h a (x (q.invFun j)) (p.invFun i))).symm

end ATF.P00
