# Arithmetic Tensor Fields and Quantum Spacetime

*Physical Realizability, Refinement, and Reconstruction*

[Book manuscript](Arithmetic_Tensor_Fields_and_Quantum_Spacetime.pdf) · [Result index](Results.csv) · [Reference index](References.csv) · [BibTeX for the ten titles](Cite.bib) · [License](LICENSE.md)

Wanhong Huang · [huangwanhong@serendip.ngo](mailto:huangwanhong@serendip.ngo) · Research manuscripts for review, 2026

The book starts with a three-label signal. If two preparations give the same first reading, which later operations can distinguish them? Its eight chapters study that question through composition, shared randomness, repeated transitions, group fields and reconstruction. A separate study asks what a parser must remember to answer later questions about derivations.

## Reading and citation

The book runs to 339 pages. The introductory experiment is on page 3, the synthesis begins on page 333 and the bibliography starts on page 336. Every article below has an independent title, abstract, local numbering, appendices and bibliography. [Page counts](Pages.csv) separate the two opening pages, main text, technical appendices including methods, annotated calculations and references.

| Article | Book pages | Opening | Main | Technical | Calculations | References | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Arithmetic Tensor Fields, Composition and the Cost of Preserving Observations](articles/Arithmetic_Tensor_Fields.pdf) | 4–126 | 2 | 54 | 42 | 26 | 2 | 126 |
| [Shared Randomness and Arithmetic Precision in Three-Detector Experiments](articles/Shared_Randomness.pdf) | 127–139 | 2 | 6 | 7 | 0 | 1 | 16 |
| [Hidden State Dimension under Repeated Stochastic Refinement](articles/Hidden_State_Dimension.pdf) | 140–151 | 2 | 7 | 5 | 0 | 1 | 15 |
| [Compatible Markov Refinement, Continuous Time and the Arithmetic Cost of Coarse Graining](articles/Compatible_Markov_Refinement.pdf) | 152–162 | 2 | 7 | 5 | 0 | 1 | 15 |
| [Arithmetic Tensor Fields, Group Field Theory and Quantum Spacetime](articles/Group_Field_Theory_and_Quantum_Spacetime.pdf) | 163–294 | 2 | 54 | 46 | 32 | 2 | 136 |
| [Subdivision Tests for Discrete Dynamics in a Finite Group Field Model](articles/Subdivision_Tests.pdf) | 295–306 | 2 | 6 | 6 | 0 | 1 | 15 |
| [Arithmetic Precision and Distance Recovery on a Calibrated Three-Arm Network](articles/Distance_Recovery.pdf) | 307–320 | 2 | 5 | 9 | 0 | 1 | 17 |
| [Boundary Probes and the Reconstruction of Microscopic Relations](articles/Boundary_Probes.pdf) | 321–332 | 2 | 6 | 5 | 0 | 1 | 14 |
| [Arithmetic Tensor Fields for Formal and Computational Language](articles/Formal_and_Computational_Language.pdf) | Separate | 2 | 58 | 42 | 29 | 2 | 133 |

Use the title and local numbering of the edition you read. The manuscripts use LaTeX `\cite` with bibliographies ordered by first appearance. Each linked reference carries return links to its citation pages. The book uses `\ref` or `\pageref` for in-volume material. The manuscripts identify related unpublished work by author and title. Working identifiers survive in source filenames and in the archived research record.

Open [Index.html](Index.html) locally beside the PDFs to search result headings and jump to their pages. The [concordance](Results.csv) maps each numbered result to its local article page, any book location, the modular TeX source and the earlier internal review. Descriptive headings identify untitled statements. The [reference register](References.csv) records the local number, citation key, bibliographic fields, destination and citing pages for each entry. Its 200 rows include the same works in different bibliographies.

## Scope, authorship and evidence

Page 2 of each work gives the license, epistemic limits, neutrality statement, AI disclosure, research history and correspondence address. The human author, Wanhong Huang, conceived the project and takes responsibility for the work. The disclosure records further development in discussion with ChatGPT (OpenAI, GPT-6.3 Astra) and substantial automation of experiments, proof work and drafting. The [project history](https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/commits/main/) records milestones. It omits some intermediate steps.

These are research drafts awaiting independent review. **Two arguments require particular attention.** In the group field article, Proposition A.5 on page 72 concerns a large-order estimate and Proposition A.7 on page 76 concerns mass at the cutoff. In the book these are Propositions 5.A.5 and 5.A.7 on pages 232 and 236. A continuum law of gravity remains open. The language experiments use synthetic inputs.

The [previous review](../07F/README.md) records the mathematical and computational evidence. This edition retains the 131 numbered statements. The comparison ignores added labels and nonbreaking spaces at citations. It covers statements independently of proofs, examples and interpretations. Lean and the external proof checker cover the encoded results described in earlier verification records. [FormalSources.sha256](FormalSources.sha256) fixes the 51 tracked Lean source files for this edition. Source equality checks do not replay proofs.

## Reproduction

Use Python 3.10 or newer, XeLaTeX with a full TeX Live installation and the fonts Liberation Serif, Lato, DejaVu Sans Mono and Latin Modern Math. The PDF audit used PyMuPDF 1.26.6. Run from the repository root with assertions enabled.

```sh
sha256sum --check rounds/08/FormalSources.sha256
python3 rounds/08/build.py -j 3
python3 rounds/08/check.py --compare
python3 rounds/08/package.py
```

[Build](build.py) assembles complete TeX sources from [the manuscript files](tex), [the scope statements](front.py), [the reference data](sources.py) and the archived calculations. It writes to `build/round08/`. A selected set can be built with `python3 rounds/08/build.py book V IX`. The installed copies remain untouched unless you pass `--install`. Use `python3 rounds/08/check.py --record` to regenerate the indexes for a deliberately revised edition.

[Audit](check.py) checks result headings and destinations, citation numbers and return links, title pages, margins, the review comparison and the registers. The optional comparison checks rebuilt text, outlines, named destinations, link targets and rendered pixels at 72 dpi. Different TeX or font versions can affect pagination. The link tests verify the embedded addresses and local targets. They cannot guarantee future availability of external websites or the truth of a cited claim.

[Packaging](package.py) verifies the installed files and writes two ZIP archives with SHA-256 manifests under `build/round08/release/`. Extract the reader archive as a unit to preserve its relative links. Each standalone source in the other archive includes its own bibliography, figures and listings. Compile with XeLaTeX until the labels stabilize. For experimental and Lean verification see the [repository reproduction guide](../../README.md#reproduction).
