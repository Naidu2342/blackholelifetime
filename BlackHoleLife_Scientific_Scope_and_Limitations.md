# BlackHoleLife — Scientific Scope, Assumptions, and Limitations

**Document Status:** Authoritative Release-Preparation Reference  
**Primary Codebase:** `black_hole_life_updated.ipynb` (9 cells)  
**External Benchmark Archive:** `BlackHoleLife_Benchmark/README.md`  
**Preserved Backups:** `black_hole_life_updated.ipynb.bak`, `black_hole_life_updated.phase1.bak.ipynb`

---

## 1. Project Objective and Scientific Scope

**BlackHoleLife** is a research-oriented computational framework for estimating Schwarzschild black-hole mass evolution $M(t)$, critical equilibrium masses $M_{\text{crit}}$, and evaporation/growth timescales under explicitly defined **Hawking radiation** and **environmental Bondi accretion** assumptions.

The framework is designed as a transparent, reproducible physics engine with a **strictly separated** legacy diagnostic/technosignature layer (`analyze_bh`, `run_interactive`). Scientific claims for the primary research workflow are restricted to the core mass-evolution, Hawking-evaporation, and Bondi-accretion physics.

---

## 2. Implemented Physics and Computational Models

All physical constants are defined in SI (CODATA 2018/2022) in Cell 1 of `black_hole_life_updated.ipynb` (`hbar = 1.054571817e-34` J·s, `c = 2.99792458e8` m/s, `G = 6.67430e-11` $\text{m}^3/\text{kg}/\text{s}^2$, `kB = 1.380649e-23` J/K, `Msun = 1.98847e30` kg, `year_sec = 3.15576e7` s, `M_planck = sqrt(hbar*c/G)`).

### 2.1 Hawking Temperature (`hawking_temperature_K`, Cell 2)
- Implements the exact Kerr surface-gravity Hawking temperature:
  $$T_H(M, a_*) = \frac{\hbar c^3}{8\pi G M k_B} \cdot \frac{2\sqrt{1 - a_*^2}}{1 + \sqrt{1 - a_*^2}}, \qquad |a_*| \le 1, \; M > 0.$$
- Smoothly recovers the Schwarzschild temperature $T_{\text{Schw}}(M) = \frac{\hbar c^3}{8\pi G M k_B}$ as $a_* \to 0$ and $T_H \to 0$ at the extremal limit $|a_*| = 1$.

### 2.2 Hawking Mass-Loss Models (`hawking_mass_loss_rate_kg_s`, Cell 2)
Two physics-based Schwarzschild ($a_* = 0$) emission models are supported via `emission_model`:
1. **`schwarzschild_photon` (Pure-Photon Stefan–Boltzmann Baseline)**:
   $$\left(\frac{dM}{dt}\right)_{\text{SB}} = -\frac{P_H(M)}{c^2} = -\frac{\hbar c^4}{15360\pi G^2 M^2} \, f_{\text{em}},$$
   giving the analytic lifetime $\tau_0(M) = \frac{5120\pi G^2 M^3}{\hbar c^4}$ (`hawking_base_lifetime_seconds`).
2. **`macgibbon_sm` (Sourced Standard Model Semi-Analytic Model)**:
   Following Page (1976), MacGibbon (1991), and Carr et al. (2010):
   $$\left(\frac{dM}{dt}\right)_{\text{SM}} = -\frac{5.34\times 10^{16}\text{ kg}^3\text{s}^{-1}}{M^2} \, f_{\text{SM}}(M) \, f_{\text{em}}, \qquad f_{\text{SM}}(M) = 1 + \sum_{i \in \text{SM}} g_i f_{s_i} \exp\left(-\frac{m_{\text{eff},i} c^2}{\beta_{s_i} k_B T_H(M)}\right),$$
   where `MACGIBBON_ALPHA0_KG3_S = 5.34e16` $\text{kg}^3/\text{s}$ ($5.34\times 10^{25}\text{ g}^3/\text{s}$) normalizes the massless sector ($\gamma + 3\nu + g$) to $f_{\text{SM}} \to 1.0$ for $M \gg 10^{14}\text{ kg}$. Massive channels (`SM_MASSIVE_CHANNELS`) use MacGibbon (1991) spin weights ($f_{s=0}=0.267$, $f_{s=1/2,\text{ch}}=0.142$, $f_{s=1}=0.060$), $\Lambda_{\text{QCD}} = 200\text{ MeV}$ for quarks/gluons, and separated $W^\pm$ ($4T\times 0.060 + 2L\times 0.267$) and $Z^0$ ($2T\times 0.060 + 1L\times 0.267$) polarization modes (high-$T$ asymptote `15.316`; `f_SM(1e5 kg) = 15.3149`).

