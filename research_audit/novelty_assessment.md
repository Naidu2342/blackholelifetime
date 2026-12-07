# Novelty Assessment — BlackHoleLife Manuscript

**Audit Date**: 2026-11-27  
**Target Venue**: Open Journal of Astrophysics (OJAp)

---

## 1. Classification of Manuscript Components

| Component | Classification | Justification |
|---|---|---|
| Hawking temperature $T_H(M)$, $dM/dt \propto -f(M)/M^2$, and $u=M^3$ lifetime integration | **Established physics & numerical methods** | Standard Hawking (1975), Page (1976), MacGibbon (1991), Carr et al. (2010). |
| Exponential threshold proxy $f_{\text{SM}}(M)$ with $\Lambda_{\text{QCD}} = 200\text{ MeV}$ | **Established approximate parameterization** | Semi-analytic approximation based on MacGibbon (1991) / Carr et al. (2010) weights. |
| BlackHawk v3.0 primary spectra & bare PDG quark masses | **Established external reference tool** | Arbey & Auffinger (2019, 2021); `BlackHawk` C implementation (`include.h`, `primary.c`). |
| 4-variant controlled ablation (`C, A, B, D`) isolating quark mass floor vs. massless gluon activation | **Potentially novel methodological comparison** | Quantifies how individual threshold conventions shift $f_{\text{SM}}(M)$ (`+140%`–`+173%` at $5\times 10^{14}\text{ g}$) and exposes coincidental cancellation in massless-gluon tuning (`+96.24%` error at $10^{18}\text{ g}$). |
| Channel-resolved `f-proxy` decomposition vs. BlackHawk (`1e13, 5e14, 1e16 g`) | **Potentially novel diagnostic benchmark** | Demonstrates that even after aligning bare quark masses (Variant B), `-9.8%` to `-27.8%` residuals persist, concentrated in quarks (`64%–93%` of residual) and leptons, with opposite-sign gluon overprediction at $5\times 10^{14}\text{ g}$. |
| Propagation of convention differences into integrated PBH lifetimes $\tau(M_0)$ | **Potentially novel sensitivity analysis** *(to be quantified in Section 7)* | Tests whether large instantaneous $f_{\text{SM}}$ differences (`~2.4x–2.7x` at $5\times 10^{14}\text{–}10^{16}\text{ g}$) translate into comparable integrated lifetime differences or are diluted by the $M^3$ cubic weighting. |
| Full causal attribution of the remaining `10%–28%` residual | **Unresolved** | Cannot separate greybody spectral shape vs. threshold location without per-energy greybody integration. |

---

## 2. Narrowest Defensible Contribution
The manuscript must **not** claim new Hawking radiation physics, a replacement for BlackHawk, or a complete explanation of QCD confinement in PBH evaporation.  

The narrowest, scientifically defensible contribution is:
> **A reproducible, convention-controlled benchmarking and sensitivity study quantifying how quark-mass and gluon-threshold prescriptions in exponential Standard Model Hawking-emission proxies ($f_{\text{SM}}(M)$) affect instantaneous mass-loss rates, channel-resolved residuals against BlackHawk v3.0 primary spectra, and integrated Schwarzschild PBH lifetimes.**

This framing is honest, aligns with OJAp's standards for computational/methodological astrophysics papers, and avoids overclaiming.
