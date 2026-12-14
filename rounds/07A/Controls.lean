import Std

/- Integer perturbations of the ternary table in VII. No assumptions on the input table.
   A zero marginal over the integers remains zero after reduction at every precision. -/
namespace ATF.Controls7A

def alt (i : Fin 3) : Int := if i = 0 then 1 else if i = 1 then -1 else 0
def altZ (z : Fin 3) : Int := if z = 0 then 1 else if z = 2 then -1 else 0
def cube (i j z : Fin 3) : Int := alt i * alt j * altZ z
def plane (i j z : Fin 3) : Int := if z = 2 then alt i * alt j else 0

theorem plane_changes_pair : plane 0 1 0 + plane 0 1 1 + plane 0 1 2 = -1 := by
  decide +kernel

theorem cube_preserves_xy (i j : Fin 3) : cube i j 0 + cube i j 1 + cube i j 2 = 0 := by
  revert i j
  decide +kernel

theorem cube_preserves_xz (i z : Fin 3) : cube i 0 z + cube i 1 z + cube i 2 z = 0 := by
  revert i z
  decide +kernel

theorem cube_preserves_yz (j z : Fin 3) : cube 0 j z + cube 1 j z + cube 2 j z = 0 := by
  revert j z
  decide +kernel

theorem cube_cells : cube 0 0 1 = 0 ∧ cube 0 0 0 = 1 := by
  decide +kernel

end ATF.Controls7A

/- The six entries are the edge momenta 01, 02, 03, 12, 13, 23 in that order.
   A vertex sees the incident momenta with the outgoing sign. -/
namespace ATF.Controls7A
abbrev T := Fin 3

def conserved (a b d c e f : T) : Prop :=
  a+b+d = 0 ∧ (0-a)+c+e = 0 ∧ (0-b)+(0-c)+f = 0 ∧ (0-d)+(0-e)+(0-f) = 0

instance (a b d c e f : T) : Decidable (conserved a b d c e f) := by
  unfold conserved
  infer_instance

theorem flow_parameters (a b d c e f : T) :
    conserved a b d c e f ↔ d = 0-(a+b) ∧ e = a-c ∧ f = b+c := by
  unfold conserved
  have h : ∀ x y z : T, x+y+z = 0 ↔ z = 0-(x+y) := by decide +kernel
  have h₂ : ∀ x y : T, 0-((0-x)+y) = x-y := by decide +kernel
  have h₃ : ∀ x y : T, 0-((0-x)+(0-y)) = x+y := by decide +kernel
  rw [h a b d, h (0-a) c e, h (0-b) (0-c) f, h₂ a c, h₃ b c]
  constructor
  · exact fun u => ⟨u.1, u.2.1, u.2.2.1⟩
  · rintro ⟨rfl,rfl,rfl⟩
    refine ⟨rfl,rfl,rfl,?_⟩
    revert a b c
    decide +kernel

-- Colours 0,1 display a,b,c directly. Colours 2,3 display -b,-c,-d.
theorem recover_right (a b c : T) :
    (0-(0-(a+b)))+(0-b) = a ∧ 0-(0-b) = b ∧ 0-(0-c) = c := by
  revert a b c
  decide +kernel

end ATF.Controls7A
