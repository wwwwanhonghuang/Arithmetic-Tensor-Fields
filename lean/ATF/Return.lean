import ATF.Transport

/-! F05. Return at all sampled times for a fixed transition and split. -/
namespace ATF.P00
variable {S T : Type} {r : Ops S} {s : Ops T} {a b c : Shape}
variable {k : Table S a a} {t : Table S b b}
variable {e : Table S a b} {l : Table S b a} {n : Nat}

theorem steps_add (h : Laws r) (t : Table S b b) (m n : Nat) :
    steps r t (m+n) = glue r (steps r t m) (steps r t n) := by
  induction m with
  | zero => rw [Nat.zero_add, steps, ident_glue h]
  | succ m ih => rw [Nat.succ_add, steps, ih, steps, glue_assoc h]

theorem full_decoded (h : Laws r) (sp : Split r e l) (full : FullReturn r k t e n) :
    DecodedReturn r k t e l n := by
  unfold Split at sp
  unfold FullReturn at full
  unfold DecodedReturn
  rw [full, ← glue_assoc h, sp, ident_glue h]

theorem full_repeat (h : Laws r) (full : FullReturn r k t e n) (j : Nat) :
    FullReturn r (steps r k j) t e (n*j) := by
  unfold FullReturn at *
  induction j with
  | zero => rw [Nat.mul_zero, steps, steps, ident_glue h, glue_ident h]
  | succ j ih =>
    rw [Nat.mul_succ, Nat.add_comm (n*j), steps_add h, glue_assoc h, ih,
        ← glue_assoc h, full, glue_assoc h, steps]

theorem read_every_time (h : Laws r) (sp : Split r e l)
    (full : FullReturn r k t e n) (j : Nat) :
    glue r l (glue r (steps r t (n*j)) e) = steps r k j :=
  full_decoded h sp (full_repeat h full j)

theorem full_chain (h : Laws r) {u : Table S c c} {d : Table S b c} {m : Nat}
    (first : FullReturn r k t e n) (second : FullReturn r t u d m) :
    FullReturn r k u (glue r d e) (m*n) := by
  have combined := full_repeat h second n
  unfold FullReturn at *
  rw [← glue_assoc h, combined, glue_assoc h, first, glue_assoc h]

theorem split_chain (h : Laws r) {d : Table S b c} {z : Table S c b}
    (first : Split r e l) (second : Split r d z) :
    Split r (glue r d e) (glue r l z) := by
  unfold Split at *
  rw [glue_assoc h, ← glue_assoc h z, second, ident_glue h, first]

/-- A return equation may be exact only in a readout ring. -/
theorem read_reduced (h : Laws r) (hs : Laws s) {f : S → T} (u : Preserves r s f)
    (sp : Split r e l)
    (modular : transport f (glue r (steps r t n) e) = transport f (glue r e k))
    (j : Nat) :
    transport f (glue r l (glue r (steps r t (n*j)) e)) = transport f (steps r k j) := by
  have sp' : Split s (transport f e) (transport f l) := by
    unfold Split at *
    rw [← map_glue h hs u, sp, map_ident u]
  simp only [map_glue h hs u, map_steps h hs u] at modular ⊢
  exact read_every_time hs sp' modular j

/- A decoder that discards a bit can miss a change visible one block later. -/
namespace Cycle
def bit := Shape.port 0 1
def four := Shape.port 1 3
def encode : Table Nat bit four :=
  ⟨fun i j => if i.val = 2*j.val then 1 else 0⟩
def decode : Table Nat four bit :=
  ⟨fun i j => if i.val = j.val / 2 then 1 else 0⟩
def shift : Table Nat four four :=
  ⟨fun i j => if i.val = (j.val+1) % 4 then 1 else 0⟩

private def lo : Fin 2 := 0
private def hi : Fin 2 := 1

private theorem bit_ext (x y : Table Nat bit bit)
    (h00 : x lo lo = y lo lo) (h01 : x lo hi = y lo hi)
    (h10 : x hi lo = y hi lo) (h11 : x hi hi = y hi hi) : x = y := by
  apply Table.ext
  funext i j
  change Fin 2 at i j
  match i, j with
  | 0, 0 => exact h00
  | 0, 1 => exact h01
  | 1, 0 => exact h10
  | 1, 1 => exact h11

theorem no_iteration :
    Split natOps encode decode ∧
    DecodedReturn natOps (ident natOps bit) shift encode decode 1 ∧
    ¬ DecodedReturn natOps (steps natOps (ident natOps bit) 2) shift encode decode 2 := by
  refine ⟨bit_ext _ _ rfl rfl rfl rfl, bit_ext _ _ rfl rfl rfl rfl, ?_⟩
  intro bad
  have eq := congrArg (fun x : Table Nat bit bit => x lo lo) bad
  exact Nat.zero_ne_one eq
end Cycle
end ATF.P00
