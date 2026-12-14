# Round 7B · The Cost of Preserving Observations

[37-page mathematical dossier](Round_7B.pdf) · [25 results and open tasks](Results.csv) · [Exact checks](Checks.txt) · [Lean proof and its premises](Closure.lean) · [Verification targets](Formalization.md)

The eight studies develop the foundational papers on ATF (I), quantum spacetime and field theory (V), and language (IX). They also contribute to the focused studies of repeated measurement (III) and subdivision (VI). The numbered studies here are sections of the dossier. They do not change the numbering of the nine manuscripts.

## Main results for independent review

| Pages | Argument | Main test | Executable checks |
| --- | --- | --- | --- |
| 3–6 | [Changes of precision](7b_realization.md) | A family has precisely two minimal low/high cost pairs under linear transfer, (r, r) and (1, r+1). A different realization repairs the earlier failed coordinate deletion. | [Paired states and matrix controls](7b_realization.py) |
| 7–10 | [Closing a line](7b_closure.md) | For the 25-state source, two bits cost 1 coordinate for an open reading, 9 for an unrestricted trace alone, and 13 for both. Three bits raise the joint minimum to 25. | [Independent linear congruences](7b_closure.py) |
| 11–14 | [Projected tetrahedral rank](7b_rank.md) | The analytic one-copy interval is 37–67. A finite obstruction raises the lower endpoint to 39. The asymptotic rate is 27. | [Exhaustive frames and flow descent](7b_rank.py) |
| 15–17 | [Independent rank checks](7b_rank_audit.md) | Charging conjugate flow pairs separately makes 67 exact. The unrestricted rank remains open. | [Trace tensors and orbit count](7b_rank_audit.py) |
| 18–22 | [Face refinement](7b_complexes.md) | A first-digit criterion on ternary complexes and a fixed diagram in which tripling an exterior or interior line preserves four or eight digits after normalization. | [Incidence and diagram checks](7b_complexes.py) |
| 23–25 | [Connected Wick diagrams](7b_graphs.md) | The possible rows on a line at zero boundary determine the raw precision. A sixth-order example disproves a stronger universal normalized bound. | [All connected labeled pairings through order three and the exceptional example](7b_graphs.py) |
| 26–31 | [Quantum boundary probes](7b_quantum.md) | The position law permits a family of precision profiles. Ten commuting settings suffice in the specified model. One different measurement with 81 outcomes also suffices. | [Channel, phase and measurement tests](7b_quantum.py) |
| 32–36 | [Grammar and interpretation](7b_language.md) | A divisor formula gives the minimum for a periodic real signal and exact arithmetic readings at every unary depth. It extends to binary trees whose readings depend only on leaf count. | [Pulses and 197 trees](7b_language.py) |

Pages 1–2 fix the experimental question. Page 37 compares the two lines in the same marked diagram and explains the limits on physical inference. All quantities in the table refer to the particular models defined in the linked arguments.

## Evidence and comparison with earlier work

The earlier [26-claim register](../06/Evidence.csv) and [Round 7 decisions](../07/Review.csv) remain intact. The new [result register](Results.csv) uses a separate B01–B25 numbering. The dependency column identifies the main research thread. It is not a complete formal proof graph. Entries B24 and B25 are open tasks.

- **Derived** identifies a reconstruction or application of prior mathematics. Modules of contexts, simulation by paired states, Newton's identities, binary product-span bounds, finite Fourier transform methods and quantum channel discrimination have prior literature. The notes identify relevant sources at the point of use.
- **Candidate** identifies a written assertion under explicit hypotheses. A candidate is subject to further checking of both proof and precedence. No claim of originality, author approval or external peer review is implied.
- **Computer-assisted** identifies the finite step in B09. The frame argument reduces the obstruction to 56,250 cases before testing independence. Rank 39 is a lower bound, with no construction of that length asserted.
- **Finite witness** identifies the explicit exceptional diagram in B16. It invalidates a proposed extension of the stronger full-plane bound. The formula for the full plane survives.
- **Formal scope.** The new Lean file proves the arithmetic implication from a bounded coefficient list, a derivative divisibility premise, a prime test and evaluation at one to a degree lower bound. It does not prove the transfer-matrix construction or the full minimum. The file is checked separately with Std. Prior exports still use Lean and Nanoda. No new statement is represented as part of those earlier exports.

The article applies earlier tensor geometry and finite-group field results conditionally. The limits of the Euclidean comparison are discussed in [Round 7A](../07A/geometry.md). No assertion about an observed spacetime, a gravitational continuum, a physical choice of quantum channel or human language processing follows from these finite bounds.

## Reproduction

Run from the repository root. The finite suites require only Python 3.10 or later with assertions enabled. The separate Lean check uses the existing Lean 4.36.0 toolchain. The full run also requires the [pinned proof environment](../04/README.md) and [external checker setup](../05/README.md).

```sh
python3 rounds/07B/check.py > /tmp/atf-7b-checks.txt
diff -u rounds/07B/Checks.txt /tmp/atf-7b-checks.txt
lean --trust=0 -DwarningAsError=true rounds/07B/Closure.lean
sh verify.sh --external
```

The dossier uses the Round 6 XeLaTeX format and fonts, Pandoc 3.1.11.1 and the longtable package. The eight Markdown files are the source of the eight study sections. The installer rejects layout warnings. The optional final check uses PyMuPDF to examine the reviewed edition.

```sh
python3 rounds/07B/build.py --install
python3 rounds/07B/check_layout.py
```

## Next boundary

Round 7B ends with the written arguments, finite controls and formalization priorities. The next setting is **Max for 7C**. The [long-edition targets](../07A/Sections.csv) remain 120, 132 and 120 pages respectively, each independently exceeding 100 pages including its own appendices. The 37 pages of this dossier are intermediate research material. There is no addition of its pages to the current manuscript lengths.
