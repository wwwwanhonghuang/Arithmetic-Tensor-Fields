"""Validate the Round 3 registers and rerun every finite Python suite."""
import csv
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent


def rows(name):
    with (BASE / name).open(encoding='utf-8-sig', newline='') as f:
        data = list(csv.DictReader(f))
    assert data
    for record in data:
        assert None not in record
        for key, value in record.items():
            if name == "../02/Dependencies.csv" and key == "requires":
                continue
            assert value, (name, key)
    assert len({d["id"] for d in data}) == len(data)
    return data


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    claims = rows('Claims.csv')
    tests = rows('Counterexamples.csv')
    p00 = {d["id"] for d in rows('../02/Dependencies.csv')}
    # The five F rows refine P00 rather than discharging their status.
    resolved = p00 - {f"F0{i}" for i in range(1, 6)}
    seen = set()
    papers = set()
    for claim in claims:
        key = claim["id"]
        assert key not in resolved
        assert claim["scope"] in {"core", "baseline", "conditional", "finite", "asymptotic"}
        assert claim["priority"] in {"1", "2", "3"}
        assert set(claim["depends"].split()) <= resolved, claim
        assert (BASE / claim["on_disk"]).is_file()
        resolved.add(key)
        seen.add(key)
        if claim["papers"] != "ALL":
            papers.update(claim["papers"].split())
    assert papers == set("I II III IV V VI VII VIII IX".split())
    assert len(seen) == 26 and len(tests) == 25
    for case in tests:
        assert case['claim'] in seen and (BASE / case['script']).is_file()
    suites = sorted(BASE.glob("*/*.py"))
    assert len(suites) == 10
    assert set(suites) == {BASE / case["script"] for case in tests if case["script"].endswith(".py")}
    print("Round 3: 26 claim records in dependency order, nine papers, 25 challenges and controls.")
    for path in suites:
        print(f"\n[{path.relative_to(BASE).as_posix()}]", flush=True)
        subprocess.run([sys.executable, "-E", "-B", str(path)], cwd=path.parent, check=True)
    print("\nAll ten Round 3 Python suites passed. General proofs remain open.")


if __name__ == "__main__":
    main()
