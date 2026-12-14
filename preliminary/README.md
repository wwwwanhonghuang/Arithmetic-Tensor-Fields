# Arithmetic Tensor Geometry in Field Theory

Companion material for the research note of 14 December 2026.

## Contents

- `arithmetic_tensor_fields.bib` gives 22 citation records in the order of page 7. The entries refer to the preprint versions, including preliminary work. The source links are identical to those embedded in the PDF.
- `verify_example.py` performs exact calculations with rational numbers and finite fields using Python 3.9 or later and the standard library.
- `checks.txt` is the expected console output. Floating-point formatting is used only for the displayed decimals.

## Reproduction

Run `python3 verify_example.py` from this folder. Keep Python assertions enabled. A typical run takes less than a few seconds.

For 120 reproducible one-vertex examples the test uses a bouquet of oriented loops with face attaching words and marked cycle words specified by their winding numbers modulo three. The marked cycles can overlap. They serve as probes and need not be actual disjoint boundary components. The code enumerates edge fields, evaluates the face-weight product, sums it at each set of marked holonomies and checks the support before and after normalization. For 408 nontrivial cuts it computes a matrix rank over the two-element field and compares it with the code projection formula. These are small examples and do not sample the range of arbitrary cell complexes.

For three arms of lengths 1, 2, 3, 4, 8, 16 and 32 the test multiplies the transfer matrices and verifies the kernel formula, parity support, agreement probability, single-copy squared Frobenius norm and cancellation under nine boundary shifts. For even lengths it also checks the power of two that divides the numerator of an off-diagonal transfer entry. Tensor-product multiplicativity gives the many-copy formula in the note.

The test does not verify the external theorem in the OpenAI preprint, establish priority for the examples, or establish quantum or gravitational dynamics. The multi-network assertion is conditional on that theorem. The elementary one-network rank bound and finite gauge calculation are separate.
