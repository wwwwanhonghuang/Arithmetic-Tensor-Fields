# Round 6 · Interpretation and manuscripts

[Arithmetic Tensor Fields and Quantum Spacetime](Arithmetic_Tensor_Fields_and_Quantum_Spacetime.pdf)

*Physical Realizability, Refinement, and Reconstruction*

This 72-page research draft integrates Papers I–VIII. The first 53 pages contain the studies, synthesis and references. The final 19 pages contain the new [worked appendices](../07A/Technical_Appendices.pdf). The opening experiment uses a signal sent down a three-state channel. Different observers can keep a frequency estimate, an exact record of counts, or the interface needed to repeat an operation. In the concluding comparison, two devices agree if every allowed continuation gives the same observation. Which continuations the experiment permits matters for all eight studies.

[Paper IX](Paper_IX.pdf) is an independent nine-page study of formal language and computational representations. It connects [Huang’s GFT linguistics proposal](https://philarchive.org/rec/HUATGF) to ordered grammars with marked histories. It compares three tasks, namely reading one input, serializing the count function and representing its whole output table. Its resource bounds refer to the specified representations. They imply no computational lower bound for ordinary language comprehension.

The reviewed copies incorporate the [Round 7 revisions](../07/README.md) and the [Round 7A supplements](../07A/README.md). The 53-page version is [archived here](https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/blob/1102d1e54f5be37d7f55c1a3517b8aa28694268d/rounds/06/Arithmetic_Tensor_Fields_and_Quantum_Spacetime.pdf). The [original submission](https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/tree/521d7bbee4a545272a32fbf8105df65db8fe1def/rounds/06) is preserved at its own commit.

## Reading guide

The individual manuscripts share their body text with the book. Section and equation numbers are local to each paper. The book collects references on pages 52–53. Each standalone manuscript has its own bibliography. The appendices follow the references. Use the [page map](../07A/README.md#technical-appendices-in-the-current-edition) for their separate locations. Papers I, V and IX remain the short versions pending expansion.

| Study | Book pages | Main comparison | Claims |
| --- | --- | --- | --- |
| [I](papers/Paper_I.pdf) | 3–8 | A full composition interface versus a partial observation of a gauge boundary | F01–F04, I-A, I-B |
| [II](papers/Paper_II.pdf) | 9–14 | Frequency data and residues for a common cause at three detectors | II-A, II-B |
| [III](papers/Paper_III.pdf) | 15–20 | One reading, repeated readings and exact return at a fixed subdivision | F05, D1–D4 |
| [IV](papers/Paper_IV.pdf) | 21–26 | Compatible encoders, the continuous limit and denominator cost | D5, D5a, D6, IV-A |
| [V](papers/Paper_V.pdf) | 27–33 | A full perturbative order and a restricted graph ensemble | V-A, V-B |
| [VI](papers/Paper_VI.pdf) | 34–38 | Bare subdivisions, normalized insertions and a conditional reading | VI-A, VI-B |
| [VII](papers/Paper_VII.pdf) | 39–43 | Full and marginal calibration records for distance reconstruction | VII-A |
| [VIII](papers/Paper_VIII.pdf) | 44–49 | Detecting and recovering a space of relations under restricted probes | VIII-A, VIII-B |
| [IX](Paper_IX.pdf) | Separate | Arithmetic visibility, derivation counts and sharp real error thresholds | IX-A, IX-B |

## Evidence

[Interpretation](Interpretation.md) records Stage 8. [Evidence.csv](Evidence.csv) maps the 26 claim IDs to primary sections, theorem names, prior proof scopes and limitations. To inspect the hypotheses, consult the [Lean statements](../05/Statements.txt), [source index](../04/ProofIndex.csv) and [audit decisions](../05/Audit.csv). The claim IDs refer to the earlier programme. See [Review.csv](../07/Review.csv) for supplementary formal statements, changes and limits. A claim may now have a sharper written formulation.

- Five shared items have formal core results. Sixteen application items have formal components whose hypotheses must be supplied for the paper's interpretation. Five items have written arguments alone, namely I-B, II-B, D6, VIII-B and IX-B.
- The ordinary spectral input to I is conditional. In II the endpoint construction is a written argument. III uses positive constructions in addition to formal dimension obstructions. IV works on specified refinement families. The two-multiplier lower bound in its discussion is a written extension.
- V concerns individual coefficients of a finite colored model. VI tests specified changes of a line. VII assumes a calibration. VIII reconstructs a marked relation space. None establishes a gravitational continuum limit or an experimental result about spacetime.
- IX uses a single rational output with simultaneous real and modular accuracy. The sharp projection inequality, strict finite optimum, serial automaton argument and rate proof are written results. Uncharged denominators and the freedom to choose a vanishing error sequence matter.
- [Worked checks](Checks.txt) include the explicit endpoint distributions, root and contrast matrices, normalized and conditional examples, sample counts, small reconstruction protocol and rational language tables. These checks support the examples. General claims still require their proofs.

## Reproduction

Use Python 3.10 or later from the repository root. The first command uses the standard library. The second includes the [pinned Lean and independent proof-checking environment](../05/README.md#reproduction) and all earlier numerical suites.

```sh
python3 rounds/06/check_manuscripts.py
sh verify.sh --external
```

For typesetting, install XeLaTeX with the packages listed in [format.tex](tex/format.tex) and the fonts Liberation Serif, Lato, DejaVu Sans Mono and Latin Modern Math. The first command builds the book and all nine papers. The second selects the book and the separate study. Scratch output in `build/round06/` includes assembled LaTeX files, logs and PDFs. Append `--install` to replace the corresponding manuscript copies after reviewing the logs. Run `python3 rounds/06/check_manuscripts.py --index` to regenerate the evidence index after an intentional change to the proof map.

```sh
python3 rounds/06/build.py -j 3
python3 rounds/06/build.py book IX
```

The [shared sources](tex) are the primary text. [build.py](build.py) selects cited entries from the [source register](../01/Sources.csv) with additional references and corrections recorded in the script. Changes of TeX distribution or fonts can change pagination.

## Review status

All nine papers are AI-assisted drafts prepared for author review. Authorship and contact metadata follow the working manuscript convention. The drafts carry no assertion of external peer review, empirical confirmation or priority. [Round 7](../07/README.md) documents the internal critical review and supplementary evidence. Round 8 at High is reserved for final typesetting and packaging.
