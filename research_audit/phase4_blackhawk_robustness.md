# Phase 4 — BlackHawk Benchmark Interpolation Robustness Report

**Script**: [audit_bh_interpolation.py](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/lifetime_sensitivity/audit_bh_interpolation.py)  
**Data**: [bh_interpolation_robustness.csv](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/lifetime_sensitivity/bh_interpolation_robustness.csv)

---

## 1. Inventory of Archived BlackHawk Anchors
From `BlackHoleLife_Benchmark/benchmark_snapshot/benchmark_summary.csv` and `README.md` (`metric=0`, $a_*=0$, `primary_only=1`, `grav=0`, `BH_number=1`):
- `1e8 g` (`f_proxy = 14.6727`): **Upper-tail truncated** (`Emax/T_H = 9.4518`).
- `1e11 g` (`f_proxy = 14.6387`): **Upper-tail truncated** (`Emax/T_H = 9.4518`).
- `1e13 g` (`f_proxy = 11.9669`): Complete primary spectrum (`Emax/T_H = 47.26`).
- `5e14 g` (`f_proxy = 6.3748`): Complete primary spectrum (`Emax/T_H = 2362.9`).
- `1e16 g` (`f_proxy = 4.2914`): Complete primary spectrum (`Emax/T_H = 47259`).
- `1e18 g` (`f_proxy = 1.0002459` refined `Emin=1e-8 GeV`; snapshot `Emin=1e-5` gave `0.9988`): Complete massless anchor.
*(No Linux/GCC BlackHawk binary is present on this Windows host, so dense new BlackHawk runs cannot be executed locally.)*

---

## 2. Sensitivity of $M_{*, \mathrm{BH}}$ ($t_{\text{age}} = 13.8\,\mathrm{Gyr}$)

| Anchor Subset | Method | $M_*$ [g] | Shift vs. `all_6` PCHIP | $f_{\mathrm{BH}}(M_*)$ | $\tau(5\times 10^{16}\,\mathrm{g})$ [yr] |
|---|---|---:|---:|---:|---:|
| `all_6` | `pchip_log_log` | `7.6054e14` | `+0.000%` | `6.0229` | `7.7117e15` |
| `all_6` | `linear_log_log` | `7.6080e14` | `+0.035%` | `6.0309` | `8.6734e15` |
| `all_6` | `cubic_log_log` | `7.6063e14` | `+0.012%` | `6.0416` | `7.8650e15` |
| `all_6` | `linear_log_f` | `7.6276e14` | `+0.292%` | `6.0811` | `7.3490e15` |
| `drop_truncated_1e8_1e11` | `pchip_log_log` | `7.6027e14` | `-0.035%` | `6.0232` | `7.7117e15` |
| `drop_1e16` | `pchip_log_log` | `7.5876e14` | `-0.234%` | `5.8826` | `9.9621e15` |
| `drop_1e16` | `linear_log_log` | `7.5586e14` | `-0.614%` | `5.7641` | `1.1018e16` |
| `drop_1e13` | `pchip_log_log` | `7.6075e14` | `+0.028%` | `6.0780` | `7.7116e15` |

---

## 3. Conclusions & Manuscript Recommendation
1. **$M_{*, \mathrm{BH}}$ is numerically robust against interpolation (`< 0.62%` total spread; `< 0.04%` across log-log methods)**: Because $M_* \approx 7.61\times 10^{14}\,\mathrm{g}$ sits immediately above the well-sampled $5\times 10^{14}\,\mathrm{g}$ anchor, dropping the truncated `[1e8, 1e11] g` anchors changes $M_*$ by only `-0.035%`, and switching between PCHIP, cubic, and linear log-log interpolation changes $M_*$ by `< 0.04%`.
2. **Sparse $[10^{16}, 10^{18}]\,\mathrm{g}$ gap**: At $5\times 10^{16}\,\mathrm{g}$, interpolation method choice alone shifts $\tau$ by `+12.5%` (`7.71e15` vs `8.67e15 yr`), and omits the sharp $u, d$ exponential turn-off near $2\text{--}5\times 10^{15}\,\mathrm{g}$.
3. **Recommendation**: **Retain** `BH_pchip` $M_*$ (`7.61e14 g` at `13.8 Gyr`, `7.59e14 g` at `13.7 Gyr`) as an explicitly labeled **interpolated primary-only reference** (not a direct `BlackHawk_tot.x` evolution output), and keep `5e16–1e17 g` `BH_interp` lifetimes excluded from quantitative tables.
4. **Unresolved**: Exact BlackHawk `primary_only=1` $f(M)$ values between $5\times 10^{14}$ and $10^{16}\,\mathrm{g}$ and inside $[10^{16}, 10^{18}]\,\mathrm{g}$ require dense Linux/GCC `BlackHawk` runs if sub-percent precision is desired.
