# Round 7C · Formal Proofs and Remaining Questions

[Verification report](Round_7C.pdf) · [25 entries and their limits](Scope.csv) · [Lean statements](Statements.txt) · [Public declaration index](ProofIndex.csv) · [Check output](Checks.txt)

This is a formalization supplement for Papers I, III, V, VI and IX. It applies to the [Round 7B studies](../07B/README.md). The article drafts and the 72-page integrated book are unchanged. The long editions of I, V and IX each have a separate requirement of more than 100 pages including appendices.

## How to read the results

Each row in [Scope.csv](Scope.csv) has the same identifier as the [7B register](../07B/Results.csv). The selected names omit the prefix `ATF.Round7C.`. Every selected theorem has a fully elaborated type in [Statements.txt](Statements.txt). The index also identifies the module defining each theorem. The 7B sources supply the background and literature.

| Scope | Entries | Interpretation |
| --- | --- | --- |
| Restricted | B11, B12, B13, B16, B23 | An exact result in the specified model. The wider application still needs the steps in the register. |
| Partial | B01–B05, B07, B10, B14–B15, B17–B18, B21–B22 | One or more components are formalized. |
| Written | B06, B08, B19, B20 | The 7B arguments remain the evidence for the main statement. |
| Finite | B09 | The calculation supporting the one-copy lower bound 39 still needs a proof of exhaustive reduction. |
| Open | B24, B25 | Sums over diagrams and bounded-height costs remain open. |

The number of source theorems counts lemmas, exact identities, controls and conclusions. Several can support a single result. An external input such as the connected-product inequality in B08 has no formal substitute in this supplement. A numerical observation that agrees with an application of a theorem cannot supply its missing hypotheses.

## Modules and scope

| Source | Named | Principal result and limit |
| --- | ---: | --- |
| [Contexts](Review7C/Contexts.lean) | 8 | A one-sort construction over a common scalar ring respects one-hole tests and projects onto the reachable spans. General free covers remain to be proved. |
| [Precision](Review7C/Precision.lean) | 18 | The two transfers work on all inputs and trees at actual residue widths. The lower-bound lemmas still require a derivation of their hypotheses for all competing devices. |
| [Windows](Review7C/Windows.lean) | 15 | Exact finite-window equivalence for sequence recurrences. The companion yields all open readings. The identification of its matrix traces remains a separate step. |
| [ClosureSteps](Review7C/ClosureSteps.lean) | 20 | Both the sampled convolution and the cleared equation force the degree bound. A one-digit counterexample limits its range. |
| [Rank](Review7C/Rank.lean) | 19 | Binary trace tables have exact lengths 3 and 6. A separate charge for every flow orbit gives 67. There is no proof here of the unrestricted rank. |
| [Fibers](Review7C/Fibers.lean) | 12 | A proof by translation separates critical ternary supports. For odd original factors it gives exact first-digit tests before and after normalization. A physical application must construct the cleared data. |
| [Sheets](Review7C/Sheets.lean) | 3 | Exact exponents on the cleared three-entry model show arbitrarily large additional normalized agreement before the collar. |
| [Graphs](Review7C/Graphs.lean) | 16 | Mixed-moment criteria and the two fixed tests include the failure at order six. These estimates apply to specified rows and counts. |
| [Probes](Review7C/Probes.lean) | 35 | A ten-plane partition, at least four missing pairs with nine settings counting position, and arithmetic of integer Eisenstein coordinates. Physical readout and localization remain separate. |
| [Language](Review7C/Language.lean) | 18 | Exact transfer for leaf-count targets on the same rational space via a linear section, including zero width. The full divisor minimum still needs its lower and upper constructions. |

The direct proof of B12 uses sums over three translates in place of an assumed projective incidence inverse. For B23 the linear section proof avoids a separate polynomial quotient space and keeps the original initial vector and readout. Both are alternatives to the written arguments in 7B.

## Verification record

The 164 new named theorems and all 11 named statements in the [7A controls](../07A/Controls.lean) and [7B degree obstruction](../07B/Closure.lean) were compiled at trust level zero with warnings as errors. The temporary modules for the earlier files are `Review7C.Controls` and `Review7C.Closure`. Their original source and theorem namespaces are unchanged. The audit queried the actual Lean environment. Its 317 public theorems comprise 175 named statements and 142 generated equations or structural theorems. Private helpers are dependencies of the proofs that use them. The axiom union is `propext`, `Classical.choice` and `Quot.sound`.

Lean and Nanoda replayed the export with 21,031 declarations including dependencies. The [earlier 251](../05/README.md) and [16](../07/README.md) selected theorems are checked in separate exports. Dependency counts across exports overlap. Both checkers rejected the deliberately corrupted proof from Round 5. In 7C Lean also rejected two false propositions by computation, one dropping the derivative test and one asserting five-bit agreement at doubling in the sixth-order example. [Checks.txt](Checks.txt) records the final 7C portion of the integrated run.

## Reproduction

Use Lean and Lake 4.36.0 and the [pinned packages](../04/README.md#reproduction). For external replay follow the [exporter, Lean checker and Nanoda instructions](../05/README.md#reproduction). Run these commands from the repository root.

```sh
# Complete repository, including the three proof exports
sh verify.sh --external

# This supplement alone
python3 rounds/07C/verify_proofs.py --external
python3 rounds/07C/check_scope.py
```

Omit `--external` for compilation, the statement and dependency audits and the two false propositions without exported-term replay. The local `--record` option on the supplement script rewrites the type and inventory snapshots. It is intended for deliberate development followed by review of the diff. Normal verification compares the stored files without rewriting them.

The PDF uses XeLaTeX, Liberation Serif, Lato, DejaVu Sans Mono, Latin Modern Math and the packages in the [source](Round_7C.tex). Run twice for links and equation references. The optional layout check uses PyMuPDF.

```sh
mkdir -p build/round07C
for pass in 1 2
do
  xelatex -no-shell-escape -halt-on-error -interaction=nonstopmode \
    -output-directory=build/round07C rounds/07C/Round_7C.tex
done
python3 rounds/07C/check_layout.py build/round07C/Round_7C.pdf
```

## Next review

Round 7D at Ultra covers the literature, attribution, interpretation of the physical hypotheses and language experiments. See the [extended sequence](../07A/README.md#sequence). Formal replay checks mathematical statements under their declared premises. It supplies no priority, empirical validation or derivation of continuum gravity.
