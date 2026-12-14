# Round 5 · Independent Checks and Statement Audit

[Read the seven-page report](Round_5.pdf) · [All 26 decisions](Audit.csv) · [Printed Lean statements](Statements.txt) · [Expected finite results](Checks.txt)

Stage 7 compares the [candidate statements](../03/Claims.csv), [Round 4 proof scopes](../04/Status.csv) and [P00 specification](../02/P00.md). Earlier rounds remain historical records. For interpretation and writing, apply the qualifications below. This is an AI-assisted mathematical self-audit with separate computations and a second proof checker. External human review and priority assessment remain open.

## Findings

| Audit note | Claims | Decisions for the manuscripts |
| --- | --- | --- |
| [Foundations](Foundations.md) | F01–F05 | Match every shared constraint and preserve multiplicity. Reduction commutes with projection. A block cycle attains linear error growth. |
| [Boundaries](Boundaries.md) | I-A, I-B, VII-A, VIII-A, VIII-B | A contraction already excludes the matching example. Pair readings attain the full worst-case threshold. Detection and full recovery have different budgets. |
| [Channels](Channels.md) | II-A, II-B, IV-A | Specify cell errors in the detector basis. Distinguish known-law sampling from access to residues. Retain the tolerance cap for the minimum denominator. |
| [Dynamics](Dynamics.md) | D1–D6 including D5a | Separate return from repeated observations. The universal matrix exponent is sharp for that test. Distinguish a chosen chain from a divisibility diagram and the real completion. |
| [Diagrams](Diagrams.md) | V-A, V-B, VI-A, VI-B | Cancel factorials in characteristic zero. State the order-list quantifier and the full probe class. |
| [Formal language](Language.md) | IX-A, IX-B | Specify the charged triangle representation. The joint finite optimum has a strict threshold when alternatives can vary and denominator size is free. |

**Five written-only rows remain.** I-B relies on ordinary spectral hypotheses. II-B uses testing inequalities. D6 needs the real limit argument. VIII-B concerns general recovery and IX-B concerns asymptotic cost. The 16 application rows with Lean components still require the links between model and theorem described in the notes. The five common rows have proofs under the specified laws. Additional written deductions, including the II-A endpoint, the recovery bound and the finite optimum in IX, require separate review.

## Proof inventory

[Reduction.lean](Audit5/Reduction.lean) adds `project_reduce`, `evaluate_join`, `map_histories` and `transport_program`. [RealTolerance.lean](Audit5/RealTolerance.lean) adds `ternary_tv`, `exact_floor` and `real_feasible`. [PairObservations.lean](Audit5/PairObservations.lean) adds `pairs_iff` and `pairs_sharp`. Each name has prefix `ATF.Audit.` and is linked to a row by [Audit.csv](Audit.csv).

[replay.py](replay.py) rebuilds the 23 Round 4 modules, P00 and the three additions. It checks the original verification output against [the saved log](../04/Checks.txt). An independent query of Lean's environment lists public, non-internal declarations of theorem kind in those modules. The inventory contains

- 147 [Round 4 names](../04/ProofIndex.csv), the earlier `ATF.P00.natLaws` and nine new names, with their types printed in [Statements.txt](Statements.txt)
- 94 [generated lemmas and structure projections](Generated.txt), including equations generated on demand.

All 251 names passed the dependency check. The only axioms used were `propext`, `Classical.choice` and `Quot.sound`. Both the Lean kernel and Nanoda 0.4.17 accepted the exported closure of 29,627 declarations. The latter also printed each selected theorem, checked against the inventory. A four-declaration control succeeded, then failed in both checkers after its proof of `True` was replaced with the proposition itself. Nanoda 0.4.17 reports the expected rejection through a failed type equality assertion. The script checks the specific diagnostics.

These checks depend on the elaborated statements, exporter and allowed axioms. The default pretty printer can omit implicit details. The Lean files give the authoritative definitions. The selection covers private helpers reached by these roots. The pilot and P00 tests run separately.

**Additional diagnostics.** A parallel replay of compiled modules crashed in this environment. A separate invocation of `leanchecker -v` for each of the 27 modules succeeded. An exploratory Lean4Lean run could not read the compiled module header. The reproducible external check below uses the exported terms with Lean and Nanoda. It requires neither the parallel module replay nor Lean4Lean.

## Reproduction

From the repository root use Python 3.10 or later and [the pinned Lean environment](../04/README.md#reproduction). Round 5 additionally imports `Mathlib.Algebra.Order.Archimedean.Real.Basic` from the same locked revision. The first run may fetch that cache. Use a Lean 4.36.0 installation with `leanexport`, `leanchecker` and `nanoda_bin` on PATH for the second command.

```sh
sh verify.sh
sh verify.sh --external
```

The second command includes the first run's checks, then also verifies the temporary proof export and its controls. The main export takes approximately 176 MB of temporary space. To run just the six new independent calculations and audit register checks, use

```sh
python3 rounds/05/check_audit.py
```

The new suites use standard-library arithmetic and combinatorics. They do not call the earlier numerical checkers. The dynamics replay reads the actual integer matrices from [Witness.lean](../../lean/ATF/Witness.lean). Examples and finite exhaustions apply to their stated ranges. Each linked audit note distinguishes them from general arguments.

To rebuild the [report source](Round_5.tex), use XeLaTeX with Liberation Serif, Lato, DejaVu Sans Mono and Latin Modern Math.

```sh
mkdir -p build/round05
for pass in 1 2
do
  xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build/round05 rounds/05/Round_5.tex
done
```

## Stopping point

Round 5 ends after Stage 7. Round 6 at Max covers Stage 8 interpretation followed by Stage 9 writing. The planned book integrates I–VIII. Paper IX remains a separate language study connected to [Huang's earlier GFT draft](https://philarchive.org/rec/HUATGF). Keep the finite models, exact arithmetic inputs, proposed physical readings and open questions distinct.
