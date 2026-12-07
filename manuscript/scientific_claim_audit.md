# Scientific Claim Audit

**Audit Date**: 2026-11-27  
**Manuscript**: `manuscript/main.tex`

| Claim / Topic | Verification Status | Source / Evidence | Manuscript Treatment |
|---|---|---|---|
| **200 MeV QCD floor origin** | **Verified implementation choice** | `black_hole_life_updated.ipynb` Cell 2 (`LAMBDA_QCD_EV = 200e6`); Page (1976) does not define this floor | Explicitly stated as an implementation choice of the approximate threshold proxy motivated by MacGibbon (1991) / Carr et al. (2010), not Page (1976). |
| **0.142 vs. 0.147 spin-1/2 weights** | **Verified** | Carr et al. (2010) (`0.142` charged, `0.147` neutral) | Explicitly contextualized in Section 2.2. |
| **15.316 vs. 15.35 asymptote** | **Quantified (`0.22%`)** | `research_audit/normalization_audit.md` | Noted as within `0.22%` of Carr et al. (2010). |
| **Graviton inclusion in `5.34e25`** | **Unresolved** | BlackHawk `grav=0` gives `1.00025` for $\gamma+3\nu$ | Marked explicitly as unresolved in Section 2.2 and Section 7. |
| **BlackHawk `1e8`, `1e11 g` truncation** | **Verified** | `benchmark_summary.csv` (`Emax/T_H = 9.4518`) | Footnoted in Table 1 and documented in Section 3. |
| **BlackHawk `1e18 g` cutoff** | **Verified** | `BlackHoleLife_Benchmark/README.md` (`Emin=1e-8` vs `1e-5 GeV`) | Distinguished clearly in Section 3 and Table 1 footnote. |
| **Variant D interpretation** | **Verified diagnostic** | `experiments/publication_evidence/` (`+96.24%` at `1e18 g`) | Explicitly framed as unphysical at low $T_H$ and diagnostic only. |
| **Channel-resolved residuals (`10–28%`)** | **Diagnostic, not causal** | `experiments/channel_resolved_analysis/channel_resolved.csv` | Reported by sector/channel; explicitly states spin-weight vs. greybody-shape separation remains unresolved. |
| **Lifetime sensitivity (`-65.59%` at `2e15 g`)** | **Verified** | `experiments/lifetime_sensitivity/lifetime_comparison.csv` | Explicitly framed as emission-prescription sensitivity, not physical lifetime uncertainty; `BH_interp` sparsity caveat noted. |
| **Numerical validation (`14/14 PASS`)** | **Verified** | `research_audit/validation_report.md` | Summarized in Appendix A with exact SHA-256 and `DOP853` vs. `quad` tolerance (`1.03e-12`). |
