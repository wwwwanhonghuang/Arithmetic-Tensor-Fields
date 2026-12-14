# Round 7A · Foundational studies and technical appendices

[Research programme and results for review](Round_7A.pdf) · [Technical appendices](Technical_Appendices.pdf) · [Integrated book](../06/Arithmetic_Tensor_Fields_and_Quantum_Spacetime.pdf) · [Language draft](../06/Paper_IX.pdf)

## Scope

Three papers will each exceed 100 pages including their own appendices. The targets in [Sections.csv](Sections.csv) are provisional allocations for 43 sections. The final test uses actual pages of the individual manuscripts with the existing type size and margins. We plan enough substantive material to exceed 100 pages before bibliography, covers or front matter. A page of the book or shared appendix cannot satisfy a missing page in an individual study. A missing proof or unsupported physical claim blocks acceptance even if the page count is met.

| Study | Present short PDF | Planned main and appendix pages | Research task |
| --- | ---: | ---: | --- |
| [I](../06/papers/Paper_I.pdf) | 6 | 84 + 36 | [ATF foundations](expansion_ATF.md), operational equivalence, arithmetic realization, research programme and application studies |
| [V](../06/papers/Paper_V.pdf) | 8 | 94 + 38 | [Quantum spacetime and field theory](expansion_QFT.md), generative GFT, QFT observables, reconstruction, coherent tests and limits |
| [IX](../06/Paper_IX.pdf) | 9 | 84 + 36 | [Formal and computational language](expansion_Language.md), ordered grammar, interpretation, reuse and exact experiments |

The numbering keeps Papers I–VIII together and IX independent. Paper V houses the joint quantum spacetime and field theory treatment. VI remains a focused companion about subdivision and measurement. The long editions are pending.

## Relation to the mathematical preprints

[Euclidean tensor geometry and the tetrahedral interaction](geometry.md) examines the reported unification claim and gives a concrete comparison. The supplied geometry prices shared indices. The mathematical sources give no evidence of a unification of general relativity with quantum mechanics. The projected tetrahedral vertex has a direct complex rank calculation. A new argument for review bounds its binary cost at every finite power. The single-copy bounds are 30 and 79, with limiting rate 27. The matching upper bound for the unprojected rate of 81 comes from an external preprint. Neither computation determines spacetime dynamics. See the note for definitions, prior work and proof limits.

## Technical appendices in the current edition

Each manuscript now carries a worked appendix after its bibliography. The companion PDF collects exactly those six appendices with a reading guide. They are integrated into the book following the collected references. The [expanded specification](appendix_map.md) assigns five groups of material per study to the longer editions. These 30 specifications include the work already developed and extensions still to write.

| Paper | Book pages | Subject | Reproduction |
| --- | ---: | --- | --- |
| [II](../06/papers/Paper_II.pdf) | 54–56 | The exact likelihood threshold and a two-label error example | [Channel checks](../07/r7channel.py) |
| [III](../06/papers/Paper_III.pdf) | 57–59 | A seven-state realization and the third observation | [Matrices](../07/r7_time.py) and [formal witness](../07/Review7/Twelve.lean) |
| [IV](../06/papers/Paper_IV.pdf) | 60–62 | Two routes to twelve and a blocked extension | [Exact arithmetic](check_IV_VI.py) |
| [VI](../06/papers/Paper_VI.pdf) | 63–66 | Loss of precision on conditioning and a sharp guard-digit bound | [Exact arithmetic](check_IV_VI.py) |
| [VII](../06/papers/Paper_VII.pdf) | 67–69 | Validation, joint ambiguity and a smaller sufficient sampling budget | [Distance and sampling checks](check_marginals.py) |
| [VIII](../06/papers/Paper_VIII.pdf) | 70–72 | Reconstruction over the four-element field from eight equal answers | [Search transcript](check_search.py) |

Two changes affect the existing main text. II distinguishes Shannon entropy from the expected number of fair coins consumed by a specified protocol. VII corrects a planar perturbation that changed one pair marginal. Its replacement alternates on a cube. The old proof register remains historical.

## Evidence

[Checks.txt](Checks.txt) records the deterministic finite calculations. [Controls.lean](Controls.lean) contains seven new elementary statements, five on the integer perturbation and two on flow coordinates. Lean checks these with Std separately. The 251 earlier exported statements and the 16 Round 7 supplements are still independently checked by Lean and Nanoda in the extended run. The Round 7A controls are outside those exports. The [26 earlier entries](../06/Evidence.csv) retain their classifications in the [review](../07/Review.csv).

The arguments for general typed minima, rank bounds, quantum channels and language realizations are written candidates. No general theorem follows from the finite enumerations. The source notes identify prior constructions including the module of contexts, inner rank, graph cuts and channel distinguishability. Author review, formal coverage, external checks of priority and peer review remain necessary.

## Reproduction

From the repository root with Python 3.10 or newer and the [existing Lean environment](../04/README.md), run

```sh
python3 rounds/07A/check.py | diff -u rounds/07A/Checks.txt -
lean --trust=0 -DwarningAsError=true rounds/07A/Controls.lean
sh verify.sh --external
```

For the PDFs use XeLaTeX and the [Round 6 fonts and packages](../06/README.md). Without the install flag the build copies stay in the ignored build directory. Use the final command with PyMuPDF installed to check page counts, appendix text and rendered bodies.

```sh
python3 rounds/06/build.py book II III IV VI VII VIII --install
python3 rounds/07A/build.py --install
python3 rounds/07A/check_layout.py
```

## Sequence

| Round | Proposed effort | Deliverable |
| --- | --- | --- |
| 7A | Ultra | Assess the gaps, derive controls, prepare six worked appendices and set the individual length requirements |
| 7B | Ultra | Develop and challenge the general results and settle the precise comparison with prior theorems |
| 7C | Max | Formalize selected statements and publish the remaining proof obligations |
| 7D | Ultra | Review the literature, attribution, physical interpretation and language experiments |
| 7E | Max | Write and compile the three long studies and complete the six technical appendix programmes |
| 7F | Ultra | Conduct an adversarial review, check actual lengths and verify all manuscript claims |
| 8 | High | Final typesetting and publication package |

This extension precedes the previously scheduled production round. Work pauses after 7A for the effort boundary. The next round is 7B.
