# Round 2 · P00

[Read the 19-page specification](P00.pdf) · [Edit the mathematical text](P00.md) · [Stage 1 decisions](Architecture.md)

This is the shared working specification for *Arithmetic Tensor Fields and Quantum Spacetime* and the independent language study. All equations are numbered in the PDF and in its source. The term *arithmetic tensor field* has a local definition here.

## Central distinction

A coarse state x is encoded as (x, 0). The fine process flips the second bit. A decoder discards the second bit and returns x. Decoding therefore reproduces the identity, while the full fine state fails to return to its encoding. This distinction is visible in [the formal example](../../lean/P00Tests.lean) and in equation (18).

## Register

| File | Purpose |
| --- | --- |
| [Papers.csv](Papers.csv) | Inputs, observations, comparisons and scope boundaries for I–IX |
| [Notation.csv](Notation.csv) | Symbols, domains and conventions |
| [Dependencies.csv](Dependencies.csv) | Requirements, current proof status and where each result is used |
| [P00.lean](../../lean/P00.lean) | Typed boundaries, finite operations and return predicates |
| [P00Tests.lean](../../lean/P00Tests.lean) | Checked algebra instances and finite witnesses |
| [LeanChecks.txt](LeanChecks.txt) | Lean version, printed dependencies and the rejection of a mismatched interface |
| [check_spec.py](check_spec.py) and [Checks.txt](Checks.txt) | Exact finite calculations, graph checks and expected results |

### Selected proof dependencies

Arrows point from a prerequisite to the statement that needs it. The complete list is in the CSV.

```mermaid
flowchart TD
  A["F01 · Finite enumeration"] --> B["F02 · Composition laws"]
  B --> C["F03 · Coefficient transport"]
  C --> D["F04 · Reduction and division"]
  B --> E["F05 · Full implies decoded return"]
  D --> F["M03 · Refinement problem"]
  E --> F
  C --> G["M09 · Grammar translation"]
  G --> H["X02 · Conditional grammar bound"]
  X["E02 · External estimate"] --> H
  Y["D06 · Network resources"] --> H
```

The F records are general proof obligations. The L records are narrower statements already checked in Lean. The E records are external estimates from the [Round 1 source register](../01/Sources.csv). No general ATG theorem is imported into Lean. The P00 code can express a table with general coefficient operations. The checked law instances use natural numbers, Boolean existence and parity.

## Reproduction

From the repository root, run the following commands with Lean 4.36.0 and Python 3.10 or later.

```sh
sh lean/verify_p00.sh
python3 rounds/02/check_spec.py
```

The Lean script compiles the imported pilot and P00 in a temporary directory, checks the witnesses, and requires a mismatched typed join to fail. The Python script uses the standard library. It checks finite examples and the structure of the dependency register. Its graph check cannot certify the logical sufficiency of a proposed dependency.

For the PDF, install the packages in the root [rendering requirements](../../requirements-render.txt) and use the fonts described in the [repository guide](../../README.md). Then run `python3 rounds/02/render.py`. It reads the mathematical text, notation and the Round 1 bibliography, and writes `build/P00.pdf`.

## Next boundary

Round 3 covers Stages 3–4 at Ultra. The work will compare candidate theorem statements and seek counterexamples. The proof-development, independent audit and writing stages remain separate.
