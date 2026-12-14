"""Check consistency, file coverage and finite controls. Page targets are future work."""
import csv
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPERS = HERE.parent / "06"


def rows(name):
    with (HERE/name).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    a, b = rows("../06/Evidence.csv"), rows("../07/Review.csv")
    assert len(a) == len(b) == len({x["id"] for x in a}) == 26
    assert {(x["id"], x["paper"], x["scope"]) for x in a} == {
        (x["id"], x["paper"], x["prior_scope"]) for x in b}
    print("All 26 existing claims keep their Round 7 evidence classifications.")
    targets = {"I": (84, 36), "V": (94, 38), "IX": (84, 36)}
    schedule = rows("Sections.csv")
    assert len(schedule) == 43 and {s["paper"] for s in schedule} == set(targets)
    for paper, expected in targets.items():
        parts = [s for s in schedule if s["paper"] == paper]
        assert len(parts) == len({s["topic"] for s in parts})
        assert all(s["part"] in {"main","appendix"} and int(s["pages"]) > 0
                   and len(s["deliverable"]) > 40 and None not in s for s in parts)
        pages = tuple(sum(int(s["pages"]) for s in parts if s["part"] == section)
                      for section in ("main", "appendix"))
        assert pages == expected and sum(pages) >= 101
        print(f"{paper}. Planning target only: {pages[0]} + {pages[1]} = {sum(pages)}.")
    ext = HERE.joinpath("appendix_map.md").read_text().split("\n## ")[1:]
    assert len(ext) == 6
    for paper, section in zip("II III IV VI VII VIII".split(), ext):
        assert section.startswith(paper + " · ") and re.findall(r"^\*\*([A-E])\.", section, re.M) == list("ABCDE")
        source = (PAPERS / "tex/appendices" / (paper + "_appendix.tex")).read_text()
        assert source.startswith(r"\section{") and source.count(r"\subsection{") >= 3
        assert r"\begin{equation}" in source
    print("Six worked appendices and 30 further specifications mapped.")
    for name in ["check_models.py", "check_expansion_language.py", "check_IV_VI.py",
                 "check_marginals.py", "check_search.py"]:
        result = subprocess.run([sys.executable, "-B", HERE/name], text=True,
                                stdout=subprocess.PIPE, check=True, cwd=HERE,
                                env={**os.environ, "PYTHONHASHSEED": "0"})
        print(result.stdout.rstrip())
    print("Finite checks passed. No general rank or channel theorem inferred.")


if __name__ == "__main__":
    main()
