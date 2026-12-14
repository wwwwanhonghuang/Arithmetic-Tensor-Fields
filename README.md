# Arithmetic Tensor Fields and Quantum Spacetime

*Physical Realizability, Refinement, and Reconstruction*

The [initial research note](preliminary/Arithmetic_Tensor_Fields_Research_Note.pdf) explores a finite gauge model and motivates a longer programme. Its preliminary roadmap is preserved as a historical record.

The history through Round 1 was assembled retrospectively from the completed project materials. Commits mark research milestones. They do not reproduce every editing step or establish priority.

The [Lean pilot](lean/README.md) checks the integer formulas and parity of the three-arm model. Run `sh lean/verify.sh` with Lean and Lake 4.36.0 to check the proof and the deliberately false control.

## Milestones

| Milestone | Contents | Git tag |
| --- | --- | --- |
| Preliminary note | Research note with 22 references and finite calculations | Initial commit |
| [Lean pilot](lean/README.md) | Three-state kernel and arbitrary arm lengths | `lean-pilot` |
| [Round 1](rounds/01/README.md) | Literature review, 72 sources, finite checks and next steps | `round-01` |

The [round schedule](rounds/01/Rounds.csv) records the intended effort changes. The next step is Round 2, Stages 1–2. The user changes the effort setting at each boundary.

## Reproduction

From the repository root, run `sh verify.sh` with Python 3.10 or later, Lean 4.36.0 and its bundled Lake available. Both Python suites use the standard library. The Lean project uses Std.

The PDFs are included. To regenerate the reports and bibliographies in the ignored `build/` directory, use a Python environment with the packages in `requirements-render.txt`. The renderers look under `/usr/share/fonts/truetype` for Liberation Serif, Lato and DejaVu Sans. Set `ATF_FONT_DIR` to a different font tree if needed.

```sh
python3 preliminary/refs.py
python3 preliminary/note.py
python3 rounds/01/bibliography.py
python3 rounds/01/review.py
```

## Continuing the history

Each round should record its sources, decisions, checks, unresolved questions and next stopping point. Add a new annotated tag after verification. Keep the previous tags fixed. A local tag records a checkpoint. A separate remote check confirms a successful push.