### 2.3 Critical Equilibrium Mass (`critical_equilibrium_mass_kg`, Cell 4)
- Computes $M_{\text{crit}}$ where $\left(\frac{dM}{dt}\right)_{\text{Hawking}} + \left(\frac{dM}{dt}\right)_{\text{Bondi}} = 0$:
  - Closed-form $M_{\text{crit}} \propto \left[\frac{c_s^3}{\rho(1-\eta)}\right]^{1/4}$ for `schwarzschild_photon`.
  - Root-finding via `scipy.optimize.brentq` in $\ln M$ for `macgibbon_sm`.

---

## 3. Numerical Methods and Mass-Evolution Methodology

- **ODE Integration (`evolve_black_hole_mass`, Cell 4)**:
  - Integrates in the transformed variable $u(t) = M(t)^3$ so that
    $$\frac{du}{dt} = 3 M^2 \left[\left(\frac{dM}{dt}\right)_{\text{Hawking}} + (1-\eta)\dot{M}_{\text{Bondi}}(M)\right]$$
    remains finite and non-stiff as $M \to M_{\min}$.
  - Uses `scipy.integrate.solve_ivp` with `DOP853` (`rtol=1e-10`, `atol=max(1e-12 * u_min, 1e-15 * u0)`), terminal events at `M_min_kg` (default $\min(M_{\text{Planck}}, 10^{-6} M_0)$) and `M_max_kg` (default $10^6 M_0$), and explicit regime classification (`"hawking_dominated"`, `"accretion_dominated"`, `"equilibrium"`).
- **Standalone Lifetime Integration (`corrected_lifetime_years`, Cell 2)**:
  - Supports `"schwarzschild_baseline"` / `"schwarzschild_photon"` (analytic $\tau_0$), `"macgibbon_sm"` (`scipy.integrate.quad` in $u=M^3$ up to $M_{\text{split}} = 10^{16}\text{ kg}$ plus exact analytic $f_{\text{SM}}=1$ tail above $M_{\text{split}}$), and `"legacy_heuristic"`.

---

## 4. Analytical and Regression Validation Performed

All validation and regression tests reside in `run_validation_suite()` (Cell 6, **7/7 PASS**) and `run_phase2_regression_tests()` (Cell 8, **8/8 PASS**):

- **Analytical Verification**:
  - Kerr $T_H$ Schwarzschild limit (`rel_diff = 0.000e+00` at $a_*=10^{-12}$), extremal limit (`T(a=1) = 0.0 K`), and physical bounds (`ValueError` for $|a_*|>1$, `NaN`).
  - Dimensional consistency ($P_H + \dot{M}_H c^2 = 0$ to `1.674e-16`) and $M_{\text{crit}}$ force balance (`2.155e-16` for `schwarzschild_photon`; `5.178e-14` for `macgibbon_sm`).
  - No-accretion Schwarzschild $M(t)$ and $\tau_0$ vs. analytic solution (`tau_rel_err = 9.511e-16`, `max_M_rel_err = 1.808e-15`).
  - Accretion-only Bondi growth vs. exact analytic $M(t) = M_0/(1 - K M_0 t)$ (`max_M_rel_err = 6.863e-11`).
- **Numerical Convergence & Consistency**:
  - `DOP853` tolerance sensitivity (`rtol = 1e-8` vs `1e-11` for `schwarzschild_photon`: `3.804e-16`; `1e-7` vs `1e-10` for `macgibbon_sm`: `2.464e-09`).
  - `corrected_lifetime_years(mode="macgibbon_sm")` vs. `evolve_black_hole_mass()` (`rel_diff = 8.832e-12` at $5\times 10^{11}\text{ kg}$).
- **Regression & Audit Checks**:
  - `macgibbon_sm` massless limit (`13.475188x` vs. Stefan–Boltzmann at $10^{18}\text{ kg}$), high-$T$ saturation (`15.3149` at $10^5\text{ kg}$), $W/Z$ longitudinal-mode accounting (`W(4T+2L)=6`, `Z(2T+1L)=3`, weight sum `1.161`), PBH lifetime at $5\times 10^{11}\text{ kg}$ (`8.3945e9 yr`), accretion utilities, and legacy Option A2 artifact detection (`5.69x` unphysical inflation at $4.3\times 10^6 M_\odot$).

---

## 5. External BlackHawk Benchmark Evidence and Limitations

