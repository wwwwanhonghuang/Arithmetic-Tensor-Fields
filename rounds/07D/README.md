# Round 7D · Observation and Evidence in Arithmetic Tensor Fields

[Research review](Round_7D.pdf) · [Prior results and limits](Attribution.csv) · [Source records](Sources.csv) · [Computational checks](Checks.txt) · [Lean statements](Statements.txt)

This 32-page supplement prepares the long editions. It leaves the earlier [book and language study](../06/README.md) intact. [Attribution.csv](Attribution.csv) maps every [7B entry](../07B/Results.csv) to its closest reviewed antecedents, its intended use and a remaining restriction. The 59 records include repeated works used for different arguments and two versions of the earlier linguistics proposal. This targeted review cannot establish priority.

## Results and their limits

| Pages | Analysis | Reproduction |
| --- | --- | --- |
| 3–6 | [State costs](d_foundation.md). A signed response needs 10 coordinates and the associated event needs 19 in one example. The gap depends on charging the implementation for the affine conversion. | [Readouts](readout_test.py) |
| 7–10 | [Geometry and rank](d_rank.md). The geometric lower-bound argument gives 39 for one copy. The upper bound 67 is optimal under separate orbit charges. Bremner and Stavrou already classified the two local trace tensors. The unrestricted exact rank remains unresolved here. | [Binary words and projective arcs](rank_test.py) |
| 11–14 | [Group fields](d_gravity.md). A finite signed sum with odd total mass admits an explicit comparison when one line per graph changes. A cone of field configurations makes the proposed positive quartic tilt nonnormalizable at nonzero conjugate coupling. Formal coefficients survive. | [50,088 comparisons over nine modes](mixture_test.py) |
| 15–17 | [Quantum probes](d_quantum.md). Two laws agree on nine commuting settings and yield different tripling precisions. Under a denominator bound three exact depth queries suffice for the profile. These queries have separate statistical costs. | [Probe and discrimination tests](probe_test.py) |
| 18–21 | [Periodic interpreters](d_language.md). A pulse family exhibits a tradeoff between state dimension and rational output height. The general stored-parameter problem is open. | [7,740 paired tests](height_test.py) |
| 22–24 | [Tree shape](tree_experiment.md). Switching from leaf count to a structural question changes when width three is necessary. Full devices pass on all 13,834 trees. Count information alone gives half of the structural answers on this paired design. | [Experiment](tree_experiment.py) · [95 cells](TreeCells.csv) · [Summary](tree_experiment.txt) |
| 25–28 | [Attachment and compression](d_attachment.md). A finite interpretation of [Huang's proposal](https://philarchive.org/rec/HUATGF) changes the observation after encoding. Exact cue recovery costs one bit per port. With fewer bits the best strategy depends on the query distribution. | [492,440 indexed queries and 231 weighted query laws](attachment.py) |

Pages 1–2 give an example with two bracketings and equal history counts. Page 29 sets out the implications for Papers I–IX. Pages 30–32 give the source locators. All language inputs are synthetic. The prescribed corpus comparison is a research design, with no reported participant or corpus results.

## Formal scope

The [earlier register](../07C/Scope.csv) remains a record of that release. Three additional modules compile under Lean 4.36.0 with trust level zero and warnings treated as errors.

| Module | Named theorems | Formal result | Additional obligations |
| --- | ---: | --- | --- |
| [Arc](Review7D/Arc.lean) | 8 | Nine independent twisted products over a four-element field force ordinary span dimension at least six. Explicit cut and projection hypotheses then give 39. | The original tensor must supply the rank and projection witnesses. Sharpness of the auxiliary bound and the proposed grouped-power estimate are written arguments. |
| [Profiles](Review7D/Profiles.lean) | 16 | Three depths identify an entire profile given the specified valuation formula and a bound on every finite ceiling. | Derive the hypotheses from the channel, construct the integer witnesses and account for sampling. |
| [PairRigidity](Review7D/PairRigidity.lean) | 14 | Under the stated error bound, width two is impossible even with arbitrary right-subtree-indexed transitions for the structural query modulo 4 and for count parity modulo 16. | Specialization to a bilinear device, explicit upper constructions and the full table of minima appear in the text. |

The [public index](ProofIndex.csv) includes 38 named results and 33 generated theorems. Dependencies use only the audited base axioms of propositional extensionality, choice and quotient soundness. Lean and Nanoda accepted the same exported proofs, covering 21,341 declarations including dependencies. The total includes imported mathematics. This check covers the listed formal statements, with their premises.

## Reproduction

From the repository root, use Python 3.10 or newer with assertions enabled. For Lean, use the [pinned environment](../04/README.md#reproduction) and [external verification tools](../05/README.md#reproduction).

```sh
python3 rounds/07D/check.py
python3 rounds/07D/verify_proofs.py --external
sh verify.sh --external
```

The first command reproduces the seven experiments and validates both registers. The last command includes prior work and compares the new output to the saved checks. The review is built with Pandoc 3.1.11.1, XeLaTeX, longtable and the [shared fonts and preamble](../06/tex/format.tex). The optional layout comparison uses PyMuPDF.

```sh
python3 rounds/07D/build.py
python3 rounds/07D/check_layout.py --compare
```

The normal build writes to `build/round07D`. Use `--install` with the build command to replace the tracked review after inspection.

## Next manuscript stage

[Round 7E at Max](../07A/README.md#sequence) is reserved for writing and compiling the long studies and completing the other six appendix programmes. The individual targets of more than 100 pages for I, V and IX include their own appendices. The review adds no pages to those counts.
