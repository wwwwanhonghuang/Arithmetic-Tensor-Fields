import Review7C.Graphs

/- Cleared weights of a branched disk family before the collar, B13.
   There are s unchanged disks and one disk whose exponent changes.
   Its denominator is x = 7^m. The original value is 7. -/
namespace ATF.Round7C.Sheets
open ATF.Round7C.Graphs

def center (s : Nat) (x : Int) := 9^s * (x+2)
def side (s : Nat) (x : Int) := 6^s * (x-1)
def total (s : Nat) (x : Int) := center s x + 2*side s x

private theorem mul_unit {x y : Int} (ox : odd x) (oy : odd y) : odd (x*y) := by
  obtain ⟨u,rfl⟩ := ox
  obtain ⟨v,rfl⟩ := oy
  exact ⟨2*u*v+u+v, by grind only⟩

private theorem power_unit {x : Int} (hx : odd x) (s : Nat) : odd (x^s) := by
  induction s with
  | zero => exact ⟨0,by simp⟩
  | succ s ih => rw [Int.pow_succ]; exact mul_unit ih hx

theorem units (s m : Nat) : odd ((7:Int)^s * 7^m) ∧ odd (total s (7^m)) := by
  have h7 : odd 7 := ⟨3,rfl⟩
  have ox := power_unit h7 m
  refine ⟨mul_unit (power_unit h7 s) ox, ?_⟩
  obtain ⟨u,hu⟩ := ox
  have hp : odd (7^m+2) := ⟨u+1,by omega⟩
  obtain ⟨w,hw⟩ := mul_unit (power_unit (show odd 9 from ⟨4,rfl⟩) s) hp
  exact ⟨w+side s (7^m),by unfold total center; omega⟩

theorem differences (s h : Nat) (x : Int) (hx : exactAt h (x-7)) :
    exactAt (h+1) (7*center s x - x*center s 7) ∧
    exactAt (h+s) (7*side s x - x*side s 7) ∧
    exactAt (h+s) (side s x * total s 7 - side s 7 * total s x) ∧
    exactAt (h+s+1) (center s x * total s 7 - center s 7 * total s x) := by
  obtain ⟨w,hw,ow⟩ := hx
  have o3 : odd 3 := ⟨1,rfl⟩
  have o9 := power_unit (show odd 9 from ⟨4,rfl⟩) s
  have o := mul_unit (power_unit o3 s) ow
  have z := mul_unit (mul_unit o3 o9) o
  have neg {y : Int} (hy : odd y) : odd (-y) := by
    obtain ⟨u,rfl⟩ := hy
    exact ⟨-u-1,by omega⟩
  have pow : (6:Int)^s = 2^s*3^s := by change (2*3:Int)^s = _; exact Int.mul_pow
  refine ⟨⟨_,?_,neg (mul_unit o9 ow)⟩,⟨_,?_,o⟩,⟨_,?_,z⟩,⟨_,?_,neg z⟩⟩ <;>
    simp only [total,center,side,pow,Int.pow_add,Int.pow_one] <;>
    grind only

/-- Doubling one disk leaves raw precision two. The normalized minimum
    grows as s+1 for s ≥ 1. The two cross products use odd denominators. -/
theorem doubling (s : Nat) :
    exactAt 2 (7*center (s+1) 49 - 49*center (s+1) 7) ∧
    exactAt (s+2) (7*side (s+1) 49 - 49*side (s+1) 7) ∧
    exactAt (s+2) (side (s+1) 49 * total (s+1) 7 - side (s+1) 7 * total (s+1) 49) ∧
    exactAt (s+3) (center (s+1) 49 * total (s+1) 7 - center (s+1) 7 * total (s+1) 49) := by
  have d := differences (s+1) 1 49 ⟨21,rfl,10,rfl⟩
  rw [show 1+(s+1) = s+2 by omega] at d
  exact d

end ATF.Round7C.Sheets
