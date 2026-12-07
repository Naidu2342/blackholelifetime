# BlackHoleLife — QCD/Gluon Ablation Publication Evidence Package

This directory contains the reproducible figures, full-precision data tables, provenance records, and validation checks for the **BlackHoleLife** quark-mass and gluon-threshold sensitivity study (`v0.2-research-freeze`).

## Contents
- **Data Tables (full floating-point precision)**:
  - `ablation_results.csv` — Six-mass (`1e8` to `1e18 g`) `T_H`, `kT_MeV`, and `f_SM` for Variants C, A, B, and D.
  - `relative_sensitivity.csv` — Absolute and percentage deviations of Variants A, B, and D relative to frozen default C, plus `D - B`.
  - `blackhawk_comparison.csv` — Variants B and D vs. historical BlackHawk v3.0 `f-proxy` at `1e13`, `5e14`, `1e16`, and `1e18 g`.
  - `gluon_fraction.csv` — Verbatim historical BlackHawk gluon power (`P_GeV_s`) and fraction from `channel_power_fractions.csv`.
  - `summary_metrics.csv` — Key derived summary metrics.
- **Figures (`300 DPI` PNG)**:
  - `fig1_convention_sensitivity.png` — $f_{\mathrm{SM}}(M)$ for Variants C, A, B, and D.
  - `fig2_relative_sensitivity.png` — Percentage deviation of A, B, and D from C.
  - `fig3_blackhawk_comparison.png` — Variants B and D vs. historical BlackHawk `f-proxy`.
  - `fig4_gluon_power_fractions.png` — Historical BlackHawk gluon power fraction (linear scale).
- **Documentation & Verification**:
  - `provenance.md`, `validation_report.txt`, `figure_captions.md`.

## Regeneration
From the repository root:
```powershell
python experiments/generate_publication_evidence.py
```

## Scope & Explicit Limitations
- `f_SM(M)` in BlackHoleLife is an **exponential Boltzmann threshold proxy**, not a full Teukolsky greybody integration.
- Historical BlackHawk values in `blackhawk_comparison.csv` and `gluon_fraction.csv` are archived benchmark outputs from Kali Linux (`primary_only = 1, grav = 0`), not newly executed matched runs.
- **Variant D** (massless gluons) is an experimental diagnostic ablation that produces an unphysical `+96.00%` excess at $10^{18}\text{ g}$ (`1.9600` vs. `1.0000`) and is **not** a physical replacement for the frozen default **Variant C**.
