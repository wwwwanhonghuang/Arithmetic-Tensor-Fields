"""Compare the Lean integer data with the original rational constructions."""
import ast
from fractions import Fraction as Q
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / "../03/reuse"), str(HERE / "../03/refine")]
from check import construction, eye, mm, power
from check_refinement import cycle, TARGET, kernel


def read_tables():
    src = (HERE / "../../lean/ATF/Witness.lean").read_text()
    entries = re.findall(r"def ([tel][579]|coarse|unit3) : Table := ⟨(\d+),\s*(\[.*?\])⟩", src, re.S)
    assert len(entries) == 11
    result = {}
    for name, denominator, data in entries:
        d = int(denominator)
        assert d > 0 and d % 2 == 1 and name not in result
        nums = ast.literal_eval(data)
        assert all(len(r) == len(nums[0]) for r in nums)
        assert all(sum(col) == d for col in zip(*nums))
        assert all(type(x) is int and x >= 0 for r in nums for x in r)
        result[name] = [[Q(x, d) for x in row] for row in nums]
    return result


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    tables = read_tables()
    k = [list(r) for r in kernel(TARGET)]
    assert tables["coarse"] == k and tables["unit3"] == eye(3)
    for n in (5, 7, 9):
        t, e, l = (tables[f"{x}{n}"] for x in "tel")
        old = cycle(8, TARGET) if n == 9 else construction(8, (n-3)//2, 101)
        assert [t, e, l] == [[list(r) for r in m] for m in old]
        assert len(t) == n and min(map(min, t)) > 0 and mm(l, e) == eye(3)
        u = power(t, 8)
        full = mm(u, e) == mm(e, k)
        assert full == (n == 9)
        answers = [mm(l, mm(power(u, j), e)) == power(k, j) for j in (1, 2, 3)]
        assert answers == [True, n >= 7, n == 9]
        print(f"D={n} matched the Round 3 matrices, readouts {answers}, full return {full}.")


if __name__ == "__main__":
    main()
