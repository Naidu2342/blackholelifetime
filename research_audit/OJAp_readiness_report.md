# OJAp Pre-Submission Readiness Report

**Assessment Date**: 2026-11-27  
**Manuscript**: *Convention Sensitivity of Standard Model Hawking-Emission Prescriptions in Primordial Black Hole Evaporation* (`manuscript/main.tex`)  
**Classification**: **`Requires substantive work`** (prior to final OJAp submission)

---

## 1. Checklist Audit

| Criterion | Status | Notes |
|---|---|---|
| **LaTeX Source & Bibliography** | **Present (Newly Drafted)** | `manuscript/main.tex` and `manuscript/references.bib` created from verified project handnotes and experiments; no pre-existing `.tex` file was in the workspace. |
| **LaTeX / PDF Compilation** | **Not Executed** | `pdflatex`, `xelatex`, `lualatex`, and `bibtex` are not installed on this Windows host. Requires compilation on TeX Live / Overleaf to verify layout, floats, and cross-references. |
| **Figure Inclusion** | **Verified on Disk** | All 4 referenced figures exist in `manuscript/figures/` (plus `fig2_relative_sensitivity.png` available). |
| **Equations, Units & Notation** | **Consistent** | Consistent SI/CGS mass labeling, $u=M^3$ formulation, and $f_{\mathrm{SM}}$ definitions. |
| **References & DOIs** | **Verified** | All 8 entries in `references.bib` verified against primary sources; no fabricated DOIs or repository URLs. |
| **Scientific Claims vs. Data** | **Verified** | Overbroad novelty claims removed; Variant D explicitly flagged as unphysical at low $T_H$; `1e8/1e11 g` truncation and `1e18 g` cutoff documented. |
| **Numerical Validation** | **14 / 14 PASS** | Verified in `research_audit/validation_report.md`. |

---

## 2. Reasons for Classification (`Requires substantive work`)
1. **External TeX Compilation Required**: `manuscript/main.tex` must be compiled with `pdflatex` + `bibtex` (or OJAp's `ojap` / `revtex4-2` class template) to confirm zero LaTeX warnings, page budget, and figure placement.
2. **Causal Decomposition of Remaining `10%–28%` Residual**: The channel-resolved audit identifies quark/lepton deficits and gluon overprediction at `5e14 g`, but separating spin-weight normalization (`0.142` vs `~0.1466`) from near-threshold greybody spectral shapes requires integrating BlackHawk's tabulated $\Gamma_s(E, M)$ directly.
3. **Author Review & OJAp Class Formatting**: Since `main.tex` was newly structured from the research handnotes, the author should review prose, expand the Discussion if desired, and switch `\documentclass` to the official OJAp template (`revtex4-2` or `aastex631` per OJAp author guidelines).
