# Phase 3 — Critical Evaporation Mass ($M_*$) Calculation Report

**Script**: [compute_m_star.py](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/lifetime_sensitivity/compute_m_star.py)  
**Outputs**: [m_star_results.csv](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/lifetime_sensitivity/m_star_results.csv), [m_star_validation.txt](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/lifetime_sensitivity/m_star_validation.txt)

---

## 1. Numerical Verification (`5 / 5 PASS`)
- **Frozen Notebook SHA-256**: `c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e` (unchanged).
- **Parity with `lifetime_comparison.csv` at $5\times 10^{14}\,\mathrm{g}$**: `max_rel = 2.794e-13`.
- **Monotonicity**: $\tau(M_0)$ is strictly increasing across $[4\times 10^{14}, 1.5\times 10^{15}]\,\mathrm{g}$ for all six curves (`monotonic = True`).
- **Brent Root Residuals (`xtol=1e-15, rtol=1e-14` in $\ln M$)**:
  - Independent `quad` (`epsrel=1e-12`): `max_rel = 2.635e-14`.
  - Independent `DOP853` ODE (`rtol=1e-11`): `max_rel = 1.176e-10` (all Variants C, A, B, D $\le 1.34\times 10^{-12}$).

---

## 2. Critical Evaporation Mass $M_*$ Results

| $t_{\text{age}}$ [Gyr] | Prescription | $M_*$ [g] | $M_* / (5\times 10^{14}\,\mathrm{g})$ | $f_{\mathrm{SM}}(M_*)$ | $\Delta M_* / M_{*,C}$ | $\tau_{\mathrm{quad}}$ [Gyr] | Rel. Residual (`quad` / `ODE`) |
|---:|---|---:|---:|---:|---:|---:|---|
| `13.7` | **Variant C** (QCD floor) | `5.7107e14` | `1.142` | `2.1922` | `0.00%` | `13.700000` | `1.78e-15` / `1.01e-12` |
| `13.7` | **Variant A** (Bare $u,d$) | `7.1701e14` | `1.434` | `5.0227` | **`+25.56%`** | `13.700000` | `2.64e-14` / `1.17e-12` |
| `13.7` | **Variant B** (Bare 6q) | `7.3224e14` | `1.464` | `5.2934` | **`+28.22%`** | `13.700000` | `9.62e-15` / `1.34e-12` |
| `13.7` | **Variant D** *(diagnostic)* | `7.6357e14` | `1.527` | `6.1322` | `+33.71%` | `13.700000` | `2.67e-15` / `1.09e-12` |
| `13.7` | **`BH_pchip`** (BlackHawk) | `7.5878e14` | `1.518` | `6.0247` | **`+32.87%`** | `13.700000` | `4.00e-15` / `2.38e-12` |
| `13.8` | **Variant C** (QCD floor) | `5.7220e14` | `1.144` | `2.1895` | `0.00%` | `13.800000` | `4.41e-16` / `1.01e-12` |
| `13.8` | **Variant A** (Bare $u,d$) | `7.1865e14` | `1.437` | `5.0210` | **`+25.60%`** | `13.800000` | `2.53e-14` / `1.06e-12` |
| `13.8` | **Variant B** (Bare 6q) | `7.3390e14` | `1.468` | `5.2909` | **`+28.26%`** | `13.800000` | `6.47e-15` / `1.08e-12` |
| `13.8` | **Variant D** *(diagnostic)* | `7.6533e14` | `1.531` | `6.1301` | `+33.75%` | `13.800000` | `2.06e-15` / `1.10e-12` |
| `13.8` | **`BH_pchip`** (BlackHawk) | `7.6054e14` | `1.521` | `6.0229` | **`+32.92%`** | `13.800000` | `3.67e-15` / `1.18e-10` |

---

## 3. BlackHawk Interpolation Anomaly Investigation at $M_*$
- In Phase 1, `BH_pchip` exhibited a `+92%–103%` distortion at $5\times 10^{16}\text{–}10^{17}\,\mathrm{g}$ because PCHIP skips the $u,d$ exponential turn-off inside the sparse $[10^{16}, 10^{18}]\,\mathrm{g}$ gap.
- **Does that anomaly corrupt $M_*$?** Because $M_* \approx 7.60\times 10^{14}\,\mathrm{g}$ lies just above the densely anchored $5\times 10^{14}\,\mathrm{g}$ benchmark ($5\times 10^{14} \to 10^{16}\,\mathrm{g}$), $\tau(M_*)$ is dominated by $[5\times 10^{14}, 7.6\times 10^{14}]\,\mathrm{g}$ and never enters $[10^{16}, 10^{18}]\,\mathrm{g}$.
- Comparing `BH_pchip` (`7.6054e14 g`) vs. `BH_linear` (`7.6080e14 g`) at `13.8 Gyr` gives only **`0.035%`** interpolation-method sensitivity. Nevertheless, because `BH_interp` still interpolates across `[5e14, 1e16]` g, `BH_pchip` $M_*$ is reported as an **interpolated primary-only reference**, not an exact BlackHawk evolution run.

---

## 4. Recommendation for Manuscript Integration (Not Yet Applied)
1. **Add a concise $M_*$ subsection/paragraph in Section 6** (`Integrated Lifetime Sensitivity`) reporting $M_*$ at `13.8 Gyr` (`13.7 Gyr` in prose/table): Variant C (`5.72e14 g`) vs. Variant B (`7.34e14 g`, `+28.26%`) and `BH_pchip` (`7.61e14 g`, `+32.92%`), explicitly noting that Variant D (`7.65e14 g`) is diagnostic only.
2. **Connect to Carr et al. (2010) in Discussion**: Explain that Variant C's `5.72e14 g` (`f_* = 2.19`) is close to Carr et al.'s `~5e14 g` (`f_* ~ 1.9`) because both suppress light quarks below $\sim 100\text{–}200\,\mathrm{MeV}$, whereas bare-quark primary prescriptions shift $M_*$ upward by `~28%–33%`. Explicitly state that these are **prescription-dependent model quantities**, not direct shifts in physical observational PBH constraints (which also depend on secondary hadronized spectra and cosmological mass functions).
