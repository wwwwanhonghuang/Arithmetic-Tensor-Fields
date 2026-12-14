# Arithmetic Tensor Fields and Quantum Spacetime

*Physical Realizability, Refinement, and Reconstruction*

The [326-page book](Arithmetic_Tensor_Fields_and_Quantum_Spacetime.pdf) brings together Papers I–VIII. [Paper IX](papers/Paper_IX.pdf) develops a separate application to formal and computational language. These are research drafts for author and referee review.

The papers start with a replacement problem. Two devices return the same answer to a measurement. Under what conditions can one replace the other in a larger experiment? A finite model specifies the possible preparations, attachments and observations. Ordinary measurements and exact arithmetic records can distinguish different features of the same device. The work studies how much information is needed to preserve those distinctions and which of the recorded quantities have a physical interpretation.

## Reading guide

The figures in the table count pages in the individual PDFs. The technical column includes mathematical appendices and methods. The calculations column counts the separate annotated programs and Lean extracts. The book has its own pagination, a shared bibliography and a closing synthesis on pages 320–322. Its first two pages introduce the project. The language study is independent of the book's page total.

| Paper | Book pages | Main | Technical | Calculations | Before references | References | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [I · Composition and the cost of preserving observations](papers/Paper_I.pdf) | 3–122 | 54 | 40 | 26 | 120 | 2 | 122 |
| [II · Shared randomness in three-detector experiments](papers/Paper_II.pdf) | 123–133 | 6 | 5 | 0 | 11 | 1 | 12 |
| [III · Hidden state dimension](papers/Paper_III.pdf) | 134–144 | 7 | 5 | 0 | 12 | 1 | 13 |
| [IV · Compatible refinement and continuous time](papers/Paper_IV.pdf) | 145–155 | 7 | 5 | 0 | 12 | 1 | 13 |
| [V · Group field theory and quantum spacetime](papers/Paper_V.pdf) | 156–285 | 52 | 46 | 32 | 130 | 2 | 132 |
| [VI · Subdivision in a finite group field model](papers/Paper_VI.pdf) | 286–296 | 6 | 6 | 0 | 12 | 1 | 13 |
| [VII · Arithmetic precision and distance recovery](papers/Paper_VII.pdf) | 297–308 | 5 | 7 | 0 | 12 | 1 | 13 |
| [VIII · Reconstruction of microscopic relations](papers/Paper_VIII.pdf) | 309–319 | 6 | 5 | 0 | 11 | 1 | 12 |
| [IX · Formal and computational language](papers/Paper_IX.pdf) | Separate | 56 | 41 | 29 | 126 | 2 | 128 |

[Pages.csv](Pages.csv) gives the measured lengths by appendix. [Coverage.csv](Coverage.csv) lists entry pages in the standalone papers for the [43 planned topics](../07A/Sections.csv) and the [30 companion topics](../07A/appendix_map.md). A topic can span several sections. The index locates the arguments for review. The original budgets of 120, 132 and 120 pages were estimates. All three long papers exceed 100 pages with their own appendices, even when the references are excluded. Before the annotated calculations the corresponding lengths are 94, 98 and 97 pages.

## Three starting points

**Paper I.** Pages 12–25 derive a size criterion using the pairing of preparations with contexts. The count concerns free coordinates at a specified precision with independent tree composition. Passing to a closed trace, insisting on a conversion between devices or requiring positive implementations changes the question. Pages 32–50 apply the framework to gauge boundaries, a detector, a projected interaction, an ordered grammar and a calibration problem. Pages 89–94 examine an affine detector with several settings. The incidence calculation can be checked with [affine.py](affine.py). The [attribution register](../07D/Attribution.csv) identifies inherited results and adjacent theories.

**Paper V.** Pages 7–20 develop the finite colored field, its projected interaction and the choice of diagrams. At order three, excluding a specified class of histories changes a normalized coefficient at the seventh binary digit. The normalization and the class being excluded are part of that statement. Pages 20–34 address the obstruction to normalizing the interacting model, the discrete transfer and the role of coherent measurements. Pages 34–52 develop the geometric questions. A finite example on pages 93–98 separates a shared unobserved duration from independent draws. Repeating a probe can expose a variance that one segment cannot reveal. The [duration experiment](durations.py) tests the interpolation formulas. The estimates at large perturbative order and proposed cutoff require further review. No continuum limit or derivation of gravitational dynamics has been established.

