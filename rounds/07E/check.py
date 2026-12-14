"""Run exact and numerical controls, separately from the formal and PDF builds."""
from pathlib import Path
import csv
import subprocess
import os
import re
import sys

HERE = Path(__file__).resolve().parent

def rows(path):
    with (HERE / path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def main():
    plan = rows("../07A/Sections.csv")
    index = rows("Coverage.csv")
    starts = {r["study"]: int(r["before_references"]) for r in rows("Pages.csv")}
    assert len(plan) == 43 and len(starts) == 9 and len(index) == 73
    assert [(r["paper"], r["part"], r["topic"]) for r in plan] == [
        (r["paper"], r["plan"], r["topic"]) for r in index if r["plan"] != "focused"]
    guide = (HERE / "../07A/appendix_map.md").read_text()
    planned = []
    for heading, body in re.findall(r"^## ([IVX]+) [^\n]+\n(.*?)(?=^## |\Z)", guide, re.M | re.S):
        planned.extend((heading, item) for item in re.findall(r"^\*\*([^*]+)\*\*", body, re.M))
    assert len(planned) == 30 and planned == [
        (r["paper"], r["topic"]) for r in index if r["plan"] == "focused"]
    for item in index:
        pages = [int(n) for n in item["standalone_entry_pages"].split()]
        assert pages and all(1 <= n <= starts[item["paper"]] for n in pages)
    proofs = rows("ProofIndex.csv")
    assert len(proofs) == len({p["theorem"] for p in proofs if p["kind"] == "named"}) == 14
    for k in ("I", "V", "IX"):
        assert r"\section{Introduction}" in (HERE / f"tex/{k}.tex").read_text()
        for suffix in ("math", "methods"):
            assert (HERE / f"tex/{k}_{suffix}.tex").stat().st_size > 1000
    for k in ("II", "III", "IV", "VI", "VII", "VIII"):
        assert (HERE / f"tex/{k}_extra.tex").stat().st_size > 1000
    print("43 planned topics, three long studies, six companion extensions, 14 named theorems.")
    for name in ("I_applications", "I_math", "affine", "V_math", "durations",
                 "IX_math", "IX_controls", "late_queries", "companions"):
        out = subprocess.check_output([sys.executable, "-B", HERE / f"{name}.py"],
                cwd=HERE, env=dict(os.environ, PYTHONOPTIMIZE="0", PYTHONHASHSEED="0"), text=True)
        if name == "companions":
            assert out == (HERE / "CompanionChecks.txt").read_text()
        print(f"--- {name}.py ---")
        print(out.rstrip())

if __name__ == "__main__":
    main()
