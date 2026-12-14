# Round 4 · Proofs and Lean Implementation

[Read the nine-page report](Round_4.pdf) · [Status of all 26 claims](Status.csv) · [Lean names and source paths](ProofIndex.csv) · [Expected verification output](Checks.txt)

Stages 5–6 formalize the [P00 specification](../02/P00.md) and selected results from the [Round 3 notes](../03/README.md). Earlier reports and registers are historical snapshots. The new results have passed the local kernel checks. Independent review and assessment of priority remain open.

## Scope of the proof run

| Register scope | Rows | Interpretation |
| --- | ---: | --- |
| `core` | 5 | The common mathematical obligations F01–F05 under their stated laws |
| `component` | 16 | Application results with specific Lean statements and further steps to review |
| `written` | 5 | I-B, II-B, D6, VIII-B and IX-B remain written arguments with the evidence recorded in Round 3 |

There are 147 public theorem declarations in 23 new modules. This includes helper lemmas and individual certificate checks. The count does not represent 147 distinct research claims. [Status.csv](Status.csv) points to short references of the form `Module.theorem`. [ProofIndex.csv](ProofIndex.csv) resolves these to fully qualified Lean names. Source paths are relative to the repository root.

## Results worth checking first

- **Repeated observations.** [Dimension](../../lean/advanced/ATFProofs/Dimension.lean) proves the general rational lower bounds for observation and full return. The [finite witnesses](../../lean/ATF/Witness.lean) certify the eight-step examples using rectangular lists of integer numerators. The passage from this concrete format to the general linear-map setting is a mathematical identification for the reviewer. For one observation, two observations and full return the bounds meet witnesses on 5, 7 and 9 states.
- **Arithmetic obstructions.** [Mixed](../../lean/advanced/ATFProofs/Mixed.lean) counts independent binary sums modulo four. [Obstruction](../../lean/advanced/ATFProofs/Obstruction.lean) proves that two readouts at subdivision 156240 preclude every realization on six or fewer centered coordinates over that ring. It includes the family for arbitrary fixed ceilings.
- **Subdivision.** [Covariance](../../lean/advanced/ATFProofs/Covariance.lean) proves the 27-label matrix criterion. [Dyadic](../../lean/advanced/ATFProofs/Dyadic.lean) computes the exact period. [Orders](../../lean/advanced/ATFProofs/Orders.lean) leaves the Wick expansion and normalized graph weights as explicit inputs. [Recovery](../../lean/advanced/ATFProofs/Recovery.lean) also uses the period to establish the calibrated recovery threshold.
- **Language.** [Slices](../../lean/advanced/ATFProofs/Slices.lean) proves a general non-Archimedean lower bound by eliminating one slice at a time. [Grammar](../../lean/advanced/ATFProofs/Grammar.lean) and [Triangle](../../lean/advanced/ATFProofs/Triangle.lean) connect the resulting inequality to count multiplicities and networks with three pairwise indices. The exact energy identity alone does not establish a real-error trade-off.

## Reproduction

Run the following commands from the repository root with assertions enabled. Use Python 3.10 or later and Git. The first command runs the whole project, including the three narrower checks beneath it.

```sh
sh verify.sh
python3 lean/check_proofs.py
python3 rounds/04/check_register.py
python3 rounds/04/check_witnesses.py
```

Lean and Lake 4.36.0 are required. With elan, ensure the pinned version is available when working from the repository root. The pilot, P00, the five shared modules in [lean/ATF](../../lean/ATF) and the finite witnesses use Std. The other modules share a [separate locked mathlib environment](../../lean/advanced/lake-manifest.json) at revision `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. The first run needs network access and several gigabytes of free space for the dependencies. The checker asks the mathlib cache for the transitive imports in use. Later runs can reuse that package cache. Running the earlier Std programs alone remains possible with `sh lean/verify.sh` and `sh lean/verify_p00.sh`.

[check_proofs.py](../../lean/check_proofs.py) compiles the project sources into a fresh temporary directory with `--trust=0 -DwarningAsError=true`. It checks every listed public theorem with `#print axioms`. The only permitted dependencies are `propext`, `Classical.choice` and `Quot.sound`. It checks the rejection of two false claims. The dependency report concerns formal statements and their imported dependencies. The choice of model and translation of an experiment into a theorem still need human review.

[check_witnesses.py](check_witnesses.py) reads the integer certificates, compares them entry by entry with [the horizon construction](../03/reuse/check.py) at `q=101` and [the full cycle](../03/refine/check_refinement.py), then replays three observation times using Python fractions. The Lean witnesses rely on kernel reduction. The rational replay provides a second computation on the same data.

For maintainers, after a reviewed change, regenerate the inventories with `python3 lean/check_proofs.py > rounds/04/Checks.txt` followed by `python3 rounds/04/check_register.py --index > rounds/04/ProofIndex.csv`. Review the diff and rerun the entire suite.

## Report build

Use XeLaTeX with Liberation Serif, Lato, DejaVu Sans Mono and Latin Modern Math. The [source](Round_4.tex) lists the required TeX packages. Compile twice for bookmarks.

```sh
mkdir -p build/round04
for pass in 1 2
do
  xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build/round04 rounds/04/Round_4.tex
done
```

## Stopping point

Round 5 is Stage 7 at Ultra. Begin with the scope of each statement and compare the finite certificates with their mathematical interpretation. Then review unproved directions, the physical and linguistic assumptions and external inputs. Interpretation and manuscript writing follow the audit.
