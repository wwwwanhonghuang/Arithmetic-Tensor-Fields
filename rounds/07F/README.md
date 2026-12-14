# Evidence and Revisions in Arithmetic Tensor Fields and Quantum Spacetime

[Review report and result index](Round_7F.pdf) · [Integrated book, Papers I–VIII](Arithmetic_Tensor_Fields_and_Quantum_Spacetime.pdf) · [Independent Paper IX](papers/Paper_IX.pdf) · [Previous edition](../07E/README.md)

The nine papers were reviewed against their models, sources and evidence. This is an AI-assisted internal review. The manuscripts remain research drafts for author and specialist review. Two limiting arguments in V are explicitly marked as candidates. The finite examples establish no physical continuum law, unification of gravity with quantum mechanics or measured language performance.

## Manuscripts and evidence

The book spans 336 pages, with a synthesis on pages 331–333. Technical pages include mathematical derivations and methods. The calculations column counts the annotated source listings and Lean extracts. [Pages.csv](Pages.csv) separates the contributions to every individual PDF. The report and the other papers contribute no pages to the standalone counts.

| Study | Book pages | Main | Technical | Calculations | References | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| [I · Composition and observations](papers/Paper_I.pdf) | 3–125 | 55 | 42 | 26 | 2 | 125 |
| [II · Shared randomness](papers/Paper_II.pdf) | 126–138 | 6 | 7 | 0 | 1 | 14 |
| [III · Hidden state dimension](papers/Paper_III.pdf) | 139–150 | 7 | 5 | 0 | 1 | 13 |
| [IV · Compatible refinement](papers/Paper_IV.pdf) | 151–161 | 7 | 5 | 0 | 1 | 13 |
| [V · Group field theory and quantum spacetime](papers/Paper_V.pdf) | 162–293 | 54 | 46 | 32 | 2 | 134 |
| [VI · Tests of subdivision](papers/Paper_VI.pdf) | 294–305 | 6 | 6 | 0 | 1 | 13 |
| [VII · Calibrated distances](papers/Paper_VII.pdf) | 306–319 | 5 | 9 | 0 | 1 | 15 |
| [VIII · Boundary probes](papers/Paper_VIII.pdf) | 320–330 | 6 | 5 | 0 | 1 | 12 |
| [IX · Formal and computational language](papers/Paper_IX.pdf) | Separate | 59 | 42 | 29 | 2 | 132 |

The three foundational papers reach 123, 132 and 130 pages before references. Their lengths before both annotated calculations and references are 97, 100 and 101 pages. The format remains the 12-point A4 article used in the preceding edition.

The [claim index](ClaimIndex.csv) covers all 131 numbered theorems, propositions, lemmas and corollaries. It records page numbers in both editions, points to the revised [TeX](tex) and links specific review notes. It compares the visible statement source between editions after whitespace normalization. The comparison does not measure proof changes or independent validation. Editorial names identify untitled results. The index excludes definitions, examples and unnumbered arguments, which are discussed in the notes.

## Findings

- [I and III](review/I-III.md) clarify the exact prefactor in the geometric estimate, the role of permitted continuations and when a cubic witness fails. [I appendices and IV](review/I-app-IV.md) cover the normalization correction, the hypotheses on mask quotients, the closed tolerance counterexample and compatible scale maps.
- [II and V, additional checks](review/Calibration.md) give a statistical cost comparison for binary observations and an explicit positive sixth root. In II.A.1 a known odd denominator grid costs order $D^2$ samples. An odd denominator bounded by $D$ costs order $D^4$. In V.13 rational stochastic roots on the fixed nine-state quotient exist exactly at the divisors of six. A nontrivial root must break quotient translation symmetry. Uniform orbit resampling retains the simultaneous shift symmetry on raw triples.
- [V and VI](review/V-VI.md) review the colored sums, radial stability and conditioning. [The mathematical appendix to V and Paper VII](review/V-app-VII.md) examine the field of definition, limiting arguments and a strict sample separation. At maximum pair distance ten with six certified bits, a full calibration table needs between 3,983 and 8,400 joint trials for worst-case error at most one tenth. Pair summaries need between 11,601 and 16,500. The exact optima remain open.
- [IX and II](review/IX-II.md) give the proof of the structural output growth rate at width three, separate a prediction vector from a sampled attachment vector, and check the symmetry and entropy arguments. [IX appendix and VIII](review/IX-app-VIII.md) identify the failure of a deletion rule and sharpen adaptive search under a dimension promise.
- [Source records](../07D/Sources.csv), [attribution register](../07D/Attribution.csv) and [additional references](NewSources.csv) identify the prior results used. See the [bibliography builder](build.py) for the handling of duplicate editions. The earlier work on group field-theoretical linguistics is linked in both its [catalogue](https://philarchive.org/rec/HUATGF) and [author-hosted](https://huang-wanhong.com/presentations/applications/jst-moonshot/assets/papers/field-theoretical-linguistics.pdf) forms. The attribution checks establish no claim of priority.

## Formal and numerical checks

[Proof statements](Statements.txt) · [Formal inventory](ProofIndex.csv) · [Independent replay](ProofChecks.txt) · [Eight test programs](checks) · [Expected calculations](Checks.txt)

The new proof modules are [Calibration.lean](Review7F/Calibration.lean) and [Sixth.lean](Review7F/Sixth.lean). They contain 25 named theorems and five generated public theorem declarations. Lean and Nanoda accepted the exported terms including their dependencies. The formal statements explicitly delimit the rational expectation tests and the integer matrix witness. The interpretations, asymptotics, all-tree argument in IX and sampling theorem in VII rely on written deductions. The Lean count is independent of the number of results in the papers.

From the repository root use Python 3.10 or later with assertions enabled, Lean and Lake 4.36.0, [the pinned packages](../04/README.md#reproduction), and [the external proof checkers](../05/README.md#reproduction).

```sh
python3 rounds/07F/check.py
python3 rounds/07F/verify_proofs.py --external
sh verify.sh --external
```

The last command includes the earlier evidence and negative controls. The eight fresh calculation programs use the standard library. The check of the positive root compares an independent calculation on all 729 raw entries to the formula for the nine-state representative. The numerical scripts do not certify every general implication in the papers.

## Rebuilding the editions

Use XeLaTeX with the [project fonts and packages](../06/tex/format.tex), fvextra and longtable. The index and page comparison use PyMuPDF 1.26.6. The new build uses the earlier [annotated listings](../07E/edition.py) and their archived code, preserving exact source line numbers. The review tests have their own source files.

```sh
python3 rounds/07F/build.py -j 3
python3 rounds/07F/index.py
python3 rounds/07F/report.py
python3 rounds/07F/check_layout.py --compare
```

By default the build writes to `build/round07F`. The index matches TeX labels to the bold result headings in each rebuilt PDF. It takes the page number from the printed heading when a page break separates the label and heading. The comparison checks outlines, text, external link destinations and a rendering of every page at 72 dpi. Font or engine variation can change pagination and pixels. File identifiers and timestamps do not enter the comparison. For an edited edition, use the respective build commands with `--install`, and update the page and claim tables with `--record` after reviewing the changes.

## Editorial status

In V the large-order expansion (V.A.5) and critical-cutoff concentration (V.A.7) remain written candidates for expert scrutiny. A conjectural refinement of one coefficient appears only in a review note. The nine papers can proceed to [Round 8 at High](../07A/README.md#sequence) for final typesetting and packaging with these qualifications visible. Publication, priority and independent peer review remain separate decisions.
