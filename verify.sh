#!/bin/sh
# Reproduce the finite suites and Lean proofs without rendering.
set -eu
cd "$(dirname "$0")"
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
python3 preliminary/verify_example.py > "$scratch/preliminary"
diff -u preliminary/checks.txt "$scratch/preliminary"
python3 rounds/01/check_examples.py > "$scratch/round01"
diff -u rounds/01/checks.txt "$scratch/round01"
echo "Both finite suites matched the saved results."
sh lean/verify.sh
python3 rounds/02/check_spec.py > "$scratch/p00"
diff -u rounds/02/Checks.txt "$scratch/p00"
cat "$scratch/p00"
sh lean/verify_p00.sh
python3 rounds/03/check_round.py > "$scratch/round03"
diff -u rounds/03/Checks.txt "$scratch/round03"
cat "$scratch/round03"
python3 lean/check_proofs.py > "$scratch/round04"
diff -u rounds/04/Checks.txt "$scratch/round04"
cat "$scratch/round04"
python3 rounds/04/check_register.py
python3 rounds/04/check_witnesses.py
