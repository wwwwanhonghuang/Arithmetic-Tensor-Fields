#!/bin/sh
# Run the two suites without rendering, then check the original Lean pilot.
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
