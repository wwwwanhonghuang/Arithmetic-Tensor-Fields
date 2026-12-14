# Arithmetic Tensor Fields and Quantum Spacetime

*Physical Realizability and Reconstruction under Refinement*

[Book manuscript](Arithmetic_Tensor_Fields_and_Quantum_Spacetime.pdf) · [Result index](Results.csv) · [Reference index](References.csv) · [BibTeX for the ten titles](Cite.bib) · [License](LICENSE.md)

Wanhong Huang · [huangwanhong@serendip.ngo](mailto:huangwanhong@serendip.ngo) · Research manuscripts for review, 2026

The book starts with a three-label signal. If two preparations give the same first reading, which later operations can distinguish them? Its eight chapters study that question through composition, shared randomness, repeated transitions, group fields and reconstruction. A separate study asks what a parser must remember to answer later questions about derivations.

## Reading and citation

The book runs to 336 pages. The introductory experiment is on page 3, the synthesis begins on page 330 and the bibliography starts on page 333. Every article below has an independent title, abstract, local numbering, appendices and bibliography. [Page counts](Pages.csv) separate the two opening pages, main text, technical appendices including methods, annotated calculations and references.

| Article | Book pages | Opening | Main | Technical | Calculations | References | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Arithmetic Tensor Fields and the Cost of Preserving Observations under Composition](articles/Arithmetic_Tensor_Fields.pdf) | 4–124 | 2 | 54 | 41 | 26 | 2 | 125 |
| [Shared Randomness and Arithmetic Precision in Three-Detector Experiments](articles/Shared_Randomness.pdf) | 125–137 | 2 | 6 | 7 | 0 | 1 | 16 |
| [Hidden State Dimension under Repeated Stochastic Refinement](articles/Hidden_State_Dimension.pdf) | 138–149 | 2 | 7 | 5 | 0 | 1 | 15 |
| [Compatible Markov Refinement and the Arithmetic Cost of Coarse Graining](articles/Compatible_Markov_Refinement.pdf) | 150–160 | 2 | 7 | 5 | 0 | 1 | 15 |
| [Arithmetic Tensor Fields in a Finite Group Field Model of Quantum Spacetime](articles/Group_Field_Theory_and_Quantum_Spacetime.pdf) | 161–292 | 2 | 53 | 45 | 33 | 2 | 135 |
| [Subdivision Tests for Discrete Dynamics in a Finite Group Field Model](articles/Subdivision_Tests.pdf) | 293–304 | 2 | 6 | 6 | 0 | 1 | 15 |
| [Arithmetic Precision and Distance Recovery on a Calibrated Three-Arm Network](articles/Distance_Recovery.pdf) | 305–318 | 2 | 5 | 9 | 0 | 1 | 17 |
| [Boundary Probes and the Reconstruction of Microscopic Relations](articles/Boundary_Probes.pdf) | 319–329 | 2 | 6 | 5 | 0 | 1 | 14 |
| [Arithmetic Tensor Fields for Formal and Computational Language](articles/Formal_and_Computational_Language.pdf) | Separate | 2 | 57 | 42 | 29 | 2 | 132 |

the title and local numbering of the edition you read. The manuscripts use LaTeX `\cite` with bibliographies ordered by first appearance. Each linked reference carries return links to its citation pages. The book uses `\ref` or `\pageref` for in-volume material. The manuscripts identify related unpublished work by author and title. Working identifiers survive in source filenames and in the archived research record.

Open [Index.html](Index.html) locally beside the PDFs to search result headings and jump to their pages. The [concordance](Results.csv) maps each numbered result to its local article page, any book location, the modular TeX source and the earlier internal review. Result names match the bold parenthetical titles in the text. The [reference register](References.csv) records the local number, citation key, bibliographic fields, destination and citing pages for each entry. Its 200 rows include the same works in different bibliographies.

## Layout of the revised edition

The [earlier typesetting](https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/tree/28a6ad0e4eb055116c0076470d9698fda902ca83/rounds/08) is preserved at its original commit. Titles wrap automatically. The two heading levels use 13.5 and 12 points. Each of the 153 numbered mathematical blocks has a bold type, number and descriptive name. The [result index](Results.csv) covers the 131 theorems, lemmas, propositions and corollaries. The other 22 blocks are definitions and examples.

The integrated volume has 24 figures and 72 tables. The language article adds 7 figures and 22 tables. These counts include the book's opening table and final diagram. Each illustration occupies the top of its page, with a numbered caption and a linked reference in the text. A column in [Pages.csv](Pages.csv) records each type of content for each file.

## Scope, authorship and evidence

Page 2 of each work gives the license, epistemic limits, neutrality statement, AI disclosure, research history and correspondence address. The human author, Wanhong Huang, conceived the project and takes responsibility for the work. The disclosure records further development in discussion with ChatGPT (OpenAI, GPT-6.3 Astra) and substantial automation of experiments, proof work and drafting. The [project history](https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/commits/main/) records milestones. It omits some intermediate steps.

These are research drafts awaiting independent review. **Two arguments require particular attention.** In the group field article, Proposition A.5 on page 70 concerns a large-order estimate and Proposition A.7 on page 75 concerns mass at the cutoff. In the book these are Propositions 5.A.5 and 5.A.7 on pages 229 and 234. A continuum law of gravity remains open. The language experiments use synthetic inputs.

The [previous review](../07F/README.md) records the mathematical and computational evidence. This edition retains the 131 numbered statements. The statement comparison normalizes the headings, cross-references, a transition word and the placement of two tables. It compares the data in those tables directly. Proofs, examples and interpretation receive separate editorial treatment. Lean and the external proof checker cover the encoded results described in earlier verification records. [FormalSources.sha256](FormalSources.sha256) fixes the 51 tracked Lean source files for this edition. Source equality checks do not replay proofs.

## Reproduction

Use Python 3.10 or newer, XeLaTeX with a full TeX Live installation and the fonts Liberation Serif, Lato, DejaVu Sans Mono and Latin Modern Math. The PDF audit used PyMuPDF 1.26.6. Run from the repository root with assertions enabled.

```sh
sha256sum --check rounds/08/FormalSources.sha256
python3 rounds/08/build.py -j 3
python3 rounds/08/check.py --compare
python3 rounds/08/package.py
```

[Build](build.py) assembles complete TeX sources from [the manuscript files](tex), [the scope statements](front.py), [the reference data](sources.py) and the archived calculations. It writes to `build/round08/`. A selected set can be built with `python3 rounds/08/build.py book V IX`. The installed copies remain untouched unless you pass `--install`. Use `python3 rounds/08/check.py --record` to regenerate the indexes for a deliberately revised edition.

[Audit](check.py) checks result headings and destinations, citation numbers and return links, title pages, margins, the review comparison and the registers. The [layout audit](layout.py) verifies the titles of all numbered mathematical blocks, top-of-page placement, caption numbering and cross-references in each PDF. The optional comparison checks rebuilt text, outlines, named destinations, link targets and rendered pixels at 72 dpi. Different TeX or font versions can affect pagination. The link tests verify the embedded addresses and local targets. They cannot guarantee future availability of external websites or the truth of a cited claim.

[Packaging](package.py) verifies the installed files and writes two ZIP archives with SHA-256 manifests under `build/round08/release/`. Extract the reader archive as a unit to preserve its relative links. Each standalone source in the other archive includes its own bibliography, figures and listings. Compile with XeLaTeX until the labels stabilize. For experimental and Lean verification see the [repository reproduction guide](../../README.md#reproduction).
