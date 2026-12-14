"""Check the link from the 7B register to the 7C named theorem inventory."""
from collections import Counter
import csv
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent


def check(ok, why):
    if not ok:
        raise SystemExit(why)


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main():
    earlier = rows(HERE.parent / "07B/Results.csv")
    scope = rows(HERE / "Scope.csv")
    check([e["id"] for e in earlier] == [e["id"] for e in scope] ==
          [f"B{i:02d}" for i in range(1, 26)], "Changed 7B identifier sequence")
    index = rows(HERE / "ProofIndex.csv")
    check(len(index) == len({e["theorem"] for e in index}) == 317, "Public inventory changed")
    named = {e["theorem"] for e in index if e["kind"] == "named"}
    local = {n.removeprefix("ATF.Round7C.") for n in named if n.startswith("ATF.Round7C.")}
    check(len(local) == 164 and len(named) == 175, "Wrong number of named declarations")
    check(sum(e["kind"] == "generated" for e in index) == 142, "Changed generated theorem count")
    statements = (HERE / "Statements.txt").read_text()
    check(set(re.findall(r"^@?(ATF\.[^\s]+) :", statements, re.M)) == named,
          "Named types do not match the proof index")
    modules = set()
    for r, old in zip(scope, earlier):
        k = r["id"]
        check(None not in r and all(v for f, v in r.items() if f != "selected_theorems"), k)
        refs = r["selected_theorems"].split()
        check(bool(refs) == (r["scope"] in {"partial", "restricted"}), "Wrong evidence for " + k)
        check((old["evidence"] == "open") == (r["scope"] == "open"), k)
        check(set(refs) <= local and len(refs) == len(set(refs)), "Unknown or duplicate reference " + k)
        modules.update(name.partition(".")[0] for name in refs)
    check(modules == {p.stem for p in (HERE / "Review7C").glob("*.lean")}, "Unmapped module")
    desired = dict(restricted=5, partial=13, written=4, finite=1, open=2)
    check(Counter(r["scope"] for r in scope) == desired, "Review the scope counts")
    print("Matched 25 entries to the 7B register. All selected theorem names resolve.")
    print("Round 7C scope counts", ", ".join(f"{v} {k}" for k, v in desired.items()))


if __name__ == "__main__":
    main()
