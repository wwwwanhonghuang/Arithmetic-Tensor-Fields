"""Index and independently test the reviewed claims, including the shared probability law."""
from collections import Counter
import csv
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def rows(path):
    with path.open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def index():
    earlier = rows(HERE.parent / "06/Evidence.csv")
    current = rows(HERE / "Review.csv")
    statements = (HERE / "Statements.txt").read_text()
    names = set(re.findall(r"^@?(ATF\.Review\.[\w.]+)", statements, re.M))
    assert len(names) == 16
    linked = []
    assert len(earlier) == len(current) == 26
    for old, new in zip(earlier, current):
        assert (old["id"], old["paper"], old["scope"]) == (new["id"], new["paper"], new["prior_scope"])
        assert new["revision"] and new["qualification"]
        assert (HERE / new["note"]).is_file()
        linked.extend(new["new_lean"].split())
    assert len(linked) == len(names) and set(linked) == names
    print("Review matched 26 prior claims, six review notes and all 16 new theorem names.")
    print(", ".join(f"{kind} {count}" for kind, count in sorted(Counter(x["action"] for x in current).items())))


def channel():
    # II, V, VI, VII. Work in the raw 27-label basis, without diagonalizing.
    states = list(product(range(3), repeat=3))
    d = 3*7**3
    def covariance(y, x):
        return sum(prod(2 + ((u+h)%3 == v) for u, v in zip(x, y)) for h in range(3))

    mat = [[covariance(y, x) for x in states] for y in states]
    assert all(sum(col) == d for col in zip(*mat))
    column, den = [1]+[0]*26, 1
    for length in range(1, 17):
        column = [sum(v*w for v, w in zip(row, column)) for row in mat]
        den *= d
        q = 7**length
        for y, raw in zip(states, column):
            from_center = sum(prod(q-1+3*(u==h) for u in y) for h in range(3))
            a, b, c = y
            pair = 3*((a==b)+(b==c)+(a==c))-3
            total = 3*(sum(y)%3==0)-1
            assert F(raw, den) == F(from_center, 81*q**3) == F(q**3+q*pair+total, 27*q**3)
        for k in range(1, 10):
            m = 2**k
            # Return of an individual arm to identity, and of a path to its first step.
            arm = ((q-1)//3) % m == 0
            path = all((raw*d-row[0]*den) % m == 0 for raw, row in zip(column, mat))
            assert arm == (pow(7, length, m) == 1)
            assert path == (pow(7, length-1, m) == 1)
    print("II/V/VI/VII: 432 cells across 16 lengths. Arm and path criteria checked at 144 settings.")


def splits():
    # IV, within the positive consecutive offset model. Compare all adjacent ratios
    # by equating matched offsets in the two blocks and known ratios in each pair.
    for s in range(3, 102, 2):
        ratios = list(range(2*s-1))
        for h in range(0, 2*s-1, 2):
            ratios[h] = 0
        for h in range(s-1):
            assert (ratios[h] == 0) != (ratios[h+s] == 0)
            ratios[h] = ratios[h+s] = 0
        assert not any(ratios)
        # One odd-denominator solution of each finite diamond, not a global family.
        q = F(2, 3)
        p = [q**i for i in range(2*s)]
        y = [a/sum(p) for a in p]
        assert all(a > 0 and a.denominator % 2 for a in y)
        assert all(y[h+s] == q**s*y[h] for h in range(s))
        assert all(y[i+1] == y[i]*q for i in range(0, 2*s, 2))
        assert sum(y[s:])/sum(y[:s]) == q**s
    print("IV: ratio propagation and finite split examples at 50 odd ratios.")


def main():
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    index()
    channel()
    splits()
    for script in ["r7boundary", "r7channel", "r7_time", "r7_graphs", "check_r7inverse", "r7language"]:
        args = [sys.executable, str(HERE / (script + ".py"))]
        if script == "r7_time":
            args.extend(["--lean", str(HERE / "Review7/Twelve.lean")])
        print(script+".py", flush=True)
        subprocess.run(args, cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
