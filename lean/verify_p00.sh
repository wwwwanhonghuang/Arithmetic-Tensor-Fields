#!/bin/sh
set -eu
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
export LEAN_PATH="$d${LEAN_PATH:+:$LEAN_PATH}"
lean --version
lean --trust=0 -DwarningAsError=true -o "$d/Boundary.olean" Boundary.lean > "$d/pilot"
lean --trust=0 -DwarningAsError=true -o "$d/P00.olean" P00.lean
lean --trust=0 -DwarningAsError=true P00Tests.lean > "$d/checked" || { cat "$d/checked"; exit 1; }
cat "$d/checked"
if grep -Eq 'sorryAx|ofReduceBool|ofReduceNat' "$d/checked"; then exit 1; fi
cat > "$d/Mismatch.lean" <<'NEGATIVE'
import P00
open ATF.P00
def wrong (x : Table Nat .empty (.port 0 1)) (y : Table Nat (.port 1 1) .empty) :=
  glue natOps y x
NEGATIVE
if lean --trust=0 "$d/Mismatch.lean" > "$d/negative" 2>&1; then
  echo 'Mismatched ports were accepted.'
  exit 1
fi
grep -qi 'type mismatch' "$d/negative" || { cat "$d/negative"; exit 1; }
echo 'Rejected composition of two distinct two-label port types.'
