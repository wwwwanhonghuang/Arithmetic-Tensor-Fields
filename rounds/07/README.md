# Round 7 · Critical review and cross-paper consistency

[Six-page review](Round_7.pdf) · [Revised book](../06/Arithmetic_Tensor_Fields_and_Quantum_Spacetime.pdf) · [Independent language paper](../06/Paper_IX.pdf) · [Individual studies](../06/papers) · [26 decisions](Review.csv) · [16 additional Lean statements](Statements.txt)

Stage 10 is an AI-assisted internal referee exercise. It included proof reconstruction, attempts to falsify the claims, checks against the formal statements and independent numerical calculations. The notes below examine [the Round 6 submission](https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/tree/521d7bbee4a545272a32fbf8105df65db8fe1def/rounds/06). Their section and line references and recommendations describe that version. The working manuscripts and their single source in [rounds/06](../06) now include the resulting corrections. No external editor or human referee has approved the drafts.

## Main decisions

The register gives one primary disposition per claim. It classifies three as corrected, ten as clarified, seven as extended and six as retained. The corrected statements concern the arm period in II, the target of real convergence in VI and the information determined by a count in IX. Other changes include the following.

| Subject | Result of review | Evidence |
| --- | --- | --- |
| [I · Boundary prices](r7boundary.md) | A stronger four-term example passes 25 separate original or contracted cuts and fails the conditional joint inequality. | [Cut tests](r7boundary.py) |
| [II · Common cause](r7channel.md) | The off-period control needs three labels. At one step 306 triples suffice and are necessary for the specified equal-prior test. The alphabet can remain large while entropy tends to zero. | [Likelihood sums and residue search](r7channel.py) |
| [III–IV · Repeated measurements](r7time.md) | Seven states suffice at twelve steps and two readings. A fixed positive split independent of the parent fails on the full even divisibility diagram under the specified ordering. | [Witness reconstruction](r7_time.py) · [Binary basis](Review7/Time.lean) · [Table checks](Review7/Twelve.lean) |
| [V–VI · Field coefficients](r7graphs.md) | Normalizing all seven graphs at order two preserves seven bits. Keeping the four melonic graphs preserves three after division. The two-adic sum at nonzero even coupling of valuation m preserves exactly m+4 bits. | [Direct vertex calculation](r7_graphs.py) · [Cleared scalar proof](Review7/Series.lean) |
| [VII–VIII · Inverse problems](r7inverse.md) | Matching-order sample bounds at trusted precision. Optimal three-coordinate reconstruction takes 2q queries at widths two and three over every field of order q. | [Swapped trees and projective searches](check_r7inverse.py) |
| [IX · Ordered language](r7language.md) | A fixed marking convention permits parity reconstruction. Unknown conventions can disagree on identical total tables. Bounding one output denominator yields a quantitative gap. | [Twenty joint approximations](r7language.py) · [Marked counts](Review7/Language.lean) |

### A consistency test across the physics papers

The same translated product channel occurs in II, V–VI and VII. Starting at 000, the column of the L-step covariance equals both the three-detector law and the tree law with three equal arms of length L. The test computes all three expressions independently. II compares individual arms with the identity. VI compares a whole path with one original step. The difference between exponents L and L−1 is required by the two reference choices. [Cross-paper checks](check_review.py) also test the finite split obstruction and check that every earlier claim and supplementary theorem has an entry in the register.

## Limits of the proof record

[Evidence.csv](../06/Evidence.csv) records the original scopes and reference types. [Review.csv](Review.csv) adds the new statements, decisions and limits. The five written-only rows remain I-B, II-B, D6, VIII-B and IX-B. Sixteen applications have formal components and five shared items have formal core results. Examples of the boundaries of formal verification follow.

- The seven-state proof checks a particular exact integer representation and the binary independence calculation. Deriving the general positive interpolation and identifying the formal device with the physical protocol use the manuscript.
- The series supplement checks divisibility and sharpness of the cleared integer scalar at any finite truncation with the given coefficient hypotheses. The path count, inverse-limit argument and Fourier identification remain written.
- The language supplement checks polynomial identities and the total count after subset encoding. It does not establish the operational interpretation, real projection inequality, optimum under bounded storage or asymptotic construction.
- No deduction of a physical continuum, empirical theory of natural language or priority of any claim is made. The [review](Round_7.pdf) identifies targets for outside review.

## Reproduction

Use Python 3.10 or later with assertions enabled. From the repository root run the following commands.

```sh
python3 rounds/07/check_review.py
sh verify.sh --external
```

The first run checks the register, executes six standalone suites and prints [the expected output](Checks.txt). The second includes all earlier checks and requires [the pinned Lean setup](../05/README.md#reproduction). [review_proofs.py](review_proofs.py) invokes the earlier build and audit in an empty temporary directory before elaborating the four supplementary modules. It checks the names, axiom dependencies and exact printed statements. With `--external`, the Lean kernel and Nanoda check the two exports separately. The original export has 251 selected roots including generated declarations, with 29,627 declarations in its dependency closure. The new export has 16 named roots and a closure of 5,520 declarations. These closures overlap. A deliberately invalid proof term must fail both checkers in the earlier run.

To build the reviewed book and all nine standalone manuscripts see the [typesetting guide](../06/README.md#reproduction). To rebuild this report with the same fonts, run the following from the repository root.

```sh
mkdir -p build/round07
for pass in 1 2
do
  xelatex -no-shell-escape -halt-on-error -output-directory=build/round07 rounds/07/Round_7.tex
done
```

Round 7 ends after Stage 10. Round 8 at High is reserved for Stage 11, final typesetting, layout and packaging.
