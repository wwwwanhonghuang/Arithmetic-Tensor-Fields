import Std

/-!
P00 · Round 2
Executable signatures for the finite interface. Tables have output rows.
The laws below are fields or predicates to be supplied or proved by a model.
No general result about contraction, refinement or physical realizability is assumed.
-/
namespace ATF.P00

/-- Tagged ports with positive cardinality. Pairing fixes an order and bracketing. -/
inductive Shape where
  | empty
  | port (kind : Nat) (extra : Nat)
  | pair (left right : Shape)
  deriving DecidableEq, Repr

def Idx : Shape → Type
  | .empty => Unit
  | .port _ d => Fin (d + 1)
  | .pair a b => Idx a × Idx b

def indices : (a : Shape) → List (Idx a)
  | .empty => [()]
  | .port _ d => List.finRange (d + 1)
  | .pair a b => (indices a).flatMap fun i => (indices b).map fun j => (i, j)

def indexEq : (a : Shape) → DecidableEq (Idx a)
  | .empty => inferInstanceAs (DecidableEq Unit)
  | .port _ d => inferInstanceAs (DecidableEq (Fin (d + 1)))
  | .pair a b =>
    letI : DecidableEq (Idx a) := indexEq a
    letI : DecidableEq (Idx b) := indexEq b
    inferInstanceAs (DecidableEq (Idx a × Idx b))

/-- Arithmetic primitives. Laws are kept separate from computation. -/
structure Ops (S : Type) where
  zero : S
  one : S
  add : S → S → S
  mul : S → S → S

structure Laws {S : Type} (r : Ops S) : Prop where
  addAssoc : ∀ a b c, r.add (r.add a b) c = r.add a (r.add b c)
  addComm : ∀ a b, r.add a b = r.add b a
  zeroAdd : ∀ a, r.add r.zero a = a
  mulAssoc : ∀ a b c, r.mul (r.mul a b) c = r.mul a (r.mul b c)
  mulComm : ∀ a b, r.mul a b = r.mul b a
  oneMul : ∀ a, r.mul r.one a = a
  zeroMul : ∀ a, r.mul r.zero a = r.zero
  distrib : ∀ a b c, r.mul a (r.add b c) = r.add (r.mul a b) (r.mul a c)
  nontrivial : r.zero ≠ r.one

variable {S T : Type} {a b c d : Shape}

structure Preserves (r : Ops S) (s : Ops T) (f : S → T) : Prop where
  zero : f r.zero = s.zero
  one : f r.one = s.one
  add : ∀ x y, f (r.add x y) = s.add (f x) (f y)
  mul : ∀ x y, f (r.mul x y) = s.mul (f x) (f y)

/-- Table S a b represents a map from input a to output b. -/
@[ext] structure Table (S : Type) (a b : Shape) where
  entry : Idx b → Idx a → S

instance : CoeFun (Table S a b) (fun _ => Idx b → Idx a → S) := ⟨Table.entry⟩

def ident (r : Ops S) (a : Shape) : Table S a a :=
  ⟨fun i j => @ite S (i = j) (indexEq a i j) r.one r.zero⟩

def sumOver (r : Ops S) (a : Shape) (f : Idx a → S) : S :=
  (indices a).foldl (fun t i => r.add t (f i)) r.zero

def glue (r : Ops S) (g : Table S b c) (f : Table S a b) : Table S a c :=
  ⟨fun k i => sumOver r b fun j => r.mul (g k j) (f j i)⟩

def beside (r : Ops S) (f : Table S a b) (g : Table S c d) :
    Table S (.pair a c) (.pair b d) :=
  ⟨fun ij kl => r.mul (f ij.1 kl.1) (g ij.2 kl.2)⟩

def alternatives (r : Ops S) (xs : List (Table S a b)) : Table S a b :=
  ⟨fun i j => xs.foldl (fun t f => r.add t (f i j)) r.zero⟩

def transport (f : S → T) (x : Table S a b) : Table T a b :=
  ⟨fun j i => f (x j i)⟩

/-- This proposition is a proof obligation, not a registered theorem. -/
def GluingLaw (r : Ops S) (s : Ops T) (f : S → T) : Prop :=
  Laws r → Laws s → Preserves r s f →
  ∀ (a b c : Shape) (x : Table S a b) (y : Table S b c),
    transport f (glue r y x) = glue s (transport f y) (transport f x)

def steps (r : Ops S) (s : Table S b b) : Nat → Table S b b
  | 0 => ident r b
  | n+1 => glue r s (steps r s n)

/-- The encoding must have a specified left inverse. -/
def Split (r : Ops S) (e : Table S a b) (d : Table S b a) : Prop :=
  glue r d e = ident r a

def FullReturn (r : Ops S) (k : Table S a a) (s : Table S b b)
    (e : Table S a b) (n : Nat) : Prop :=
  glue r (steps r s n) e = glue r e k

def DecodedReturn (r : Ops S) (k : Table S a a) (s : Table S b b)
    (e : Table S a b) (d : Table S b a) (n : Nat) : Prop :=
  glue r d (glue r (steps r s n) e) = k

def SameObservation {Y : Type} (obs : Table S a b → Y) (x y : Table S a b) : Prop :=
  obs x = obs y

def natOps : Ops Nat := ⟨0, 1, Nat.add, Nat.mul⟩

theorem natLaws : Laws natOps :=
  ⟨Nat.add_assoc, Nat.add_comm, Nat.zero_add, Nat.mul_assoc, Nat.mul_comm,
   Nat.one_mul, Nat.zero_mul, Nat.mul_add, by decide⟩

end ATF.P00
