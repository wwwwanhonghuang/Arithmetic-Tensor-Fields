# Arithmetic Tensor Fields and Quantum Spacetime

*Physical Realizability, Refinement, and Reconstruction*

The [initial research note](preliminary/Arithmetic_Tensor_Fields_Research_Note.pdf) explores a finite gauge model and motivates a longer programme. Its preliminary roadmap is preserved as a historical record.

The history through Round 1 was assembled retrospectively from the completed project materials. Commits mark research milestones. They do not reproduce every editing step or establish priority.

**Round 3.** [Theorem Candidates and Counterexamples](rounds/03/Round_3.pdf) collects the nine technical notes. The [claim register and checks](rounds/03/README.md) distinguish finite evidence, general arguments and external inputs. The new claims await formal proof.

**Common specification.** [P00 · Common Foundations, Model Assumptions and Proof Dependencies](rounds/02/P00.pdf) defines the finite framework shared by Papers I–IX. [Source and verification guide](rounds/02/README.md).

The [Lean pilot](lean/README.md) checks the integer formulas and parity of the three-arm model. Run `sh lean/verify.sh` with Lean and Lake 4.36.0 to check the proof and the deliberately false control.

## Milestones

| Milestone | Contents | Checkpoint name |
| --- | --- | --- |
| Preliminary note | Research note with 22 references and finite calculations | Preliminary |
| [Lean pilot](lean/README.md) | Three-state kernel and arbitrary arm lengths | `lean-pilot` |
| [Round 1](rounds/01/README.md) | Literature review, 72 sources, finite checks and next steps | `round-01` |
| [Round 2](rounds/02/README.md) | Stages 1–2, notation, dependencies and Lean interface | `round-02` |
| [Round 3](rounds/03/README.md) | Stages 3–4, theorem candidates, counterexamples and competing approaches | `round-03` |

Checkpoint names denote local annotated tags. The repository history preserves each milestone independently of remote tag availability.

The [round schedule](rounds/01/Rounds.csv) records the intended effort changes. Rounds 1–3 are complete. Next is Round 4, Stages 5–6 at Max for proofs and Lean implementation. The user changes the effort setting at each boundary.

## Reproduction

From the repository root, run `sh verify.sh` with Python 3.10 or later, Lean 4.36.0 and its bundled Lake available. The Python suites use the standard library. The Lean project uses Std.

The PDFs are included. For the Round 3 report follow the [build guide](rounds/03/README.md#reproduction). To regenerate the earlier reports and bibliographies in the ignored `build/` directory, use a Python environment with the packages in `requirements-render.txt`. The renderers look under `/usr/share/fonts/truetype` for Liberation Serif, Lato and DejaVu Sans. Set `ATF_FONT_DIR` to a different font tree if needed.

```sh
python3 preliminary/refs.py
python3 preliminary/note.py
python3 rounds/01/bibliography.py
python3 rounds/01/review.py
python3 rounds/02/render.py
```

## Continuing the history

Each round should record its sources, decisions, checks, unresolved questions and next stopping point. Add a new annotated tag after verification. Keep the previous tags fixed. A local tag records a checkpoint. A separate remote check confirms a successful push.
