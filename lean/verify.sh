#!/bin/sh
set -eu
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
lean --version
lake --version
lake build
lean --trust=0 -DwarningAsError=true Boundary.lean >"$d/audit" 2>&1 || {
  cat "$d/audit"
  exit 1
}
cat "$d/audit"
if grep -Eq 'sorryAx|ofReduceBool|ofReduceNat' "$d/audit"; then
  echo 'Unexpected proof dependency'
  exit 1
fi
grep -Fq 'ATF.boundary_parity' "$d/audit"
echo "Accepted the original file."
sed 's/if i = j ∧ j = k then 1 else 0/if i = j ∧ j = k then 0 else 1/' Boundary.lean > "$d/FalseBoundary.lean"
if lean --trust=0 "$d/FalseBoundary.lean" > "$d/negative" 2>&1; then
  echo 'The altered theorem unexpectedly compiled.'
  exit 1
fi
grep -q 'is false' "$d/negative"
echo "Rejected the theorem with reversed parity. First counterexample follows."
head -n 6 "$d/negative" | sed "s|$d/||g"