**Paper IX.** The point of departure is [Huang's earlier work on group field theory and linguistics](https://philarchive.org/rec/HUATGF). A grammar generates histories. A later query specifies which distinctions an encoding must preserve. Pages 11–37 compare context tests, simultaneous real and arithmetic accuracy, and three ordered outputs. Pages 37–50 include a synthetic experiment on 6,917 pairs of trees. Pages 92–97 give a finite test of one-bit representations for four positions under several query laws. With uniform even-parity inputs and uniform positions, requiring the decoded vector to be legal raises the optimal bit error from 1/4 to 3/8. [late_queries.py](late_queries.py) enumerates the alternatives. No human annotation or corpus result is claimed.

## Companion studies

- **II** derives the one-step likelihood test and checks all 729 cells of a damaged-table construction. A change in the permitted shared resource affects the cost.
- **III** builds a seven-state realization that passes two readings at a given interval and fails the third. It supplies the integer interpolation and a contrast with full returns.
- **IV** examines a diagram with competing refinement routes, the obstruction from freezing an intermediate choice and the dependence of the cost on two limiting operations.
- **VI** compares bare, summed and conditioned readings after subdivision. A three-entry calculation tests the effect of normalizing a sum over histories.
- **VII** uses the joint likelihood after a six-bit calibration. For the specified star, distance bound ten and worst-case error at most one tenth, the bounds are 3,983–16,800 trials for the full record and 4,955–35,800 for the pair summaries. The exact binary threshold does not settle either multiclass optimum. The final example identifies the common scale ambiguity with unknown attenuation.
- **VIII** works through adaptive rank measurements, elimination with two relations, a change of interior invisible at the boundary and repeated noisy rank observations.

[Companion calculations](companions.py) · [Expected output](CompanionChecks.txt) · [Earlier controls](../07/README.md)

## Evidence and reproduction

The [14 new theorem statements](Statements.txt) in [Observations.lean](Review7E/Observations.lean) concern the polynomial witness, positivity, binary precision and the rational variance identity. [ProofIndex.csv](ProofIndex.csv) and [ProofChecks.txt](ProofChecks.txt) record their names and the independent replay. The mapping from the field to these statements is a written argument. The [earlier scope register](../07C/Scope.csv), [source records](../07D/Sources.csv) and [additional references](NewSources.csv) help distinguish formal implications, written proofs, experiments and proposals. A successful build or proof replay does not validate every manuscript claim.

Run the following from the repository root with Python 3.10 or later. The numerical controls use the standard library. Lean and Lake 4.36.0, the [pinned proof dependencies](../04/README.md#reproduction) and the [independent checkers](../05/README.md#reproduction) support the proof suite.

```sh
python3 rounds/07E/check.py
python3 rounds/07E/verify_proofs.py --external
sh verify.sh --external
```

The full suite compares the outputs against [Checks.txt](Checks.txt) and includes the earlier rounds and negative controls. Run Python with assertions enabled. The numerical checks examine the stated instances.

The [XeLaTeX builder](build.py) combines the [new source files](tex), [annotated listings](edition.py), and [earlier companion sources and preamble](../06/tex). Use TeX Live with the fonts Liberation Serif, Lato, DejaVu Sans Mono and Latin Modern Math, the packages in [format.tex](../06/tex/format.tex), and fvextra. The additional layout check uses PyMuPDF 1.26.6.

```sh
python3 rounds/07E/build.py -j 3
python3 rounds/07E/check_layout.py --compare
```

The normal build writes to `build/round07E`. The comparison checks the outlines, page text, external link destinations and rendered pixels against the tracked PDFs. A different font or TeX installation can change the pagination or rasterization. To inspect only the tracked PDFs, omit `--compare`. The build option `--install` replaces tracked PDFs. Use `check_layout.py --record` to update the page table after editorial review.

## Next review

[Round 7F at Ultra](../07A/README.md#sequence) is the adversarial review. Priorities include the hypotheses behind minimality, the group field asymptotics, the distinction between measured frequencies and exact residues, and the transfer from grammatical examples to linguistic interpretation. The page index is a starting point for checking individual claims against their sources and counterexamples. Final production follows in Round 8.
