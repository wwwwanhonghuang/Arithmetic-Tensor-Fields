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
python3 rounds/07/review_proofs.py "$@"
python3 rounds/04/check_register.py
python3 rounds/04/check_witnesses.py
python3 rounds/05/check_audit.py > "$scratch/round05"
diff -u rounds/05/Checks.txt "$scratch/round05"
cat "$scratch/round05"
python3 rounds/06/check_manuscripts.py > "$scratch/round06"
diff -u rounds/06/Checks.txt "$scratch/round06"
cat "$scratch/round06"
python3 rounds/07/check_review.py > "$scratch/round07"
diff -u rounds/07/Checks.txt "$scratch/round07"
cat "$scratch/round07"
python3 rounds/07A/check.py > "$scratch/round07A"
diff -u rounds/07A/Checks.txt "$scratch/round07A"
cat "$scratch/round07A"
lean --trust=0 -DwarningAsError=true rounds/07A/Controls.lean
echo "Round 7A integer cube and ternary flow controls passed in Lean."
python3 rounds/07B/check.py > "$scratch/round07B"
diff -u rounds/07B/Checks.txt "$scratch/round07B"
cat "$scratch/round07B"
lean --trust=0 -DwarningAsError=true rounds/07B/Closure.lean
echo "Round 7B integer degree obstruction checked in Lean."
python3 rounds/07C/verify_proofs.py "$@"
python3 rounds/07C/check_scope.py
python3 rounds/07D/verify_proofs.py "$@"
python3 rounds/07D/check.py > "$scratch/round07D"
diff -u rounds/07D/Checks.txt "$scratch/round07D"
cat "$scratch/round07D"
python3 rounds/07E/verify_proofs.py "$@"
python3 rounds/07E/check.py > "$scratch/round07E"
diff -u rounds/07E/Checks.txt "$scratch/round07E"
cat "$scratch/round07E"
python3 rounds/07F/verify_proofs.py "$@"
python3 rounds/07F/check.py > "$scratch/round07F"
diff -u rounds/07F/Checks.txt "$scratch/round07F"
cat "$scratch/round07F"
