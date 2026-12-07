# Repository Numerical Validation Report

- **Generated (UTC)**: `2026-12-07T19:39:28Z`
- **Frozen Notebook SHA-256**: `c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e`
- **Summary**: `9 PASS`, `0 FAIL`, `1 NOT TESTED`

| Check | Status | Details |
|---|---|---|
| 1. Frozen baseline notebook SHA-256 | **PASS** | sha256=c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e |
| 2. f_SM(M) ablation & Variant C frozen parity | **PASS** | 6/6 masses checked; max(f_C - f_frozen)=0.000e+00; len=6 |
| 3. Relative sensitivity (A/B/D vs Variant C) | **PASS** | max_recalc_err=2.842e-14 |
| 4. Baseline distinction: Variant D vs C vs BlackHawk (refined & snapshot) | **PASS** | 1e18g: D_vs_C=+96.00%, D_vs_BH_refined(Emin=1e-8)=+95.95%, D_vs_BH_snapshot(Emin=1e-5)=+96.24% |
| 5. Archived BlackHawk benchmark data normalization & channel sum | **PASS** | Archived CSVs (6 masses); max_channel_sum_err=2.220e-16; snapshot ratio_to_f1(1e18g)=0.998780 |
| 6. Channel-wise residuals (Variant B vs BlackHawk) | **PASS** | 1e13 (-13.11%), 5e14 (-9.78%), 1e16 (-27.84%) verified |
| 7. PBH lifetime ratios & percentage shifts | **PASS** | Peak B vs C at 2e15g=-65.59%; tau_C(1e18g)=1.9744e+20 yr; tau_BH(1e18g)=1.7367e+20 yr |
| 8. Critical mass M* (13.7 Gyr & 13.8 Gyr) | **PASS** | 13.8 Gyr (C=5.7220e+14, B=7.3390e+14, BH=7.6054e+14); 13.7 Gyr (C=5.7107e+14, B=7.3224e+14, BH=7.5878e+14) |
| 9. Generated experiment figures presence & non-empty | **PASS** | 8/8 experiment PNGs verified (missing=[]) |
| 10. Live BlackHawk v3.0 C binary execution | **NOT TESTED** | External Linux/GCC BlackHawk v3.0 binaries are not bundled in this repository; verified against archived benchmark CSVs. |
