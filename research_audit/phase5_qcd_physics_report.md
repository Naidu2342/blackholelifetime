# Phase 5 — Physical Justification of QCD & Quark-Mass Threshold Prescriptions

**Date**: 2026-11-28  
**Sources Audited**: Page (1976), MacGibbon & Webber (1990), MacGibbon (1991), Carr et al. (2010), Arbey & Auffinger (2019, 2021), Coogan, Morrison, & Profumo (2021, *Phys. Rev. Lett.* **126**, 171101, `arXiv:2010.04797`), Auffinger (2023), and `BlackHawk_Audit_Package/BlackHawk_inst.c` / `src/include.h`.

---

## 1. Three Distinct Physical Regimes & Conventions

1. **Bare Current-Quark Emission (`BlackHawk primary_only=1`, Variant B)**:
   - Uses PDG current-quark masses ($m_u \approx 2.2\,\mathrm{MeV}$, $m_d \approx 4.7\,\mathrm{MeV}$, $m_s \approx 93\text{–}96\,\mathrm{MeV}$) with $12$ color$\times$spin$\times$antiparticle degrees of freedom per flavor.
   - **Physical meaning**: Valid at asymptotically high temperatures ($T_H \gg \Lambda_{\mathrm{QCD}} \sim 200\,\mathrm{MeV}$) where asymptotic freedom applies. Below $\Lambda_{\mathrm{QCD}}$ ($T_H \sim 1\text{–}20\,\mathrm{MeV}$, $M \sim 5\times 10^{14}\text{–}10^{16}\,\mathrm{g}$), free-quark emission neglects QCD confinement (note that `BlackHawk` itself provides `hadronization_choice = 3` (`Hazma`, Coogan et al. 2021) in `BlackHawk_inst.c` lines 254–266, which sets quark/gluon `dof = 0` at low energy and emits pions instead!).
2. **Phenomenological $200\,\mathrm{MeV}$ Mass Floor (Variant C — Frozen Baseline)**:
   - Sets $m_{\mathrm{eff}} = \max(m_q, 200\,\mathrm{MeV})$ for quarks and $m_g = 200\,\mathrm{MeV}$ for gluons inside $\exp(-m_{\mathrm{eff}}/(\beta_s T_H))$.
   - **Physical status**: This is a **phenomenological threshold-suppression proxy**, **not** a rigorous QCD confinement model. It mimics the suppression of unconfined color states below $\Lambda_{\mathrm{QCD}}$ (yielding $f_C(M_*) \approx 2.19$ and $M_* \approx 5.72\times 10^{14}\,\mathrm{g}$, close to Carr et al. 2010's $f_* \approx 1.9$ and $M_* \approx 5\times 10^{14}\,\mathrm{g}$), but it omits explicit composite hadronic states ($\pi^0, \pi^\pm$) between $T_H \sim 20\,\mathrm{MeV}$ and $200\,\mathrm{MeV}$.
3. **Confinement-Consistent Hadronic Emission (Carr et al. 2010; Coogan et al. 2021)**:
   - Below $\Lambda_{\mathrm{QCD}}$, physical Hawking radiation can only produce color-singlet bound states—primarily neutral and charged pions ($m_{\pi^0} \approx 135\,\mathrm{MeV}$, $m_{\pi^\pm} \approx 140\,\mathrm{MeV}$) once $T_H \gtrsim m_\pi / \beta_0$—and then transitions to quark/gluon jets above $\Lambda_{\mathrm{QCD}}$ (MacGibbon & Webber 1990; MacGibbon 1991).
4. **Massless Gluon Activation (Variant D — Diagnostic Only)**:
   - Setting $m_g = 0$ leaves $16 \times 0.060 = 0.960$ active at $T_H \to 0$ ($f_D(10^{18}\,\mathrm{g}) = 1.960$), violating both QCD confinement and the `BlackHawk` (`m_g = 0.2 GeV`) gluon suppression. It is strictly a non-physical diagnostic bound.

---

## 2. What This Study Can and Cannot Establish
- **Can Establish**: How sensitive instantaneous $f_{\mathrm{SM}}(M)$, integrated lifetimes $\tau(M_0)$, and model $M_*$ are to switching between a $200\,\mathrm{MeV}$ QCD floor and bare current-quark masses in exponential SM proxies, and how closely bare-quark proxies track `BlackHawk primary_only=1` (versus where `-9.8%` to `-27.8%` residuals persist).
- **Cannot Establish**: Which QCD confinement prescription is physically exact near $T_H \sim 1\text{–}200\,\mathrm{MeV}$, or revised observational PBH abundance constraints (which require secondary hadronization spectra, e.g., `Hazma`/`PYTHIA`, and cosmological mass functions).

---

## 3. Recommended Manuscript Language (Not Yet Applied)
- Explicitly state in Section 2.3 / Discussion that `BlackHoleLife`'s $200\,\mathrm{MeV}$ floor is a **phenomenological threshold proxy** (not a dynamical confinement or pion-emission model), whereas `BlackHawk primary_only=1` uses unconfined bare current-quark masses (`include.h`, with `hadronization_choice=3` / Coogan et al. 2021 available in `BlackHawk` for low-energy pion emission). Neither `primary_only=1` nor Variant C is claimed to be physically superior across the confinement transition.