Documented in `BlackHoleLife_Benchmark/README.md` (BlackHawk v3.0, Kali Linux, `metric = 0`, $a_*=0, Q=0$, `BH_number = 1`, `primary_only = 1`, `grav = 0`):

- **Source-Level Normalization (`PASS`)**: Verified in `BlackHawk_Audit_Package/src/` (`include.h`, `spectrum.c`, `primary.c`) that `spectrum_choice = 0` outputs single-BH emission rates in $\text{GeV}^{-1}\text{s}^{-1}$ (`1.e-100` and `leng_conversion^3` cancel identically).
- **$10^{18}\text{ g}$ Refined Instantaneous Check (`Emin = 1e-8 GeV`, `Emax = 1e-2 GeV`)**: Integrated power `2.99625699e13 GeV/s` (`4.80053293e3 W`), mass-loss rate `5.34131323e-11 g/s` — differing by `~0.1465%` from the clipped `Emin = 1e-5 GeV` run (`5.3335e-11 g/s`) and `~0.0246%` from the $f=1$ reference (`5.34e-11 g/s`).
- **$5\times 10^{14}\text{ g}$ `BlackHawk_tot.x` Run**: Completed `740` iterations with qualitatively decreasing mass; direct initial $dM/dt$ extraction from `life_evolutions.txt` was **not established** due to output precision limitations.
- **Intermediate-Mass Prescription Difference**: At $5\times 10^{14}\text{ g}$ and $10^{16}\text{ g}$, BlackHawk `primary_only = 1` (`6.375` and `4.291`) exceeds `macgibbon_sm` (`2.3957` and `1.5037`) by `2.66x`–`2.85x` because BlackHawk emits primary $u, d$ quarks above bare current-quark masses (`2.2 MeV`, `4.7 MeV`), whereas `macgibbon_sm` enforces $\Lambda_{\text{QCD}} = 200\text{ MeV}$.

---

## 6. Environmental and Accretion Modelling Assumptions

Implemented in Cell 3 (`bondi_rate`, `implied_accretion_rate`, `accretion_luminosity_from_dotM`, `bh_mass_growth_rate_from_dotM`, `eddington_luminosity_W`, `eddington_accretion_rate_kg_s`):
- Assumes **spherically symmetric, steady-state, non-relativistic** Bondi capture $\dot{M}_B = 4\pi \lambda_B G^2 M^2 \rho / c_s^3$ with default `lambda_bondi = 1.0`, constant ambient $(\rho, c_s)$, zero angular momentum, and net BH growth $(1 - \eta)\dot{M}_B$.
- **Not enforced in the ODE**: Eddington luminosity capping, radiative/mechanical feedback, accretion-disk angular-momentum transfer, or time-varying environmental profiles $\rho(t), c_s(t)$.

---

## 7. Numerical Limitations (Including `quad` `IntegrationWarning`)

1. **`scipy.integrate.quad` `IntegrationWarning` in `corrected_lifetime_years(mode="macgibbon_sm")`**:
   - Integrating in linear $u = M^3$ over $[M_{\min}^3, M_{\text{top}}^3]$ spans $> 65$ orders of magnitude when $M_0 \in [10^{14}, 10^{16}]\text{ kg}$, compressing low-mass particle thresholds into a tiny sliver near $u \approx 0$.
   - Isolated diagnostics confirm this causes QUADPACK roundoff warnings at extreme dynamic ranges and a `2.620e-07` relative difference at $10^{14}\text{ kg}$ vs. `evolve_black_hole_mass` (and `< 1.1e-12` at $\ge 10^{16}\text{ kg}$). This is a **low-severity** numerical conditioning issue, negligible compared to the physical model uncertainty.
2. **Float64 Round-Trip Floor Near $M_{\text{crit}}$**:
   - Converting $u = M^3$ back via $u^{1/3}$ introduces $\sim 2\times 10^{-15}$ fractional noise when $|\Delta M / M_0| < 10^{-15}$ (observed at $M_0 = 1.01 M_{\text{crit}}$).
3. **Formal Bondi Finite-Time Singularity**:
   - Pure Bondi growth $dM/dt \propto M^2$ blows up in finite time; `evolve_black_hole_mass` prevents overflow via the `M_max_kg` terminal event (default $10^6 M_0$).

---

## 8. Kerr Limitations: Temperature vs. Coupled Spin Evolution

- **Implemented**: Exact Kerr Hawking temperature $T_H(M, a_*)$ with $|a_*| \le 1$ validation.
- **NOT Implemented**: Coupled Kerr $(M(t), a_*(t))$ evolution. Angular-momentum loss $dJ/dt$ (Page factor $g(M, a_*)$), spin-dependent greybody emission factors $f(M, a_*)$, and accretion spin-up/spin-down are absent. All non-legacy lifetime and mass-evolution functions compute **Schwarzschild ($a_* = 0$)** evaporation rates.

