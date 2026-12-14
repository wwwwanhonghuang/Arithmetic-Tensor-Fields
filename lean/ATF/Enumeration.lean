import P00

/-! F01. The enumerator used by P00 is complete, duplicate-free and correctly sized. -/
namespace ATF.P00

def size : Shape → Nat
  | .empty => 1
  | .port _ d => d + 1
  | .pair a b => size a * size b

theorem covers (a : Shape) (x : Idx a) : x ∈ indices a := by
  induction a with
  | empty => cases x; exact List.mem_cons_self
  | port _ _ => exact List.mem_finRange x
  | pair a b ha hb =>
    exact List.mem_flatMap.mpr ⟨x.1, ha x.1, List.mem_map.mpr ⟨x.2, hb x.2, rfl⟩⟩

theorem uniqueIndices (a : Shape) : (indices a).Nodup := by
  induction a with
  | empty => exact List.nodup_cons.mpr ⟨List.not_mem_nil, List.Pairwise.nil⟩
  | port _ _ => exact List.nodup_finRange _
  | pair a b ha hb =>
    apply List.pairwise_flatMap.mpr
    constructor
    · intro x _
      exact List.pairwise_map.mpr (hb.imp (fun ne h => ne (congrArg Prod.snd h)))
    · apply ha.imp
      intro i j hij x hx y hy he
      obtain ⟨u, _, rfl⟩ := List.mem_map.mp hx
      obtain ⟨v, _, rfl⟩ := List.mem_map.mp hy
      exact hij (congrArg Prod.fst he)

private theorem cart_length {α β : Type} (l : List α) (k : List β) :
    (l.flatMap fun i => k.map fun j => (i,j)).length = l.length * k.length := by
  induction l with
  | nil => simp
  | cons i l ih =>
    rw [List.flatMap_cons, List.length_append, List.length_map, ih,
        List.length_cons, Nat.succ_mul, Nat.add_comm]

theorem size_indices (a : Shape) : (indices a).length = size a := by
  induction a with
  | empty => rfl
  | port _ _ => exact List.length_finRange
  | pair a b ha hb => exact (cart_length (indices a) (indices b)).trans (by rw [ha, hb, size])

/-- An explicit boundary bijection. No external finite-type library is required. -/
structure Relabel (a b : Shape) where
  toFun : Idx a → Idx b
  invFun : Idx b → Idx a
  left : ∀ i, invFun (toFun i) = i
  right : ∀ i, toFun (invFun i) = i

namespace Relabel
variable {a b c : Shape}

def refl (a : Shape) : Relabel a a := ⟨id, id, fun _ => rfl, fun _ => rfl⟩

def inverse (p : Relabel a b) : Relabel b a := ⟨p.invFun, p.toFun, p.right, p.left⟩

def comp (q : Relabel b c) (p : Relabel a b) : Relabel a c :=
  ⟨fun i => q.toFun (p.toFun i), fun k => p.invFun (q.invFun k),
    fun i => by rw [q.left, p.left], fun k => by rw [p.right, q.right]⟩

def assoc (a b c : Shape) : Relabel (.pair (.pair a b) c) (.pair a (.pair b c)) :=
  ⟨fun x => (x.1.1,x.1.2,x.2), fun y => ((y.1,y.2.1),y.2.2), fun _ => rfl, fun _ => rfl⟩

def flip (a b : Shape) : Relabel (.pair a b) (.pair b a) :=
  ⟨fun x => (x.2,x.1), fun y => (y.2,y.1), fun _ => rfl, fun _ => rfl⟩

theorem injective (p : Relabel a b) : Function.Injective p.toFun :=
  fun {x y} h => (p.left x).symm.trans ((congrArg p.invFun h).trans (p.left y))

theorem enumerates (p : Relabel a b) : ((indices a).map p.toFun).Perm (indices b) := by
  have h : ((indices a).map p.toFun).Nodup :=
    List.pairwise_map.mpr ((uniqueIndices a).imp (fun ne e => ne (p.injective e)))
  apply (List.perm_ext_iff_of_nodup h (uniqueIndices b)).mpr
  exact fun y => ⟨fun _ => covers b y,
    fun _ => List.mem_map.mpr ⟨p.invFun y, covers _ _, p.right y⟩⟩

end Relabel
end ATF.P00
