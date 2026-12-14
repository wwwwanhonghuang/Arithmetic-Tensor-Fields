"""Rerun the 7F controls with assertions enabled. No PDF tools are required."""
import csv
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PROGRAMS = ("I_III", "I_app_IV", "V_VI", "V_app_VII", "IX_II", "IX_app_VIII", "calibration", "sixth")

def main():
    if not __debug__:
        raise SystemExit("The review requires assertions.")
    with (HERE / "ProofIndex.csv").open() as source:
        public = list(csv.DictReader(source))
    assert len(public) == 30 and sum(r["kind"] == "named" for r in public) == 25
    controls = HERE / "checks"
    assert set(p.stem for p in controls.glob("*.py")) == set(PROGRAMS)
    for name in PROGRAMS:
        output = subprocess.check_output([sys.executable, "-B", controls / (name + ".py")],
                 cwd=controls, env=dict(os.environ, PYTHONHASHSEED="0", PYTHONOPTIMIZE="0"), text=True)
        print(f"--- {name}.py ---")
        print(output.rstrip())


if __name__ == "__main__":
    main()
