# Round 3 · Theorem Candidates and Counterexamples

[Read the 29-page review](Round_3.pdf) · [Claim register](Claims.csv) · [Counterexamples and controls](Counterexamples.csv) · [Recorded test output](Checks.txt)

Stages 3–4 extend [P00](../02/P00.md). The claims have mathematical arguments and targeted finite tests. All 26 records remain outside the repository’s Lean certification for this round. The earlier formal checks are unchanged. Priority remains open. This is a research review before manuscript drafting.

## Main decisions

| Study | Candidate and alternative | Next proof question |
| --- | --- | --- |
| [Common core](foundations/Obligations.md) | Typed finite sums, coefficient maps, cancellation of a common factor and repeated return. | Can the enumerator be bridged to an abstract finite sum without changing multiplicities? |
| [I](tensor/BoundaryRows.md) | Complete rows can certify a cost missed by separate cut bounds. Scattered entries need a different argument. | Is the alleged low-cost decomposition available over the residue field? |
| [II](physics/physics.md) | A charged classical common cause can be more expensive under residue constraints. | Does the physical protocol supply the coefficient representative? |
| [III](reuse/Horizon.md) | For eight fine steps the proposed minima for one observation, two observations and full return are 5, 7 and 9. | Check the polynomial relation and the positivity of the conjugated realization. |
| [III–IV](refine/refinement.md) | Compare exact return and finite precision. A finite divisibility diagram uses both paths from 2 to 12. | Which equalities hold on all states and which hold after encoding? |
| [IV](refine/ContinuousTime.md) | A fixed chain permits a continuous time parameter on a specified real completion. | Establish the overlap estimate, the strong extension and the separate norm obstruction. |
| [V–VI](spin/V_VI.md) | The full connected coefficient and the melonic part already differ at order two. Normalized interaction orders can be inserted at fixed precision. | Check marked automorphisms, affine extension counts and the four-digit ceiling. |
| [VII–VIII](inverse/reconstruction.md) | Calibrated distances admit a precision threshold. Marked relations admit a query budget. | Track the cost of the probe and distinguish the relation space from its many possible interiors. |
| [IX](language/Language.md) | Ambiguity changes the cost of representing a complete table while preserving its language. | Prove the valuation lemma and the energy bound independently of the asymptotic construction. |

## Reading the registers

The scope column separates reusable core results, established benchmarks, deductions conditional on outside inputs, finite problems and limiting regimes. A finite scope may still quantify over every finite size. The dependency column records the argument route and prior setup. The P00 identifiers retain their leading zeros. D1–D6 and D5a are local dynamics claims. The five F records refine the existing obligations. A script tests the examples and supporting calculations for each challenge. Some general exclusions also require the corresponding mathematical argument. The last column of Claims.csv gives a suggested proof sequence, with 1 first. It does not grade novelty or certainty.

The external Gaussian cut evaluation E01 is used in I-B. The new finite language comparison does not invoke E02. Simultaneous accuracy of a single table is distinct from the split-error premise in P00 (16). The stronger general applications X02 and X03 remain conditional. The comparison with existing results is targeted. For the wider context see the [Round 1 sources](../01/Sources.csv).

## Reproduction

With Python 3.10 or later, run `python3 rounds/03/check_round.py` from the repository root. This checks both registers and executes ten standard-library suites. The root command `sh verify.sh` additionally checks the saved outputs and runs the earlier Lean 4.36.0 programs and rejection tests. Assertions must remain enabled. The two diagram checks use separate momentum and strand calculations.

To regenerate the report use `python3 rounds/03/render.py`. The build combines [Review.tex](Review.tex) and the nine notes with Pandoc 3.1 and XeLaTeX. It uses the Liberation Serif, Lato, DejaVu Sans Mono and Latin Modern Math fonts and a TeX Live installation with TikZ, unicode-math, titlesec, fancyhdr, geometry, bookmark, booktabs, longtable, calc and needspace. The output is `build/round03/Round_3.pdf`. The PDF numbers displayed formulas within each note. Its bookmarks and source links are active.

## Stopping point

Round 4 covers Stages 5–6 at Max. Start with F01–F05 and small arithmetic or diagram certificates. Record exactly which statements the Lean kernel accepts and which still rely on written arguments or external results. Further priority review, independent verification and manuscripts remain separate.
