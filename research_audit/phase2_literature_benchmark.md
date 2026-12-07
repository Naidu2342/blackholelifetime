# Phase 2 — Primary Literature Benchmarking Report

**Date**: 2026-11-28  
**Scope**: Verification of primary literature values for critical PBH evaporation mass ($M_*$), effective emission factor ($f_*$ / $f(M)$), and cosmological age assumptions.

---

## 1. Verified Primary Literature Comparison Table

| Reference | Quantity | Value | Assumptions & Normalization | Comparable with This Work? | Caveat |
|---|---|---|---|---|---|
| **Page (1976)**, *Phys. Rev. D* **13**, 198 (`10.1103/PhysRevD.13.198`) | Massless emission rate | $P = 2.011\times 10^{-4}\,\frac{\hbar c^6}{G^2 M^2}$ | Schwarzschild; $\gamma + 2\nu + g$ (`81.4%` $2\nu$, `16.7%` $\gamma$, `1.9%` $g$) | **Scaled baseline only** | Assumes 2 neutrino flavors; scaling to $\gamma + 3\nu$ (`grav=0`) yields $2.791\times 10^{-4}$ ($\approx 5.337\times 10^{25}\,\mathrm{g^3\,s^{-1}}$) |
| **MacGibbon (1991)**, *Phys. Rev. D* **44**, 376 (`10.1103/PhysRevD.44.376`) | Critical mass $M_*$ | $M_* \simeq 4\text{--}6\times 10^{14}\,\mathrm{g}$ ($\sim 5\times 10^{14}\,\mathrm{g}$) | Lifetime-integrated emission with QCD jet fragmentation ($\Lambda_{\mathrm{QCD}} \sim 200\,\mathrm{MeV}$) over cosmic age | **Partially comparable** | Uses Monte Carlo QCD jet fragmentation & pre-Planck cosmic age estimates; Variant C ($5.71\times 10^{14}\,\mathrm{g}$) lies in this band |
| **Carr et al. (2010)**, *Phys. Rev. D* **81**, 104019 (`arXiv:0912.5297`, `10.1103/PhysRevD.81.104019`) | $M_*$, $f_*$, $f(M\to\infty)$ | $M_* \approx 5\times 10^{14}\,\mathrm{g}$, $f_* \approx 1.9$, $f(\infty) \approx 15.35$ | $t_0 \approx 13.7\,\mathrm{Gyr}$; $f_*$ includes $\mu,\pi$ at $T_H \sim 21\,\mathrm{MeV}$; $0.147$ neutral vs. $0.142$ charged $s=1/2$ | **Yes (with threshold caveat)** | `15.35` vs. our `15.316` (`0.22%`); our Variant C omits explicit pions and uses $200\,\mathrm{MeV}$ quark/gluon floor ($f_C(M_*) = 2.192$, $M_* = 5.71\times 10^{14}\,\mathrm{g}$) |
| **Carr et al. (2021)**, *Rep. Prog. Phys.* **84**, 116902 (`arXiv:2002.12778`, `10.1088/1361-6633/ac1e31`) | Cosmological PBH survival scale | $M_* \sim 5\times 10^{14}\,\mathrm{g}$ | $t_0 \approx 13.8\,\mathrm{Gyr}$; review of observational PBH constraints | **Context only** | Quotes standard $M_*$ order-of-magnitude scale rather than a new threshold ablation |
| **Arbey & Auffinger (2019, 2021)** (`BlackHawk`, `arXiv:1905.04268`, `arXiv:2108.02737`) | Primary instantaneous spectra | Tabulated $\Gamma_s(E,M,a_*)$ | Schwarzschild `primary_only=1`, `grav=0`, bare PDG quarks (`include.h`), $m_g = 0.2\,\mathrm{GeV}$ | **Yes (primary spectra)** | Bare current-quark masses in `primary_only=1` neglect confinement, yielding $f_{\mathrm{BH}}(5\times 10^{14}\,\mathrm{g}) = 6.375$ and $M_{*, \mathrm{BH\_pchip}} = 7.59\times 10^{14}\,\mathrm{g}$ |
| **Auffinger (2023)**, *Prog. Part. Nucl. Phys.* **131**, 104040 (`arXiv:2206.02672`, `10.1016/j.ppnp.2023.104040`) | PBH evaporation review | Review of Hawking constraints & `BlackHawk` | Reviews primary vs. secondary hadronized spectra and PBH survival mass | **Context only** | Authoritative review linking evaporation prescriptions to observational bounds |

---

## 2. Key Literature Assessment
- **Why $M_* \approx 5\times 10^{14}\,\mathrm{g}$ ($f_* \approx 1.9$) in Carr et al. (2010) differs from Variant B ($7.32\times 10^{14}\,\mathrm{g}$, $f_* \approx 5.29$)**:
  Carr et al. (2010) treat hadronic emission near $T_H \sim 21\,\mathrm{MeV}$ via **pions** ($\sim 135\text{–}140\,\mathrm{MeV}$) + muons ($f_* \approx 1.9$), whereas `BlackHawk` `primary_only=1` and our Variant B emit **unconfined bare $u, d$ quarks** ($2.2$ and $4.7\,\mathrm{MeV}$, $24$ quark dof), raising $f(M_*)$ to $\approx 5.3\text{--}6.0$ and shifting $M_*$ upward by $+28\%$ to $+33\%$.
- **Why Variant C ($M_* = 5.71\times 10^{14}\,\mathrm{g}$, $f_* = 2.19$) is closer to Carr et al. (2010)**:
  Because the $200\,\mathrm{MeV}$ floor suppresses $u,d,s$ quarks similarly to (though slightly more weakly at $21\,\mathrm{MeV}$ than) a pion-only threshold, Variant C remains close to the $5\times 10^{14}\,\mathrm{g}$ literature scale. **However, this proximity does not validate Variant C as physically exact**, because Variant C omits explicit pion degrees of freedom.
