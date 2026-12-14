"""Join the 26 audit decisions to the earlier records and replay the six new suites."""
import csv
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def records(path):
    with path.open() as file:
        return list(csv.DictReader(file))


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    claims = records(HERE.parent / "03/Claims.csv")
    scopes = records(HERE.parent / "04/Status.csv")
    audit = records(HERE / "Audit.csv")
    require(len(claims) == len(scopes) == len(audit) == 26, "Incomplete audit")
    require(len({r["id"] for r in audit}) == 26, "Duplicate decision")
    statements = (HERE / "Statements.txt").read_text()
    added = set(re.findall(r"^@?ATF\.Audit\.(\w+)", statements, re.M))
    linked, suites = set(), set()
    for c, s, row in zip(claims, scopes, audit):
        require(c["id"] == s["id"] == row["id"], "Audit order or IDs changed")
        require(row["scope"] == s["scope"] and row["finding"] and row["limit"], row["id"])
        require(None not in row and None not in row.values(), row["id"])
        note = HERE / (row["review"] + ".md")
        require(row["id"] in note.read_text(), str(note))
        names = set(row["new_lean"].split())
        require(names <= added and not names & linked, str(names))
        linked.update(names)
        suites.add("check_" + row["review"].lower() + ".py")
    require(added == linked and len(added) == 9, "Unmapped Round 5 theorem")
    require(suites == {p.name for p in HERE.glob("check_*.py")} - {Path(__file__).name}
            and len(suites) == 6, "Unexpected set of suites")
    print("Matched all 26 claim IDs, 6 audit notes and 9 additional Lean theorems.", flush=True)
    for suite in sorted(suites):
        print(suite, flush=True)
        subprocess.run([sys.executable, "-I", HERE / suite], cwd=HERE, check=True)


if __name__ == "__main__":
    main()
