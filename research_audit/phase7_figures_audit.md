# Phase 7 — Scientific Figures Audit & Improvement Report

**Generator Script**: [generate_improved_figures.py](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/improved_figures/generate_improved_figures.py)  
**Improved Figures (Experimental Directory)**:
- [fig_lifetime_sensitivity_v2.png](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/improved_figures/fig_lifetime_sensitivity_v2.png)
- [fig_m_star_comparison.png](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/improved_figures/fig_m_star_comparison.png)

---

## 1. Audit of Existing 6 Figures (`manuscript/figs/`)

| Figure | Scientific Role | Assessment | Recommendation |
|---|---|---|---|
| `fig1_convention_sensitivity.png` | $f_{\mathrm{SM}}(M)$ for Variants C, A, B, D | **Strong**: Clear log-log/semilogx curves, units, distinct line styles | **Keep** |
| `fig2_relative_sensitivity.png` | Relative shift $(\Delta f / f_C)$ vs. $M$ | **Partially redundant** with `fig1` + Table 1, though visually highlights the `5e14–1e16 g` peak | **Keep or move to Appendix** |
| `fig3_blackhawk_comparison.png` | Variants C, B, D vs. BlackHawk `f-proxy` | **Strong**: Clearly marks `1e8/1e11 g` truncation and `1e18 g` Variant D divergence | **Keep** |
| `fig4_gluon_power_fractions.png` | BlackHawk gluon power fraction (4 points) | **Weakest**: Only 4 data points (`1e18 g` is `0.0`), already stated in text/Table 2 | **Candidate for removal/consolidation** |
| `fig_channel_resolved_comparison.png` | Sector decomposition (`1e13, 5e14, 1e16 g`) | **Strong**: Directly visualizes quark/lepton deficits & gluon offset | **Keep** |
| `fig_lifetime_sensitivity.png` | $\tau(M_0)$ and $(\tau - \tau_C)/\tau_C$ | **Needs visual clarification**: `BH_interp` curve crosses sparse $[10^{16}, 10^{18}]\,\mathrm{g}$ gap without masking/shading | **Replace with `v2` in Phase 8–9** |

---

## 2. New / Improved Experimental Figures (`experiments/improved_figures/`)
1. **`fig_lifetime_sensitivity_v2.png`**: Uses colorblind-safe Okabe-Ito palette, masks `BH_interp` inside the sparse $[10^{16}, 10^{18}]\,\mathrm{g}$ gap with a shaded `"Sparse BlackHawk anchor gap"` band, and annotates the `-65.59%` peak at $M_0 = 2\times 10^{15}\,\mathrm{g}$.
2. **`fig_m_star_comparison.png`**: Horizontal bar comparison of $M_*$ at `13.7` and `13.8 Gyr` across Variants C, A, B, `BH_pchip` (labeled `interp. primary`), and Variant D (labeled `diagnostic`), with the Carr et al. (2010) `~5e14 g` reference line.

*(All original figures in `manuscript/figs/` and `experiments/` remain untouched.)*
