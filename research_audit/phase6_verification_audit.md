# Phase 6 — Numerical Verification, Consistency, and Reproducibility Audit

**Script**: [phase6_independent_verification.py](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/phase6_independent_verification.py)  
**Outputs**: [provenance_manifest.csv](file:///C:/Users/Naidu/Downloads/blackholelifenewup/research_audit/provenance_manifest.csv), [phase6_independent_crosscheck.csv](file:///C:/Users/Naidu/Downloads/blackholelifenewup/research_audit/phase6_independent_crosscheck.csv)

---

## 1. Transparent Validation Count Inventory (No Inflated Counting)
Previously reported suites overlap in some baseline checks (e.g. notebook SHA-256). Without double-counting:
- **Frozen Engine Suites**: Phase 1 (`7/7` physics/ODE/equilibrium checks) + Phase 2 (`8/8` SM/benchmark/lifetime checks) = **`15` distinct frozen-notebook checks** (`15/15 PASS`).
- **Publication Evidence Package (`experiments/publication_evidence/`)**: `9/9 PASS` (re-checks SHA-256 + 4 ablation parity/reproducibility + 2 verbatim BlackHawk transfers + 2 file/hash checks).
- **Channel-Resolved Analysis (`experiments/channel_resolved_analysis/`)**: `5/5 PASS` (SHA-256, fraction sum `1.0`, $\gamma+\nu = 1.00025$, Variant B parity, total sum parity).
- **Lifetime Sensitivity (`experiments/lifetime_sensitivity/validation_log.txt`)**: `4/5 PASS` (`Check 2` flagged `2.619e-7` diff at $10^{17}\,\mathrm{g}$ vs. frozen breakpoint-free `quad` — resolved in Appendix A).
- **$M_*$ Root-Finding (`m_star_validation.txt`)**: `5/5 PASS` (SHA-256, parity `2.79e-13`, monotonicity, Brent `quad` `2.64e-14`, `DOP853` ODE `1.18e-10`).
- **Master Validation (`run_full_validation.py`)**: `14/14 PASS` (consolidates frozen suites + unit/boundary/input/terminal/normalization checks).

---

## 2. Independent Gauss-Legendre Cross-Check (`ln M` vs. `quad(u=M^3)`)
Using composite 96-point Gauss-Legendre quadrature in $x = \ln M$ (independent of `scipy.integrate.quad` and `DOP853`):
- $\tau(5\times 10^{14}\,\mathrm{g})$: `rel_diff = 2.057e-13` (C), `2.968e-13` (B)
- $\tau(10^{16}\,\mathrm{g})$: `rel_diff = 1.621e-14` (C), `1.204e-13` (B)
- $\tau(10^{18}\,\mathrm{g})$: `rel_diff = 5.965e-14` (C), `6.088e-14` (B)
- $M_*(13.8\,\mathrm{Gyr})$: `rel_diff = 2.863e-12` (C: `5.721966e14 g`), `4.183e-12` (B: `7.338960e14 g`)

---

## 3. Verification vs. Physical Validation Classification
| Category | What Is Established | Evidence |
|---|---|---|
| **Computational Verification** | Equations for $T_H$, $f_{\mathrm{SM}}$, $\tau(M_0)$, $M_*$ solved to $\lesssim 10^{-12}$ | `DOP853` vs `quad` (`1.03e-12`), Gauss-Legendre `ln M` (`<= 4.18e-12`), `14/14 PASS` |
| **Numerical Robustness** | Tolerance (`1.09e-13`), $M_{\min}$ (`0.0`), $M_*$ interpolation spread (`< 0.62%`) | `lifetime_convergence.csv`, `bh_interpolation_robustness.csv` |
| **Benchmark Comparison** | Massless $\gamma+3\nu$ (`grav=0`) agrees with BlackHawk to `+0.0246%`; massive sectors show `-9.8%` to `-27.8%` residuals | `normalization_audit.csv`, `channel_resolved_summary.csv` |
| **Physical Validation** | **NOT established** for intermediate QCD confinement/pion emission or secondary spectra | Exponential proxy omits dynamical confinement & Teukolsky $\Gamma_s(E,M)$ integration |
| **Unresolved Assumptions** | Share of `-9.8%` to `-27.8%` residual from `0.142` vs `~0.1466` vs. threshold shape; missing `life_evolutions.txt` | `channel_audit_report.md`, Phase 3 audit |

---

## 4. Issues Summary
- **Critical**: None in the frozen Python calculations.
- **Major**: (1) `life_evolutions.txt` and raw `verify_inst_1e18g_lowEmin` spectra not archived locally; (2) sparse BlackHawk sampling in $[10^{16}, 10^{18}]\,\mathrm{g}$.
- **Minor**: `2.619e-7` difference at $10^{17}\,\mathrm{g}$ in frozen breakpoint-free `quad` (already documented).
