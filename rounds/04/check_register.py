"""Match frozen research claims to public Lean names and the recorded verification."""
from collections import Counter
import csv
from io import StringIO
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "lean"))
from check_proofs import declarations


def require(test, issue):
    if not test:
        raise SystemExit(issue)


def read(name):
    with (HERE / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main():
    claims, records = read("../03/Claims.csv"), read("Status.csv")
    require(len(records) == len(claims) == 26 and
            [c["id"] for c in claims] == [r["id"] for r in records], "Claim mismatch")
    by_ref = {}
    index = StringIO()
    writer = csv.writer(index, lineterminator="\n")
    writer.writerow(["reference", "lean_name", "source"])
    log = (HERE / "Checks.txt").read_text().splitlines()
    modules = 0
    for item in log:
        m = re.fullmatch(r"(ATF|ATFProofs)\.(\w+) \((\d+)\) (.+)", item)
        if not m:
            continue
        modules += 1
        stem = ROOT / "lean" / ("advanced" if m[1] == "ATFProofs" else "")
        path = stem / m[1] / (m[2] + ".lean")
        names = declarations(path.read_text())
        require(len(names) == int(m[3]) and [n.split(".")[-1] for n in names] == m[4].split(),
                "Declaration inventory mismatch in " + m[2])
        for n in names:
            ref = m[2] + "." + n.split(".")[-1]
            require(ref not in by_ref, "Duplicate reference " + ref)
            by_ref[ref] = n
            writer.writerow([ref, n, path.relative_to(ROOT).as_posix()])
    count = Counter()
    linked = set()
    for r, c in zip(records, claims):
        require(None not in r and all(r.get(x) for x in
                ["id", "scope", "verified_scope", "audit_question"]), r["id"])
        scope = r["scope"]
        require(scope in {"core", "component", "written"}, scope)
        require((scope == "core") == (c["scope"] == "core"), c["id"])
        count[scope] += 1
        refs = r["proof_references"].split()
        require(bool(refs) == (scope != "written"), c["id"])
        for ref in refs:
            require(ref in by_ref, f"Unknown theorem reference {ref}")
            linked.add(ref.split(".")[0])
    require(len(linked) == modules and len(by_ref) == len(set(by_ref.values())), "Incomplete links")
    require(any(l.startswith(f"Checked {len(by_ref)} public theorem") for l in log), "Audit mismatch")
    if sys.argv[1:] == ["--index"]:
        sys.stdout.write(index.getvalue())
        return
    require(not sys.argv[1:], "Unexpected arguments")
    require((HERE / "ProofIndex.csv").read_text() == index.getvalue(), "Stale proof index")
    print(f"Round 4 matched {len(by_ref)} public declarations in {modules} proof modules.")
    print(f"26 claims. {count['core']} common obligations, {count['component']} application rows "
          f"with formal components, {count['written']} application rows with written arguments only.")


if __name__ == "__main__":
    main()
