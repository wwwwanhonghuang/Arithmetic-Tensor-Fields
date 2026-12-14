import P00
import Boundary

/- Finite regression tests for the interface. All decisions use kernel reduction. -/
namespace ATF.P00.Tests

def bit := Shape.port 0 1
def otherBit := Shape.port 1 1
def trit := Shape.port 2 2

def lo : Fin 2 := 0
def hi : Fin 2 := 1

def start : Table Nat .empty bit := ⟨fun _ _ => 1⟩
def finish : Table Nat bit .empty := ⟨fun _ _ => 1⟩

theorem twoPaths : glue natOps finish start () () = 2 := by decide
theorem disappears : transport (fun n : Nat => n % 2) (glue natOps finish start) () () = 0 := by decide
theorem emptyIsUnit : (indices .empty).length = 1 := by decide
theorem orderSize : (indices (.pair bit trit)).length = 6 := by decide
theorem twoCopies : alternatives natOps [start, start] lo () = 2 := by decide

def x : Table Nat .empty bit := ⟨fun i _ => if i.val == 0 then 1 else 0⟩
def y : Table Nat .empty bit := ⟨fun i _ => if i.val == 1 then 1 else 0⟩
theorem ordered : beside natOps x y (lo,hi) ((),()) = 1 ∧
    beside natOps x y (hi,lo) ((),()) = 0 := by decide

/-- A register hidden by decoding. One swap changes the register. -/
def fine := Shape.pair bit otherBit
def encode : Table Nat bit fine :=
  ⟨fun ij k => if ij.1.val == k.val && ij.2.val == 0 then 1 else 0⟩
def decode : Table Nat fine bit :=
  ⟨fun k ij => if k.val == ij.1.val then 1 else 0⟩
def flip : Table Nat fine fine :=
  ⟨fun ij kl => if ij.1.val == kl.1.val && ij.2.val != kl.2.val then 1 else 0⟩
theorem decodedEntry : glue natOps decode (glue natOps flip encode) lo lo = 1 := by decide
theorem fullEntry : glue natOps flip encode (lo,lo) lo = 0 ∧ encode (lo,lo) lo = 1 := by decide

theorem splitWitness : Split natOps encode decode := by
  apply Table.ext
  funext i j
  change Fin 2 at i j
  match i, j with
  | 0, 0 | 0, 1 | 1, 0 | 1, 1 => rfl

theorem decodedWitness : DecodedReturn natOps (ident natOps bit) flip encode decode 1 := by
  apply Table.ext
  funext i j
  change Fin 2 at i j
  match i, j with
  | 0, 0 | 0, 1 | 1, 0 | 1, 1 => rfl

theorem noFullWitness : ¬ FullReturn natOps (ident natOps bit) flip encode 1 := by
  intro h
  have he := congrArg (fun t : Table Nat bit fine => t (lo,lo) lo) h
  exact Nat.zero_ne_one he

def existsOps : Ops Bool := ⟨false, true, (· || ·), (· && ·)⟩
def parityOps : Ops Bool := ⟨false, true, (· ^^ ·), (· && ·)⟩

theorem existsLaws : Laws existsOps := by constructor <;> decide
theorem parityLaws : Laws parityOps := by constructor <;> decide

def live : Table Bool .empty bit := ⟨fun _ _ => true⟩
def accept : Table Bool bit .empty := ⟨fun _ _ => true⟩
theorem twoInterpretations :
    glue existsOps accept live () () = true ∧ glue parityOps accept live () () = false := by decide

def labelOf : Fin 3 → ATF.Label
  | 0 => .a
  | 1 => .b
  | _ => .c

def kernel : Table Nat trit trit :=
  ⟨fun j i => ATF.weight (labelOf j) (labelOf i)⟩
theorem pilotEntry : steps natOps kernel 2 (1 : Fin 3) (0 : Fin 3) = ATF.walk 2 .b .a := by decide

#print axioms ATF.P00.natLaws
#print axioms existsLaws
#print axioms parityLaws
#print axioms twoInterpretations
#print axioms twoPaths
#print axioms emptyIsUnit
#print axioms orderSize
#print axioms twoCopies
#print axioms splitWitness
#print axioms decodedWitness
#print axioms noFullWitness
#print axioms disappears
#print axioms ordered
#print axioms decodedEntry
#print axioms fullEntry
#print axioms pilotEntry

end ATF.P00.Tests