---

## 9. Separation of Core Physics vs. Legacy Heuristic / Technosignature Analysis

- **Core Physics Engine (Cells 1–4, 6–8)**: `hawking_temperature_K`, `hawking_power`, `hawking_mass_loss_rate_kg_s`, `macgibbon_page_factor`, `bondi_rate`, `critical_equilibrium_mass_kg`, `evolve_black_hole_mass`, and `corrected_lifetime_years` (in `schwarzschild_baseline`/`schwarzschild_photon`/`macgibbon_sm` modes).
- **Legacy Heuristic & Technosignature Layer (Cell 2 `HEURISTIC_PARTICLES`, `effective_emissivity_scale`, `spin_correction_factor`, `mode="legacy_heuristic"`; Cell 5 `analyze_bh`, `run_interactive`)**: Explicitly isolated and labeled `[LEGACY / OUT OF PRIMARY SCOPE]`. Rule-based anomaly flags (`suspicious`, `reasons`) are retained solely for backward compatibility and are **not** part of the validated physics engine.

---

## 10. Known Limitations and Unresolved Scientific Questions

1. **Exponential threshold proxy**: `macgibbon_page_factor` uses $\exp(-m_{\text{eff}} c^2 / (\beta_s k_B T_H))$ rather than integrating energy-dependent Teukolsky greybody factors $\Gamma_s(E, M)$ at each mass.
2. **QCD transition**: Sharp $\Lambda_{\text{QCD}} = 200\text{ MeV}$ cutoff omits hadronic pion/resonance spectra near $T_H \sim 100\text{--}200\text{ MeV}$, and differs from BlackHawk's bare-quark `primary_only = 1` output at $5\times 10^{14}\text{--}10^{16}\text{ g}$.
3. **No direct `BlackHawk_tot.x` lifetime benchmark**: Initial $dM/dt$ could not be extracted from `life_evolutions.txt` at $5\times 10^{14}\text{ g}$ due to output precision.
4. **No Kerr $(M, a_*)$ coupling** and **no Eddington/feedback-regulated accretion**.

---

## 11. Future Extensions

### Necessary Release / Engineering Work
- Re-execute `black_hole_life_updated.ipynb` end-to-end so saved cell outputs match the verified code, or extract core functions into a standalone Python module (`blackholelife.py`) with `pytest` tests.
- *(Optional cleanup)* Switch `quad` in `corrected_lifetime_years(mode="macgibbon_sm")` from $u = M^3$ to $x = \ln M$ to eliminate `IntegrationWarning` and achieve `< 5e-13` quadrature accuracy.

### Optional Research Extensions
- Integrate tabulated BlackHawk `f(M, a*)` and `g(M, a*)` grids for coupled Kerr $(M(t), a_*(t))$ evolution.
- Add Eddington-capped accretion ($\dot{M} = \min(\dot{M}_B, \dot{M}_{\text{Edd}})$) and time-dependent environmental profiles $(\rho(t), c_s(t))$.
- Build the decoupled, physically grounded technosignature/anomaly analysis layer on top of the frozen physics engine.

---

## 12. Claims Scope: What Can and Cannot Be Claimed

| Can Reasonably Claim | Must NOT Yet Claim |
|---|---|
| Exact Kerr $T_H(M, a_*)$ implementation with Schwarzschild and extremal limits verified. | Full physical validation of Kerr black-hole evaporation or coupled $(M, a_*)$ spin evolution. |
| Non-stiff $u = M^3$ Schwarzschild ODE solver verified to $\sim 10^{-15}$ (Hawking-only) and $\sim 10^{-11}$ (Bondi-only) against exact analytical solutions. | General physical validation of `macgibbon_sm` across all mass regimes against full Teukolsky/BlackHawk spectra. |
| Internal consistency across `hawking_mass_loss_rate_kg_s`, `critical_equilibrium_mass_kg`, `corrected_lifetime_years`, and `evolve_black_hole_mass` (7/7 Phase 1, 8/8 Phase 2 tests passing). | Direct lifetime validation against `BlackHawk_tot.x` (`life_evolutions.txt` initial rate unestablished). |
| Benchmark-specific BlackHawk v3.0 single-BH normalization verified from C source and $10^{18}\text{ g}$ (`Emin=1e-8 GeV`) rate matching $f=1$ to `~0.0246%`. | Empirical or observational detection of technosignatures from the legacy rule-based flags. |
