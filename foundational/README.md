# Arithmetic Tensor Fields (Foundational Treatise)

**Author:** Wanhong Huang (`huangwanhong@serendip.ngo`)  
**Date:** December 2026  
**License:** Creative Commons Attribution-NonCommercial 4.0 International (`CC BY-NC 4.0`)  
**Extent:** 161 dense A4 pages (6 parts, 19 sections, 3 appendices, 14 figures, 38 tables, 104 references)  
**Final Sealed PDF:** `Arithmetic Tensor Fields.pdf` (synced byte-identically with `manuscript.pdf`, SHA-256 `72e47baf7b2ab50323d982eaddfb24f3a9f04add2bb7a7aa044b695bcf3f1d8d`)

## Overview

This standalone foundational treatise formally proposes and develops **Arithmetic Tensor Fields** (ATFs) as a compositional dual-place realization theory over localized rings (`Z_(p)` and `Z[S^-1]`), synthesizing and generalizing ten prior published 2026 studies by Wanhong Huang (DOIs `10.17613/xtj60-6np83` through `10.17613/g8s5p-npd88`) into a unified six-part architecture. Every theorem is stated first in general algebraic form (arbitrary prime `p`, local ring `Z_(p)`, finite group `G`, or finite field `F_q`) and instantiated systematically on the canonical benchmark `(G = Z/3Z, z = 1/7, p = 2)`. Public research record and proof archive: `https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields`.

## Verification Artifacts

1. **Lean `4.36.0` Kernel Suite (`formal/lean/Noetarium/Field/ATF/`):**
   - 69 kernel-audited declarations across 4 declaration-bearing modules (`Core.lean`, `Realization.lean`, `Refinement.lean`, `LanguageAndProbes.lean`) + umbrella `ArithmeticTensorFields.lean` (2,940 lines, 149,586 bytes).
   - `0` `sorryAx`, `0` custom axioms (`0` `Lean.ofReduceBool`), `0` build errors, `0` code warnings (9 zero-axiom + 60 standard-axiom proofs).
   - Full certificate stored in `results/lean_audit_certificate.json`.
2. **Exact-Rational Python Verification & Vector Figure Suite (`experiments/verify_atf_all.py`):**
   - Independently verifies all 9 quantitative benchmark blocks using exact arbitrary-precision `int` and `fractions.Fraction` arithmetic (zero hardcoded benchmark numbers).
   - Outputs `results/atf_verified_results.json` and generates all 10 vector PDF figures (`figures/fig_01_*.pdf` .. `figures/fig_10_*.pdf`), complemented by 4 classical monochrome TikZ diagrams (`figures/tikz_01_*.tex` .. `figures/tikz_04_*.tex`).
3. **Deterministic LaTeX Build (`build.sh`):**
   - Compiles via LuaLaTeX + BibTeX (`SOURCE_DATE_EPOCH=1797321600`) to literal `0/0/0/0/0/0` (`errors/overfull hbox/underfull hbox/overfull vbox/underfull vbox/warnings`) and byte-identical PDF convergence.

## Reproduction

```bash
python3 experiments/verify_atf_all.py
bash build.sh
```
