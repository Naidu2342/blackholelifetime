# Methodology Summary

This document summarizes the numerical and physical conventions used in:

> **Convention Sensitivity of Standard Model Hawking-Emission Prescriptions in Primordial Black Hole Evaporation**  
> Lakshmi Narayana Naidu Rapeta

## 1. Frozen Baseline Engine

- **Source**: `black_hole_life_updated.ipynb` (`v0.2-research-freeze`)
- **SHA-256**: `c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e`
- **Black-Hole Model**: Spinless Schwarzschild primordial black holes ($a_* = 0$, $Q = 0$, zero accretion).
- **Hawking Temperature**:
  $$T_H = \frac{\hbar c^3}{8 \pi G k_B M}$$
- **Effective Emission Function $f_{\mathrm{SM}}(M)$**:
  Semi-analytic Page-weighted sum over Standard Model particle species using an exponential Boltzmann/greybody threshold suppression factor $\exp\!\left(-m_i c^2 / (\beta_s k_B T_H)\right)$ for massive channels, normalized to the massless photon + 3-neutrino baseline ($f \to 1$ as $T_H \to 0$).

## 2. Prescription Variants Studied

All four variants are evaluated with the same semi-analytic exponential threshold structure; only the quark/gluon mass-threshold convention varies:

| Variant | Quark Mass Convention | Gluon Threshold Convention | Purpose |
|---|---|---|---|
| **Variant C** (Default) | $\max(m_q, 200\text{ MeV})$ | $200\text{ MeV}$ | Frozen baseline (`macgibbon_sm`) |
| **Variant A** | Bare PDG $u, d$ ($2.2, 4.7\text{ MeV}$); $\max(m_q, 200\text{ MeV})$ for $s,c,b,t$ | $200\text{ MeV}$ | Isolates light-quark threshold effect |
| **Variant B** | Bare PDG $m_q$ for all 6 quarks ($u,d,s,c,b,t$) | $200\text{ MeV}$ | Matches BlackHawk bare-quark thresholds |
| **Variant D** (Diagnostic) | Bare PDG $m_q$ for all 6 quarks | $0\text{ MeV}$ (massless gluons) | Diagnostic bound; yields $f \to 1.96$ as $T_H \to 0$ |

## 3. External BlackHawk v3.0 Reference

- **External Code**: BlackHawk v3.0 (Arbey & Auffinger), compiled and run externally on Linux x86\_64 (GCC 14.2.0) with `metric = 0`, `a_* = 0`, `primary_only = 1`, `grav = 0`.
- **Dimensionless Proxy Conversion**:
  Instantaneous primary integrated power $P(M)$ [GeV/s] is converted to mass-loss rate $\dot{M}$ [g/s] and normalized to the Page $f = 1$ reference ($\dot{M}_{\mathrm{ref}}(10^{18}\,\mathrm{g}) = 5.34\times 10^{-11}\,\mathrm{g\,s^{-1}}$) via $f_{\mathrm{BH}}(M) = \dot{M}_{\mathrm{BH}}(M) / \dot{M}_{\mathrm{ref}}(M)$.
- **Baseline Distinction at $10^{18}\,\mathrm{g}$**:
  - **Variant D vs. Variant C**: **$+96.00\%$** (`relative_sensitivity.csv`: $f_D = 1.960003$ vs. $f_C = 1.000003$).
  - **Variant D vs. Refined BlackHawk ($E_{\min}=10^{-8}\,\mathrm{GeV}$)**: **$+95.95\%$** (`manuscript/main.tex` / `BlackHoleLife_Benchmark/README.md`: $f_{\mathrm{BH,ref}} = 5.34131323\times 10^{-11} / 5.34\times 10^{-11} = 1.000246$).
  - **Variant D vs. Unrefined BlackHawk Snapshot ($E_{\min}=10^{-5}\,\mathrm{GeV}$)**: **$+96.24\%$** (`blackhawk_comparison.csv` / `benchmark_summary.csv`: $f_{\mathrm{BH,snap}} = 0.998780$ due to $E_{\min}/T_H = 0.945$ low-energy clipping).
  These three reference baselines must not be conflated.

## 4. Lifetime & Critical Evaporation Mass $M_*$

- **Integrated Lifetime**:
  $$\tau(M_0) = \int_{M_{\min}}^{M_0} \frac{\mathrm{d}M}{|\dot{M}(M)|}$$
  integrated with `scipy.integrate.quad` (`epsrel=1e-12`) and cross-checked with `DOP853` ODE integration and independent Gauss-Legendre quadrature in $\ln M$.
- **Critical Mass $M_*$**: Root of $\tau(M_*) = t_{\mathrm{age}}$ solved via Brent's method (`brentq`) for $t_{\mathrm{age}} \in \{13.7, 13.8\}\,\mathrm{Gyr}$.
- **Scope Caveat**: Differences between Variants C, A, B, and D quantify **prescription/convention sensitivity** within the semi-analytic framework, not physical QCD confinement or full greybody-factor corrections.
