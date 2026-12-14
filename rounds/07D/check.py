"""Reproduce the seven finite controls and check all crosswalks offline."""
import csv
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


def rows(filename):
    with (HERE / filename).open(newline="") as f:
        return list(csv.DictReader(f))


def require(test, msg):
    if not test:
        raise ValueError(msg)


def run(name, *args):
    return subprocess.check_output([sys.executable, "-B", HERE / (name + ".py"), *args],
                                   cwd=HERE, text=True, env=dict(os.environ, PYTHONOPTIMIZE="0"))


def main():
    groups = dict(FA=("d_foundation", 9), RA=("d_rank", 10), GR=("d_gravity", 12),
                  QU=("d_quantum", 10), LA=("d_language", 10), AX=("d_attachment", 8))
    sources = rows("Sources.csv")
    keys = [r["key"] for r in sources]
    require(keys == [f"{g}{i:02d}" for g, (_, n) in groups.items() for i in range(1, n+1)], "Source keys")
    for r in sources:
        text = (HERE / (groups[r["key"][:2]][0] + ".md")).read_text()
        require(r["url"].split("#")[0] in text and all(r.values()), r["key"])
    print(f"{len(keys)} source records matched to the review texts.")
    for name in ("readout_test", "rank_test", "mixture_test", "probe_test", "height_test", "attachment"):
        print(f"\n{name}.py")
        print(run(name).rstrip())
    with TemporaryDirectory() as d:
        cells = Path(d) / "TreeCells.csv"
        out = run("tree_experiment", "--csv", str(cells))
        require((HERE / "TreeCells.csv").read_bytes() == cells.read_bytes(), "Tree cells")
        require(out == (HERE / "tree_experiment.txt").read_text(), "Tree experiment")
        print("\ntree_experiment.py")
        print(out.rstrip())
    cells = rows("TreeCells.csv")
    require(len(cells) == 95 and sum(int(r["trees"]) for r in cells) == 13834, "Design")
    require(all(int(r["S_full"]) == int(r["C_full"]) == int(r["trees"]) ==
                2*int(r["S_count"]) == 2*int(r["pairs"]) for r in cells), "Cell totals")
    previous = rows("../07B/Results.csv")
    decisions = rows("Attribution.csv")
    require(len(decisions) == 25 and [r["id"] for r in decisions] ==
            [r["id"] for r in previous], "Entries")
    for r in decisions:
        require(all(r.values()) and set(r["keys"].split()) <= set(keys), r["id"])
    print("All 25 earlier entries have a source comparison and a stated limit.")


if __name__ == "__main__":
    main()
