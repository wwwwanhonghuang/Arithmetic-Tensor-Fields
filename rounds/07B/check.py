"""Replay all finite Round 7B experiments. Python standard library only."""
import csv
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
NOTES = "realization closure rank rank_audit complexes graphs quantum language".split()


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with (HERE/"Results.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert [r["id"] for r in rows] == [f"B{i:02}" for i in range(1,26)]
    seen={"7A"}
    for row in rows:
        assert row["depends"] in seen and None not in row and all(row.values())
        assert row["evidence"] in {"derived","candidate","computer-assisted","finite witness","open"}
        seen.add(row["id"])
    assert {r["note"] for r in rows} == set(NOTES)
    assert [r["id"] for r in rows if r["evidence"]=="open"] == ["B24","B25"]
    print("Round 7B. 25 linked entries including 2 open tasks. Eight computational notes.")
    for i,name in enumerate(NOTES,1):
        src=HERE/("7b_"+name+".md")
        assert src.read_text().startswith("# ") and src.stat().st_size>5000
        run=subprocess.run([sys.executable,"-B",src.with_suffix(".py")],cwd=HERE,
                           stdout=subprocess.PIPE,text=True,check=True,
                           env={**os.environ,"PYTHONHASHSEED":"0"})
        print(f"[{i}] {name}")
        print(run.stdout.rstrip())
    print("Examples and finite searches passed. General mathematical statements require their written proofs.")


if __name__ == "__main__":
    main()
