# PBH Lifetime Sensitivity Experiment Report

**Experiment Script**: [run_lifetime_sensitivity.py](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/lifetime_sensitivity/run_lifetime_sensitivity.py)  
**Data Outputs**: [lifetime_comparison.csv](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/lifetime_sensitivity/lifetime_comparison.csv), [lifetime_convergence.csv](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/lifetime_sensitivity/lifetime_convergence.csv)  
**Figure**: [fig_lifetime_sensitivity.png](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/lifetime_sensitivity/fig_lifetime_sensitivity.png)

---

## 1. Distinction of Quantities
- **Instantaneous Mass-Loss Factor ($f_{\text{SM}}(M)$)**: Dimensionless enhancement of $|dM/dt|$ relative to $C_{\text{SM},0}/M^2$ at a single mass $M$.
- **Integrated PBH Lifetime ($\tau(M_0)$)**: Total evaporation time $\tau(M_0) = \int_{M_{\min}^3}^{M_0^3} \frac{du}{3 C_{\text{SM},0} f_{\text{SM}}(u^{1/3})}$ from initial mass $M_0$ down to $M_{\min} = \min(M_{\text{Planck}}, 10^{-6} M_0)$.
- **BlackHawk-Interpolated Reference (`BH_interp`)**: Piecewise PCHIP interpolation in $(\log_{10} M_g, \log_{10} f_{\text{proxy}})$ across the 6 benchmark anchors (`1e8, 1e11, 1e13, 5e14, 1e16, 1e18 g`, using the refined `Emin=1e-8 GeV` anchor at `1e18 g`). *Caveat*: `1e8 g` and `1e11 g` are $E_{\max}/T_H = 9.45$ truncated, and the sparse `1e16–1e18 g` interval omits the $u, d$ exponential turn-off near `2–5e15 g`, so `BH_interp` is indicative only near the sampled anchors.

---

## 2. Quantitative Lifetime Results (Selected Initial Masses)

| $M_0$ [g] | $\tau_C$ [yr] (QCD floor) | $\tau_A$ [yr] (Bare $u,d$) | $\tau_B$ [yr] (Bare 6q) | $\Delta \tau_{B-C}/\tau_C$ | $\Delta \tau_{D-C}/\tau_C$ (Exp.) | $\tau_{\text{BH\_interp}}$ [yr] |
|---:|---:|---:|---:|---:|---:|---:|
| `1e8` | `1.292e-11` | `1.292e-11` | `1.292e-11` | `-0.000%` | `-0.000%` | `1.348e-11` |
| `1e11` | `1.357e-02` | `1.357e-02` | `1.357e-02` | `-0.010%` | `-0.012%` | `1.351e-02` |
| `1e13` | `1.866e+04` | `1.846e+04` | `1.840e+04` | `-1.391%` | `-1.611%` | `1.616e+04` |
| `1e14` | `2.993e+07` | `2.594e+07` | `2.512e+07` | `-16.070%` | `-18.302%` | `2.196e+07` |
| `5e14` | `8.395e+09` | `4.337e+09` | `4.026e+09` | **`-52.035%`** | `-56.822%` | `3.682e+09` |
| `1e15` | `1.020e+11` | `3.924e+10` | `3.724e+10` | **`-63.506%`** | `-68.647%` | `3.256e+10` |
| `2e15` | `9.766e+11` | `3.417e+11` | `3.360e+11` | **`-65.592%`** | `-71.352%` | `2.835e+11` |
| `1e16` | `1.302e+14` | `5.768e+13` | `5.767e+13` | **`-55.693%`** | `-65.424%` | `4.373e+13` |
| `1e17` | `1.602e+17` | `1.529e+17` | `1.529e+17` | `-4.588%` | `-45.393%` | `7.518e+16` |
| `1e18` | `1.974e+20` | `1.974e+20` | `1.974e+20` | `-0.004%` | `-48.936%` | `1.737e+20` |

---

## 3. Key Findings
1. **Substantial Lifetime Propagation in the Cosmological Window ($M_0 \sim 5\times 10^{14}\text{–}10^{16}\text{ g}$)**:
   Because $\tau \propto \int M^2 / f_{\text{SM}}(M)\,dM$, instantaneous rate differences in the $5\times 10^{14}\text{–}10^{16}\text{ g}$ band do **not** wash out: replacing the $200\text{ MeV}$ QCD floor (**Variant C**) with bare current-quark masses (**Variant B**) reduces $\tau(M_0)$ by **`52.03%`** at $5\times 10^{14}\text{ g}$ (`8.395 Gyr` $\to$ `4.026 Gyr`) and peaks at **`-65.59%`** at $2\times 10^{15}\text{ g}$.
2. **Asymptotic Convergence Above $10^{17}\text{ g}$ and Below $10^{12}\text{ g}$**:
   For $M_0 \ge 10^{18}\text{ g}$, the $M^3$ weighting is dominated by the massless photon+neutrino regime, so Variants A, B, and C agree within `0.004%`. Variant D diverges unphysically (`-48.94%`) because of its spurious massless gluon term.
3. **Numerical Convergence & Diagnostic Note**:
   - Breakpoint-guided `quad` (`epsrel=1e-12`) agrees with `DOP853` ODE integration (`rtol=1e-11`) to `max_rel = 1.029e-12`, with tolerance convergence `1.089e-13` and `M_min` insensitivity `0.000e+00`.
   - At $M_0 = 10^{17}\text{ g}$ (`1e14 kg`), the frozen notebook's `corrected_lifetime_years` (which calls `quad` without `points=...`) emits a minor `IntegrationWarning` and differs by `2.619e-07` relative to breakpoint-guided quadrature.
