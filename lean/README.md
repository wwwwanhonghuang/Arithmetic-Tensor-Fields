# Three-state boundary tensor | Lean pilot

This small project uses Lean 4.36.0 and its standard library. No mathlib dependency or additional proof axioms are required. With Lean and Lake on PATH, run `sh verify.sh` in this directory or run the following command directly.

    lean --trust=0 -DwarningAsError=true Boundary.lean

The script builds the project, checks the main file and prints the axioms used by the principal theorems. It then reverses the conclusion of the boundary theorem in a temporary copy and checks that Lean detects a false claim. The transcript captures a run in a fresh build directory.

## Formal statement

Take the three by three integer matrix M with diagonal 3 and off-diagonal 2. The transfer kernel is M/7. The proof works over natural-number numerators, starting with the identity matrix at length zero. Lean checks the following facts.

- All entries of M^n are one common even number plus the Kronecker delta.
- Each row has sum 7^n.
- The three-arm denominator 3 times 7^(l+m+n) is odd.
- For any nonnegative lengths l, m, n and boundary labels i, j, k, the sum over a shared central label s of (M^l)[s,i] (M^m)[s,j] (M^n)[s,k] is odd precisely when i, j and k are equal.

The reduction of an odd-denominator rational modulo two has the same parity as its numerator. This interpretation explains the choice of integer statement. The code formalizes the integer claims, without developing the localization of the rationals.

## Scope

This is one finite-model check. No implication about the other proposed theorems, an arbitrary cell complex, the physical meaning of the model, a continuum limit, or natural-language behaviour has been formalized. This package contains source and a transcript, without compiler binaries.
