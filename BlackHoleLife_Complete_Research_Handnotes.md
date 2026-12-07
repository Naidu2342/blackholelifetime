# BlackHoleLife: Complete Research, Scientific Development, Computational Implementation, Validation and Software Development Handnotes

**Project Root:** `C:\Users\Naidu\Downloads\blackholelifenewup`  
**Frozen Engine Snapshot:** `v0.2-research-freeze` (`2026-11-26`)  
**Frozen Notebook:** `black_hole_life_updated.ipynb` (SHA-256: `c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e`)  
**Document Purpose:** Personal master technical archive, study guide, debugging log, and primary source for manuscript preparation.

---

## Table of Contents

- [Part I — Project Origin and Research Motivation](#part-i--project-origin-and-research-motivation)
- [Part II — Theoretical Foundation](#part-ii--theoretical-foundation)
- [Part III — Scientific Design and Model Choices](#part-iii--scientific-design-and-model-choices)
- [Part IV — Computational Engine Architecture](#part-iv--computational-engine-architecture)
- [Part V — Numerical Methods and Computational Implementation](#part-v--numerical-methods-and-computational-implementation)
- [Part VI — Testing, Validation and Debugging History](#part-vi--testing-validation-and-debugging-history)
- [Part VII — BlackHawk v3.0 Benchmarking](#part-vii--blackhawk-v30-benchmarking)
- [Part VIII — Scientific Scope, Limitations and Claims](#part-viii--scientific-scope-limitations-and-claims)
- [Part IX — Reproducibility and Project Freeze](#part-ix--reproducibility-and-project-freeze)
- [Part X — Backend Development](#part-x--backend-development)
- [Part XI — Frontend: BlackHoleLife Observatory](#part-xi--frontend-blackholelife-observatory)
- [Part XII — User Input, Units and Conversion](#part-xii--user-input-units-and-conversion)
- [Part XIII — Project Structure](#part-xiii--project-structure)
- [Part XIV — Chronological Development Timeline](#part-xiv--chronological-development-timeline)
- [Part XV — Current Research Status](#part-xv--current-research-status)
- [Part XVI — Next Research Steps](#part-xvi--next-research-steps)
- [Glossary](#glossary)
- [List of Abbreviations](#list-of-abbreviations)

---

## Part I — Project Origin and Research Motivation

### 1. Documented vs. Reconstructed History
In accordance with scientific rigor, this section explicitly separates **documented evidence** (directly observable in `black_hole_life_updated.ipynb.bak` and project specifications) from **reconstructed/inferred context**:

- **Documented Evidence**:
  - The original prototype (`black_hole_life_updated.ipynb.bak`, 308 lines) was titled *"Option A2 + Integrated Technosignature & Lifetime Diagnostics"* and was run on an example supermassive black hole ($M = 4.3 \times 10^6\,M_\odot$, $a_* = 0.7$, $L_{\text{obs}} = 8 \times 10^{28}\text{ W}$, $\rho = 10^{-21}\text{ kg/m}^3$, $c_s = 10^5\text{ m/s}$).
  - It combined Hawking temperature/power/lifetime heuristics (`PARTICLES`, `species_activation_factor`, `effective_emissivity_scale`, `spin_correction_factor`), Bondi accretion utilities (`bondi_rate`, `implied_accretion_rate`, `accretion_luminosity_from_dotM`, `bh_mass_growth_rate_from_dotM`), and a rule-based technosignature flag (`analyze_bh`, `run_interactive`).
- **Reconstructed / Inferred Origin**:
  - The initial ambition was to build an end-to-end diagnostic tool capable of evaluating black-hole lifetimes across mass scales while flagging anomalous accretion/luminosity signatures as potential technosignature candidates.
  - During research maturation, it became clear that heuristic emissivity tables, ad-hoc spin polynomials, and speculative technosignature rules could not be defended in a peer-reviewed computational astrophysics paper without rigorous grounding.

### 2. Core Research Questions & Scope Evolution
The fixed research problem became:
> *Develop and evaluate a computational framework for estimating black-hole mass evolution and evaporation timescales by incorporating Hawking radiation and relevant environmental mass-accretion effects, with spin-dependent considerations where physically applicable. Investigate sensitivity to initial black-hole parameters and environmental assumptions, and validate against established theoretical calculations and computational tools.*

- **Why Black-Hole Lifetime & Hawking Radiation Are Central**:
  - For primordial black holes (PBHs, $M \sim 10^8\text{--}10^{18}\text{ g}$), Hawking evaporation governs survival over cosmological timescales ($13.8\text{ Gyr}$), whereas for astrophysical black holes ($M \ge M_\odot$), environmental accretion dominates. Bridging both regimes in one ODE system reveals the critical crossover mass $M_{\text{crit}}(\rho, c_s, \eta)$.
- **What the Project Is Intended to Accomplish**:
  - Provide a clean, reproducible, analytically verified Schwarzschild mass-evolution engine (`schwarzschild_photon` and `macgibbon_sm`) coupled to idealized Bondi accretion, benchmarked against BlackHawk v3.0 and exposed through a read-only web Observatory.
- **What the Project Is NOT Intended to Accomplish**:
  - It is **not** a full Teukolsky greybody spectrum integrator (like BlackHawk), **not** a coupled Kerr $(M(t), a_*(t))$ spin-evolution solver, **not** a 3D magnetohydrodynamic accretion simulator, and **not** an AI/speculative technosignature classifier.
- **Major Scope Changes During Development**:
  1. Relegation of rule-based technosignature flags in `analyze_bh()` to `[LEGACY / OUT OF PRIMARY SCOPE]`.
  2. Replacement of unvalidated Option A2 heuristics with the sourced Page (1976) / MacGibbon (1991) Standard Model prescription (`macgibbon_sm`).
  3. Addition of a non-stiff $u = M^3$ ODE integrator (`evolve_black_hole_mass`) and `brentq` $M_{\text{crit}}$ solver.
  4. External normalization verification and benchmarking against BlackHawk v3.0 on Kali Linux.
  5. Construction of a frozen-engine FastAPI backend and React/Plotly Observatory frontend.

---

## Part II — Theoretical Foundation

### 1. Black-Hole Fundamentals
A non-rotating, uncharged (Schwarzschild) black hole is uniquely characterized by its mass $M$ $[\text{kg}]$. Its event horizon lies at the Schwarzschild radius:
$$r_s = \frac{2 G M}{c^2} \quad [\text{m}]$$
where $G = 6.67430 \times 10^{-11}\ \text{m}^3\,\text{kg}^{-1}\,\text{s}^{-2}$ is the Newtonian gravitational constant and $c = 2.99792458 \times 10^8\ \text{m/s}$ is the speed of light.

Quantum field theory in curved spacetime predicts that black holes emit thermal radiation (Hawking radiation) at temperature $T_H \propto M^{-1}$. Because energy conservation requires $\frac{dE}{dt} = -P_H$ and $E = M c^2$, a black hole loses mass at rate $\frac{dM}{dt} = -\frac{P_H}{c^2} \propto -M^{-2}$. Integrating $M^2\,dM \propto -dt$ yields an evaporation lifetime scaling as $\tau \propto M^3$, making initial mass $M_0$ the primary determinant of black-hole longevity.

### 2. Hawking Temperature
Implemented in `hawking_temperature_K(M_kg, a=0.0)` (Cell 2):
$$T_H(M, a_*) = \frac{\hbar c^3}{8 \pi G M k_B} \cdot \frac{2\sqrt{1 - a_*^2}}{1 + \sqrt{1 - a_*^2}}, \qquad |a_*| \le 1,\; M > 0$$
- **Symbols & Units**:
  - $M$: black-hole mass $[\text{kg}]$
  - $a_* = \frac{J c}{G M^2}$: dimensionless Kerr spin parameter $[-1, 1]$
  - $\hbar = 1.054571817 \times 10^{-34}\ \text{J}\cdot\text{s}$: reduced Planck constant
  - $k_B = 1.380649 \times 10^{-23}\ \text{J/K}$: Boltzmann constant
  - $T_H$: Hawking temperature $[\text{K}]$
- **Limits**:
  - Schwarzschild limit ($a_* = 0$): $\frac{2\sqrt{1}}{1+\sqrt{1}} = 1 \implies T_{\text{Schw}}(M) = \frac{\hbar c^3}{8\pi G M k_B}$.
  - Extremal Kerr limit ($|a_*| = 1$): $T_H = 0\text{ K}$.

### 3. Hawking Radiation and Mass Loss
The engine adopts the standard mass-loss sign convention $\frac{dM}{dt} \le 0$ for Hawking emission (`hawking_mass_loss_rate_kg_s`).

- **Pure-Photon Stefan–Boltzmann Baseline (`emission_model="schwarzschild_photon"`)**:
  $$P_H(M) = f_{\text{em}} \frac{\hbar c^6}{15360 \pi G^2 M^2} \quad [\text{W}], \qquad \left(\frac{dM}{dt}\right)_{\text{SB}} = -\frac{P_H(M)}{c^2} = -f_{\text{em}} \frac{\hbar c^4}{15360 \pi G^2 M^2} \quad [\text{kg/s}]$$
  This corresponds to dimensionless Page coefficient $\alpha_{\text{SB}} = \frac{1}{15360\pi} \approx 2.072330 \times 10^{-5}$, or dimensionful coefficient $C_{\text{SB}} = \frac{\hbar c^4}{15360\pi G^2} = 3.96283908 \times 10^{15}\ \text{kg}^3/\text{s}$.

### 4. Lifetime Calculations
- **Analytic Schwarzschild Pure-Photon Lifetime** (`hawking_base_lifetime_seconds`):
  Integrating $\int_{M_0}^{0} M^2\,dM = -\int_0^{\tau_0} C_{\text{SB}}\,dt$:
  $$\tau_0(M_0) = \frac{5120 \pi G^2 M_0^3}{\hbar c^4} \quad [\text{s}]$$
- **Mass-Dependent Lifetime (`corrected_lifetime_years`, `mode="macgibbon_sm"`)**:
  $$\tau_{\text{SM}}(M_0) = \int_{M_{\min}}^{M_0} \frac{dM}{\left|\dot{M}_{\text{SM}}(M)\right|} = \int_{M_{\min}}^{M_0} \frac{M^2}{C_{\text{SM},0} \, f_{\text{SM}}(M)}\,dM$$
  Because $f_{\text{SM}}(M) \to 1$ for $M \ge M_{\text{split}} = 10^{16}\text{ kg}$, the integral is split into a numerical quadrature over $[M_{\min}^3, \min(M_0, M_{\text{split}})^3]$ in $u = M^3$ plus the exact analytic massless tail $\frac{M_0^3 - M_{\text{split}}^3}{3 C_{\text{SM},0}}$ for $M_0 > M_{\text{split}}$.

### 5. MacGibbon Standard Model Prescription (`macgibbon_sm`)
Chosen to replace uncalibrated Option A2 heuristics with a peer-reviewed semi-analytic parameterization (Page 1976, Phys. Rev. D 13, 198; MacGibbon 1991, Phys. Rev. D 44, 376; Carr et al. 2010, Phys. Rev. D 81, 104019):
$$\left(\frac{dM}{dt}\right)_{\text{SM}} = -\frac{C_{\text{SM},0} \, f_{\text{SM}}(M)}{M^2} f_{\text{em}}, \qquad C_{\text{SM},0} = 5.34 \times 10^{16}\ \text{kg}^3/\text{s}\ \left(= 5.34 \times 10^{25}\ \text{g}^3/\text{s}\right)$$
Note that $C_{\text{SM},0} / C_{\text{SB}} = 13.47519$ ($\alpha_{\text{SM},0} \approx 2.7925\times 10^{-4}$). Although the frozen notebook docstring mentions gravitons qualitatively, scaling Page (1976) emission fractions ($2.011\times 10^{-4}$ for $\gamma + 2\nu + g$: $81.4\%$ $2\nu$, $16.7\%$ $\gamma$, $1.9\%$ $g$) to **three massless neutrino generations without gravitons** ($\gamma + 3\nu$) yields $\alpha_{\gamma+3\nu} = 2.791\times 10^{-4} \implies 5.337\times 10^{25}\text{ g}^3/\text{s}$ (whereas including gravitons would give $5.412\times 10^{25}\text{ g}^3/\text{s}$). This explains why external BlackHawk (`grav = 0`) runs recover `1.000246` (`+0.0246%`) in $5.34\times 10^{25}$ units for $\gamma + 3\nu$ alone.

The dimensionless Page factor $f_{\text{SM}}(M)$ is:
$$f_{\text{SM}}(M) = 1 + \sum_{i \in \text{SM}_{\text{massive}}} g_i \, f_{s_i} \, \exp\left(-\frac{m_{\text{eff},i} c^2}{\beta_{s_i} k_B T_H(M)}\right)$$
- **Spin-dependent weights (MacGibbon 1991)**: $f_{s=0} = 0.267$ (scalars), $f_{s=1/2,\text{ch}} = 0.142$ (charged fermions), $f_{s=1} = 0.060$ (transverse vector bosons).
- **Peak-energy multipliers**: $\beta_0 = 2.66$, $\beta_{1/2} = 4.02$, $\beta_1 = 5.67$.
- **QCD cutoff**: $m_{\text{eff},i} = \max(m_i, \Lambda_{\text{QCD}})$ with $\Lambda_{\text{QCD}} = 200\text{ MeV}$ for quarks and gluons.
- **$W^\pm / Z^0$ longitudinal-mode separation**: $W^\pm$ uses $4T \times 0.060$ ($\beta_1=5.67$) $+ 2L \times 0.267$ ($\beta_0=2.66$); $Z^0$ uses $2T \times 0.060 + 1L \times 0.267$.
- **Asymptotes**: $f_{\text{SM}}(M \gg 10^{14}\text{ kg}) = 1.0000$; $f_{\text{SM}}(T \to \infty) = 15.316$ (`f_SM(1e5 kg) = 15.3149`).

### 6. Kerr-Related Functionality
- **Implemented**: Exact Kerr Hawking temperature $T_H(M, a_*)$ with $|a_*| \le 1$ validation.
- **NOT Implemented**: Coupled Kerr $(M(t), a_*(t))$ evolution. Angular-momentum loss $dJ/dt$ (Page factor $g(M, a_*)$), spin-dependent greybody emission factors $f(M, a_*)$, and accretion spin-up/spin-down are absent. All non-legacy mass-loss and lifetime calculations use Schwarzschild ($a_* = 0$) rates.

### 7. Accretion Physics
Implemented in Cell 3:
- **Bondi Capture Rate** (`bondi_rate`):
  $$\dot{M}_B = \frac{4\pi \lambda_B G^2 M^2 \rho}{c_s^3} \quad [\text{kg/s}]$$
  where $\rho$ $[\text{kg/m}^3]$ is ambient gas density, $c_s$ $[\text{m/s}]$ is ambient sound speed, and $\lambda_B$ (default `1.0`) is the dimensionless Bondi eigenvalue ($\lambda_B = 0.25$ for adiabatic $\gamma=5/3$; $\approx 1.120$ for isothermal $\gamma=1$).
- **Radiative Luminosity & Net Mass Growth**:
  $$L_{\text{acc}} = \eta \dot{M}_B c^2 \quad [\text{W}], \qquad \left(\frac{dM}{dt}\right)_{\text{acc}} = (1 - \eta)\dot{M}_B \quad [\text{kg/s}], \qquad 0 \le \eta < 1$$
- **Eddington Reference Bounds** (`eddington_luminosity_W`, `eddington_accretion_rate_kg_s`):
  $$L_{\text{Edd}} = \frac{4\pi G M m_p c}{\sigma_T} \quad [\text{W}], \qquad \dot{M}_{\text{Edd}} = \frac{L_{\text{Edd}}}{\eta c^2} \quad [\text{kg/s}]$$
  **Important**: Eddington limiting is **NOT** enforced in the Bondi rate or ODE solver; $L_{\text{Edd}}$ and $\dot{M}_{\text{Edd}}$ are diagnostic reference bounds only.

### 8. Equilibrium
Equilibrium occurs where Hawking mass loss balances Bondi mass growth:
$$\left(\frac{dM}{dt}\right)_{\text{net}} = \left(\frac{dM}{dt}\right)_{\text{Hawking}} + (1-\eta)\dot{M}_B = 0$$
- **Pure-Photon Closed Form**:
  $$M_{\text{crit,SB}} = \left[\frac{\hbar c^4 c_s^3 f_{\text{em}}}{61440 \pi^2 \lambda_B G^4 \rho (1-\eta)}\right]^{1/4} \quad [\text{kg}]$$
- **`macgibbon_sm` Root-Finding**: Solved numerically via `scipy.optimize.brentq` in $\ln M$.
- **Stability**: $M_{\text{crit}}$ is an **unstable** equilibrium because $|\dot{M}_{\text{Hawking}}| \propto M^{-2}$ while $\dot{M}_{\text{Bondi}} \propto M^2$. For $M < M_{\text{crit}}$, evaporation accelerates; for $M > M_{\text{crit}}$, Bondi accretion accelerates.

---

## Part III — Scientific Design and Model Choices

| Decision | Reason | Documented Alternatives | Consequences & Limitations | Evidence |
|---|---|---|---|---|
| **Schwarzschild ($a_*=0$) evolution baseline** | Coupled Kerr $(M, a_*)$ requires tabulated $f(M, a_*)$ and $g(M, a_*)$ | Legacy ad-hoc polynomial `spin_correction_factor` (disabled) | Spin $a_*$ only enters $T_H(M, a_*)$; cannot model Kerr spin-down | `black_hole_life_updated.ipynb` Cell 2, Cell 4 |
| **MacGibbon (1991) SM prescription (`macgibbon_sm`)** | Literature-sourced weights & $5.34\times 10^{25}\text{ g}^3/\text{s}$ normalization | Pure-photon baseline (`schwarzschild_photon`); Legacy Option A2 (audit-flagged) | Exponential threshold proxy + $\Lambda_{\text{QCD}}=200\text{ MeV}$ differs from bare-quark Teukolsky spectra | Cell 2 `SM_MASSIVE_CHANNELS`, `BlackHoleLife_Benchmark/README.md` |
| **$u = M^3$ ODE transformation + `DOP853`** | Direct $dM/dt \propto -M^{-2}$ causes float64 step-size underflow near $M_{\text{Planck}}$ | Direct $M(t)$ integration (failed in Phase 1 initial test) | $du/dt$ remains finite at $M \to 0$; introduces $\sim 2\times 10^{-15}$ $u^{1/3}$ round-trip floor near $M_{\text{crit}}$ | Cell 4 `evolve_black_hole_mass` |
| **BlackHawk v3.0 as external benchmark only** | BlackHawk requires Linux/GCC and precomputed tables; `BlackHoleLife` is a lightweight Python ODE framework | Making BlackHawk the runtime engine (rejected to preserve standalone Python portability) | Allows independent normalization & regime cross-checks without runtime coupling | `BlackHoleLife_Benchmark/README.md`, `BlackHawk_Audit_Package/` |
| **Isolation of technosignature layer** | Rule-based anomaly flags are heuristic and unvalidated for peer-reviewed astrophysics claims | Keeping `analyze_bh` as primary output (rejected) | Primary engine stays strictly physical while preserving backward compatibility | Cell 5 `analyze_bh` |

---

## Part IV — Computational Engine Architecture (`black_hole_life_updated.ipynb`)

- **Cell 0 (Markdown)**: Project title, Hawking/Bondi equations, scope statement, and link to `BlackHoleLife_Benchmark/README.md`.
- **Cell 1 (Code — Constants, 19 lines)**: Imports `math`, `numpy`, `scipy.integrate.solve_ivp`; defines CODATA SI constants (`hbar`, `c`, `G`, `kB`, `Msun`, `year_sec = 3.15576e7`, `eV_to_J`, `pi`, `M_planck`, `m_p`, `sigma_T`).
- **Cell 2 (Code — Hawking Physics, 298 lines)**:
  - Input validators: `_validate_positive_finite`, `_validate_spin`.
  - Core functions: `hawking_temperature_K`, `hawking_power`, `macgibbon_page_factor`, `hawking_mass_loss_rate_kg_s`, `hawking_base_lifetime_seconds`, `corrected_lifetime_years`.
  - Constants/tables: `MACGIBBON_ALPHA0_KG3_S = 5.34e16`, `LAMBDA_QCD_EV = 200e6`, `SM_MASSIVE_CHANNELS` (15 entries with `W+-_T/L` and `Z0_T/L`).
  - Legacy heuristics (isolated): `HEURISTIC_PARTICLES`, `species_activation_factor`, `effective_emissivity_scale`, `spin_correction_factor`.
- **Cell 3 (Code — Accretion Utilities, 76 lines)**: `_validate_eta`, `implied_accretion_rate`, `bondi_rate`, `accretion_luminosity_from_dotM`, `bh_mass_growth_rate_from_dotM`, `eddington_luminosity_W`, `eddington_accretion_rate_kg_s`.
- **Cell 4 (Code — Mass Evolution & Equilibrium, 230 lines)**: `net_mass_change_rate_kg_s`, `critical_equilibrium_mass_kg` (closed-form + `brentq`), `evolve_black_hole_mass` ($u=M^3$ `DOP853` solver with `event_evaporated` and `event_max_mass`).
- **Cell 5 (Code — Legacy Wrapper, 161 lines)**: `analyze_bh`, `run_interactive` (not called on import).
- **Cell 6 (Code — Phase 1 Validation, 129 lines)**: `run_validation_suite(verbose=True)` (7 tests).
- **Cell 7 (Code — Sensitivity Analysis, 61 lines)**: `run_sensitivity_analysis()` across ISM phases, $M_0$, $\rho$, $c_s$, $\eta$.
- **Cell 8 (Code — Phase 2 Benchmark & Regression, 130 lines)**: `run_hawking_benchmark()`, `run_phase2_regression_tests(verbose=True)` (8 tests), and `if __name__ == "__main__":` entrypoint.

---

## Part V — Numerical Methods and Computational Implementation

1. **ODE Integration (`evolve_black_hole_mass`)**:
   - State variable: $u = M^3$, $u_0 = M_0^3$, $u_{\min} = M_{\min}^3$, $u_{\max} = M_{\max}^3$ where $M_{\min} = \min(M_{\text{Planck}}, 10^{-6} M_0)$ and $M_{\max} = 10^6 M_0$ by default.
   - Solver: `scipy.integrate.solve_ivp(..., method="DOP853", rtol=1e-10, atol=max(1e-12 * u_min, 1e-15 * u0))`.
   - Terminal events: `event_evaporated` ($u - u_{\min} = 0$, direction `-1`) and `event_max_mass` ($u - u_{\max} = 0$, direction `+1`).
2. **Lifetime Quadrature (`corrected_lifetime_years(..., mode="macgibbon_sm")`)**:
   - Integrates $[M_{\min}^3, \min(M_{\text{kg}}, 10^{16}\text{ kg})^3]$ via `scipy.integrate.quad(..., epsabs=0.0, epsrel=1e-11, limit=200)` plus analytic tail $(M_{\text{kg}}^3 - M_{\text{split}}^3)/(3 C_{\text{SM},0})$ for $M_{\text{kg}} > 10^{16}\text{ kg}$.
3. **Equilibrium Root-Finding (`critical_equilibrium_mass_kg(..., emission_model="macgibbon_sm")`)**:
   - Brackets from $0.9999 \, M_{\text{low}}$ (massless limit) upwards until `net_mass_change_rate_kg_s > 0`, then solves in $\ln M$ via `scipy.optimize.brentq(..., xtol=1e-14, rtol=1e-14)`.
4. **Known Numerical Limitations**:
   - `quad` in $u = M^3$ emits `IntegrationWarning` at extreme dynamic ranges ($10^{14}\text{--}10^{16}\text{ kg}$ or $10^{-9}\text{ kg}$) due to $>65$-order-of-magnitude $u$-span compression (`2.619e-7` relative difference at $10^{14}\text{ kg}$ vs. $\ln M$).
   - Cube-root recovery $u^{1/3}$ introduces $\sim 2\times 10^{-15}$ float64 noise when $|\Delta M / M_0| < 10^{-15}$.

---

## Part VI — Testing, Validation and Debugging History

### 1. Phase 1 Validation Suite (`7 / 7 PASS`)
1. `kerr_temperature_limits_and_bounds`: `rel_diff(a=1e-12 vs 0) = 0.000e+00`, `T(a=1) = 0.0 K`, `bounds_enforced = True`.
2. `dimensional_and_equilibrium_consistency`: `power_rel_err = 1.674e-16`, `M_crit = 9.418e+16 kg`, `net_rel_err_at_Mcrit = 2.155e-16`.
3. `no_accretion_schwarzschild_baseline`: `tau_rel_err = 9.511e-16`, `max_M(t)_rel_err = 1.808e-15`.
4. `accretion_only_analytic_bondi_limit`: `max_M(t)_rel_err = 6.863e-11` (`M_final/M0 = 2.000000`).
5. `reference_pbh_lifetime_order_of_magnitude`: Pure-photon `tau_0(5e11 kg) = 3.332e+11 yr`.
6. `numerical_convergence_tolerance`: `|tau(1e-8) - tau(1e-11)| / tau(1e-11) = 3.804e-16`.
7. `audit_legacy_option_a2_artifact_detected`: Legacy Option A2 gives `tau_corr/tau0 = 5.69x` at `4.3e6 Msun`.

### 2. Phase 2 Regression Suite (`8 / 8 PASS`)
1. `macgibbon_sm_massless_limit`: `f_SM(1e18 kg) = 1.000000000000`, `SM/SB ratio = 13.475188`.
2. `macgibbon_sm_high_temp_saturation`: `f_SM(1e5 kg) = 15.3149`.
3. `macgibbon_sm_pbh_universe_lifetime`: `tau_SM(5e11 kg) = 8.3945e+09 yr` (`status = evaporated`).
4. `macgibbon_sm_solver_convergence`: `|tau(1e-7) - tau(1e-10)| / tau(1e-10) = 2.464e-09`.
5. `accretion_utilities_regression`: `bondi_rate(10 Msun) = 2.213e+10 kg/s`, `L_Edd = 1.257e+32 W`.
6. `wz_longitudinal_mode_accounting`: `W(4T+2L)=6 dof, Z(2T+1L)=3 dof, W/Z weight_sum=1.161, f_SM(1e5 kg)=15.3149`.
7. `macgibbon_sm_critical_mass_consistency`: `M_crit_SM = 1.8043e+17 kg`, `net_rel_err_at_Mcrit = 5.178e-14`.
8. `corrected_lifetime_emission_model_alignment`: `tau_SM(5e11 kg) = 8.3945e+09 yr` vs. ODE `8.3945e+09 yr` (`rel_diff = 8.832e-12`).

### 3. Fresh Sequential Notebook Execution
Executed Cells 1–8 sequentially in a clean Python `3.13.14` (`numpy 2.3.1`, `scipy 1.17.1`) namespace: **`1.326 s`**, **`0` errors**, **`0` warnings**.

### 4. Debugging & Correction Chronology

| Issue | Discovery | Investigation | Correction / Action | Verification | Status |
|---|---|---|---|---|---|
| Missing factor of 2 in Kerr $T_H$ | Phase 1 code audit | `sqrt(s)/(1+sqrt(s)) -> 0.5` at $a_* \to 0$ | Added factor `2.0 * sqrt_s` + spin bounds | `rel_diff(a=1e-12 vs 0) = 0.0` | **Resolved** |
| Option A2 `(T_K/1e11)**0.05` artifact | Phase 1 emissivity audit | Inflated $4.3\times 10^6 M_\odot$ lifetime by `5.69x` | Disabled in default `schwarzschild_baseline` | `audit_legacy_option_a2_artifact_detected` PASS | **Resolved** |
| `DOP853` step-size underflow near $M_{\text{Planck}}$ | Phase 1 initial ODE test | $dM/dt \propto -M^{-2}$ blows up; `dt < float64 ULP` | Transformed ODE to $u = M^3$ + scaled `atol` | `tau_rel_err = 9.511e-16` | **Resolved** |
| $W^\pm/Z^0$ longitudinal modes weighted as `0.060` | Phase 2 internal audit | High-$T$ `f_SM` was `14.6941` instead of `~15.32` | Split `W+-_T/L` and `Z0_T/L` (`0.267` for L) | `wz_longitudinal_mode_accounting` PASS (`15.3149`) | **Resolved** |
| `critical_equilibrium_mass_kg` ignored `emission_model` | Release audit | `M_crit_SM` had `92.58%` net-rate imbalance | Added `brentq` solver for `macgibbon_sm` | `M_crit_SM = 1.8043e17 kg`, `res = 5.178e-14` | **Resolved** |
| `corrected_lifetime_years` lacked `macgibbon_sm` | Phase 4 Task 1 audit | Raised `ValueError` for `mode="macgibbon_sm"` | Added `quad` + analytic tail above `1e16 kg` | `rel_diff = 8.832e-12` vs. ODE | **Resolved** |
| `quad` `IntegrationWarning` at $10^{14}\text{--}10^{16}\text{ kg}$ | Split-boundary check | $u=M^3$ spans $>65$ decades; $\ln M$ comparison gave `2.619e-7` at $10^{14}\text{ kg}$ | Documented as low-severity; no code change needed | Verified harmless vs. model uncertainty | **Documented** |

---

## Part VII — BlackHawk v3.0 Benchmarking

BlackHawk v3.0 (Kali Linux x86_64, GCC 14.2.0) was used strictly as an **external reference tool** (`metric = 0`, $a_* = 0, Q = 0$, `BH_number = 1`, `primary_only = 1`, `grav = 0`, `add_DM = 0`).

- **Source-Level Normalization (`PASS`)**: Verified in `BlackHawk_Audit_Package/src/` (`include.h`, `spectrum.c`, `primary.c`) that for `spectrum_choice = 0`, `spec_table = 1/dens_conversion` and `rate_conversion` cancel `1e-100 * leng_conversion^3`, yielding single-BH $\text{GeV}^{-1}\text{s}^{-1}$ units.
- **Benchmark 1 ($10^{18}\text{ g}$ Instantaneous, `Emin = 1e-8 GeV`, `Emax = 1e-2 GeV` — Primary)**:
  - Integrated power: `2.99625699e13 GeV/s` (`4.80053293e3 W`).
  - Mass-loss rate: `5.34131323e-11 g/s` (`+0.0246%` vs. $f=1$ reference `5.34e-11 g/s`; `~0.1465%` above the clipped historical run).
  - *Footnote (Clipped Historical Run)*: The earlier `benchmark_summary.csv` run at $10^{18}\text{ g}$ used `Emin = 1e-5 GeV` ($\text{Emin}/T_H \approx 0.945$), clipping the low-energy spectrum to `2.99186458e13 GeV/s` (`5.33348307e-11 g/s`, `f_proxy = 0.99878`).
- **High-Mass Spectral Truncation (`1e8 g` and `1e11 g`)**:
  - Verified from `benchmark_summary.csv` and `parameters_1e8g_extended.txt` / `parameters_1e11g_extended.txt` that the historical $10^8\text{ g}$ (`Emax = 1e6 GeV`, $T_H = 1.058\times 10^5\text{ GeV}$) and $10^{11}\text{ g}$ (`Emax = 1e3 GeV`, $T_H = 105.8\text{ GeV}$) runs both terminate at $E_{\max}/T_H = 9.4518$. Consequently, these two historical runs represent spectrally truncated contributions rather than complete upper-tail totals.
- **Benchmark 2 ($5\times 10^{14}\text{ g}$ `BlackHawk_tot.x`)**:
  - Completed `740` iterations with monotonically decreasing $M(t)$; direct initial $dM/dt$ extraction from `life_evolutions.txt` was **not established** due to output floating-point precision.
- **QCD & Bare-Quark Prescription Difference**:
  - At $5\times 10^{14}\text{ g}$ and $10^{16}\text{ g}$, BlackHawk `primary_only = 1` (`f-proxy = 6.3748` and `4.2914`) exceeds `BlackHoleLife` (`2.3957` and `1.5037`) by `2.66x`–`2.85x`. `include.h` uses bare PDG current-quark masses (`m_up = 2.2 MeV`, `m_down = 4.7 MeV`), whereas `macgibbon_sm` enforces $\Lambda_{\text{QCD}} = 200\text{ MeV}$. Quark-mass convention differences account for part of the discrepancy in the tested mass regime; residual differences remain and require further channel-resolved investigation.
- **Isolated QCD/Quark/Gluon Convention Sensitivity Ablation (`experiments/qcd_quark_ablation.py`, `experiments/publication_evidence/`)**:
  - Without modifying the frozen notebook, four modelling variants were evaluated at the 6 benchmark masses: **C** (frozen default, $\Lambda_{\text{QCD}} = 200\text{ MeV}$ floor), **A** (bare $u, d$ masses + $\Lambda_{\text{QCD}}$ gluon floor), **B** (bare masses for all 6 quarks + $\Lambda_{\text{QCD}}$ gluon floor), and **D** (Variant B + massless gluon activation).
  - **Six-Mass $f_{\text{SM}}$ Results**:
    - $10^8\text{ g}$ ($kT = 1.057\times 10^8\text{ MeV}$): `C=15.3149`, `A=15.3149`, `B=15.3149`, `D=15.3149` (`0.00%` relative difference).
    - $10^{11}\text{ g}$ ($kT = 1.057\times 10^5\text{ MeV}$): `C=14.3703`, `A=14.3719` (`+0.01%`), `B=14.3723` (`+0.01%`), `D=14.3726` (`+0.02%`).
    - $10^{13}\text{ g}$ ($kT = 1.057\times 10^3\text{ MeV}$): `C=10.2026`, `A=10.3565` (`+1.51%`), `B=10.3978` (`+1.91%`), `D=10.4293` (`+2.22%`).
    - $5\times 10^{14}\text{ g}$ ($kT = 21.15\text{ MeV}$): `C=2.3957`, `A=5.3457` (`+123.14%`), `B=5.7516` (`+140.08%`), `D=6.5305` (`+172.60%`).
    - $10^{16}\text{ g}$ ($kT = 1.057\text{ MeV}$): `C=1.5037`, `A=3.0966` (`+105.94%`), `B=3.0966` (`+105.94%`), `D=4.0566` (`+169.79%`).
    - $10^{18}\text{ g}$ ($kT = 1.057\times 10^{-2}\text{ MeV}$): `C=1.0000`, `A=1.0000` (`0.00%`), `B=1.0000` (`0.00%`), `D=1.9600` (`+96.00%`).
  - **Gluon Accounting & BlackHawk Comparison**:
    - `SM_MASSIVE_CHANNELS` represents gluons once (`('gluons', 16, 0.06, 200000000.0, 5.67)` $\to \text{dof}\times w = 0.9600$, no double counting).
    - Historical `channel_power_fractions.csv` shows BlackHawk gluon power fraction drops from `8.0569%` ($10^{13}\text{ g}$) and `0.7868%` ($5\times 10^{14}\text{ g}$) to `1.2208e-75` ($10^{16}\text{ g}$) and `0.0000%` ($10^{18}\text{ g}$).
    - Comparing Variant D against BlackHawk `f-proxy` gives `-12.85%` at $10^{13}\text{ g}$ (`10.4293` vs `11.9669`), `+2.44%` at $5\times 10^{14}\text{ g}$ (`6.5305` vs `6.3748`), `-5.47%` at $10^{16}\text{ g}$ (`4.0566` vs `4.2914`), and `+96.24%` at $10^{18}\text{ g}$ (`1.9600` vs `0.9988`). Because BlackHawk suppresses gluons at $10^{16}\text{ g}$ and $10^{18}\text{ g}$, Variant D's apparent proximity at $10^{16}\text{ g}$ is a coincidental cancellation exposed at $10^{18}\text{ g}$. Variant D remains experimental, and its apparent agreement at selected masses does not constitute physical validation.
  - **Publication Evidence Package (`experiments/publication_evidence/`)**: Generated 5 full-precision CSVs (`ablation_results.csv`, `relative_sensitivity.csv`, `blackhawk_comparison.csv`, `gluon_fraction.csv`, `summary_metrics.csv`), 4 300-DPI figures (`fig1_convention_sensitivity.png`–`fig4_gluon_power_fractions.png`), and provenance/validation docs (`9/9` checks PASS).
- **Channel-Resolved BlackHawk vs. Variant B Residual Analysis (`experiments/channel_resolved_analysis/`)**:
  - Audited `BlackHawk_inst.c` degrees of freedom (`dof`), antiparticle/color/polarization accounting, and `analyze_blackhawk_v2.py` normalization against `SM_MASSIVE_CHANNELS`.
  - **Normalization Audit (`5/5 PASS`)**: Channel fractions sum to `1.0` (`max_err = 2.22e-16`), and BlackHawk's `photon + neutrinos` baseline equals `1.000246` (`+0.0246%` vs `1.0`) at `1e13 g`, `5e14 g`, and `1e16 g`.
  - **Residual Decomposition (`Variant B - BlackHawk`)**:
    - $10^{13}\text{ g}$ (`-1.5691` / `-13.11%`): quarks `-1.2783` (`bottom` `-0.5839`, `charm` `-0.4883`), leptons `-0.2549` (`tau` `-0.2039`), gluons `-0.0357`.
    - $5\times 10^{14}\text{ g}$ (`-0.6232` / `-9.78%`): quarks `-0.6412` (`strange` `-0.3964`), leptons `-0.1127`, partially offset by gluons `+0.1309` (`0.1811` vs `0.0502`).
    - $10^{16}\text{ g}$ (`-1.1947` / `-27.84%`): quarks `-1.1117` (`up` `-0.6771`, `down` `-0.4346`), leptons `-0.0828` (`electron` `-0.0828`), gluons `0.0000`.
- **PBH Integrated Lifetime Sensitivity (`experiments/lifetime_sensitivity/`)**:
  - Propagated Variants C, A, B, D and piecewise PCHIP BlackHawk interpolation (`BH_interp`) across $M_0 \in [10^8, 10^{18}]\text{ g}$ using breakpoint-guided `quad` ($\text{epsrel}=10^{-12}$) cross-checked against `DOP853` ODE ($\text{rtol}=10^{-11}$, agreement `1.029e-12`).
  - **Key Lifetime Shifts (`Variant B` vs. `Variant C`)**: `-52.035%` at $5\times 10^{14}\text{ g}$ (`8.395 Gyr` $\to$ `4.026 Gyr`; `BH_interp = 3.682 Gyr`), `-63.506%` at $10^{15}\text{ g}$, peaking at **`-65.592%`** at $2\times 10^{15}\text{ g}$ (`9.766e11` $\to$ `3.360e11 yr`), and `-55.693%` at $10^{16}\text{ g}$, before converging to `-0.004%` at $10^{18}\text{ g}$. (These reflect emission-prescription sensitivity, not physical lifetime uncertainty.)
- **Asymptotic Normalization (`15.316` vs. `~15.35`) & Full Validation (`research_audit/`)**:
  - Exact arithmetic sum of `SM_MASSIVE_CHANNELS` + `1.0` baseline is `15.316`, within `0.22%` of Carr et al. (2010)'s `~15.35` (`0.034` difference bounded by spin-weight rounding and graviton conventions).
  - Comprehensive isolated validation suite (`experiments/run_full_validation.py`): **`14 / 14 PASS`** (`7/7` Phase 1, `8/8` Phase 2, `M_crit_SM = 1.804344e17 kg`, `DOP853` vs `quad` `1.029e-12`).

---

## Part VIII — Scientific Scope, Limitations and Claims

- **What BlackHoleLife Currently Demonstrates**: Exact Kerr $T_H(M, a_*)$ limits; machine-precision Schwarzschild & Bondi analytical limits; internal consistency across `hawking_mass_loss_rate_kg_s`, `critical_equilibrium_mass_kg`, `corrected_lifetime_years`, and `evolve_black_hole_mass`; and benchmark-specific normalization & asymptotic ($f \approx 1$) agreement with BlackHawk v3.0 at $10^{18}\text{ g}$.
- **What It Does NOT Demonstrate**: Coupled Kerr $(M(t), a_*(t))$ spin evolution; universal full-spectrum validation against BlackHawk across intermediate QCD regimes; realistic disk/feedback-regulated or Eddington-capped accretion; or observational technosignature detection.
- **Defensible Claims vs. Claims to Avoid**: Restrict manuscript claims to Schwarzschild baseline mass evolution, sensitivity to ISM parameters, and transparent comparison with BlackHawk's bare-quark primary spectra.

---

## Part IX — Reproducibility and Project Freeze

- **Snapshot Designation**: `v0.2-research-freeze` (`2026-11-26`) — a **research freeze** for manuscript preparation, *not* a formal production software release.
- **Notebook SHA-256**: `c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e`.
- **Environment**: Python `3.13.14`, `numpy 2.3.1`, `scipy 1.17.1` (`1.326 s` clean sequential run). External BlackHawk re-execution requires Linux/GCC.

---

## Part X — Backend Development (`backend/`)

Implemented as a read-only FastAPI (`0.129.0`) adapter loading `black_hole_life_updated.ipynb` once at startup via `notebook_loader.py` into `{"__name__": "blackholelife_engine"}` with SHA-256 provenance, `schemas.py` (`inf`/`nan` $\to$ `null` + boolean flags), `benchmark_reader.py`, restricted localhost CORS (`localhost:5173`, `127.0.0.1:5173`), and `ValueError` handling:

- **Phase 2 Core Endpoints (5 endpoints, `8/8` tests initially)**:
  1. `GET /api/health`
  2. `POST /api/hawking/properties`
  3. `POST /api/evolution/simulate` (`max_points <= 500`, `t_eval=None`)
  4. `POST /api/models/compare` (`<= 100` masses)
  5. `GET /api/validation/run`
- **Phase 7 & 8 Thin Adapter Additions (+2 endpoints, total `10/10` `pytest` tests passing in `1.69 s`)**:
  6. `POST /api/equilibrium/analyze`
  7. `POST /api/accretion/analyze`

---

## Part XI — Frontend: BlackHoleLife Observatory (`frontend/`)

Built with **React 19.3.1**, **TypeScript ~7.0.2**, **Vite 8.4.0**, **Tailwind CSS 4.3.5**, **Plotly.js (`plotly.js-dist-min`)**, **Framer Motion**, and **Lucide React** in a dark navy/charcoal observatory aesthetic (`#060A14` / `#0B1120`, cyan/violet accents).

| Page / Module | Backend Endpoint | Status | Notes / Limitations |
|---|---|---|---|
| **Overview** | `GET /api/health`, `/api/validation/run` | **Implemented** | Shows snapshot, copyable SHA-256, live pass counts, scope |
| **Simulation Lab** | `POST /api/evolution/simulate` | **Implemented** | `kg`/`g`/`M☉` & `years`/`seconds`, ISM presets, Plotly $M(t)$ |
| **Mass Evolution** | Shared `Simulation Lab` state | **Implemented** | Dedicated trajectory & summary view |
| **Hawking Properties** | `POST /api/hawking/properties` | **Implemented** | Kerr `T_K`, Schwarzschild `dM/dt` & $\tau$, thermal/$f_{\text{SM}}$ bars |
| **Model Comparison** | `POST /api/models/compare` | **Implemented** | Log grid/custom list (`<= 100`), Plotly + data table |
| **Equilibrium Analysis** | `POST /api/equilibrium/analyze` | **Implemented** | `M_crit` + Hawking-vs-Bondi Plotly crossover |
| **Accretion Lab** | `POST /api/accretion/analyze` | **Implemented** | Sign-separated rates, Eddington ref. warning, Plotly bar chart |
| **Validation & Benchmarks** | `GET /api/validation/run` | **Implemented (Partial)** | Live 7/7 + 8/8 suites; archived BlackHawk CSVs show *API Endpoint Unavailable* |

*(Note: Automated Chrome screenshots could not be captured during frontend phases because Chrome DevTools remote debugging `DevToolsActivePort` was not enabled.)*

---

## Part XII — User Input, Units and Conversion

Frontend conversions in `frontend/src/utils/units.ts` match `black_hole_life_updated.ipynb` Cell 1 exactly:
- **Mass**: `1 g = 1e-3 kg`, `1 M☉ = 1.98847e30 kg` (`SOLAR_MASS_KG = 1.98847e30`).
- **Time**: `1 Julian year = 3.15576e7 s` (`JULIAN_YEAR_SEC = 3.15576e7`).
- **API Canonical Units**: `M_kg` $[\text{kg}]$, `t_max_yr` $[\text{yr}]$, `rho` $[\text{kg/m}^3]$, `cs` $[\text{m/s}]$, `T_K` $[\text{K}]$, `P` $[\text{W}]$, `dM/dt` $[\text{kg/s}]$.

---

## Part XIII — Project Structure (Verified Filesystem)

- **Root**: `black_hole_life_updated.ipynb`, `black_hole_life_updated.ipynb.bak`, `black_hole_life_updated.phase1.bak.ipynb`, `BlackHoleLife_Scientific_Scope_and_Limitations.md`, `BlackHoleLife_Reproducibility_Audit.md`, `BlackHoleLife_Release_Freeze_Summary.md`, `BlackHoleLife_Frontend_Architecture.md`, `BlackHoleLife_Final_Project_Report.pdf`, `BlackHoleLife_Complete_Research_Handnotes.md`.
- **`BlackHoleLife_Benchmark/`**: `README.md`, `benchmark_snapshot/` (`analyze_blackhawk_v2.py`, `benchmark_summary.csv`, `channel_power_fractions.csv`, `mdot_vs_mass.png`, `parameters*.txt`), `verify_configs/` (`params_verify_tot_5e14g.txt`, `params_verify_inst_1e18g_lowEmin.txt`).
- **`BlackHawk_Audit_Package/`**: BlackHawk v3.0 C source (`BlackHawk_inst.c`, `BlackHawk_tot.c`, `src/`), `manuals/`, `results/benchmark_*`.
- **`backend/`**: `__init__.py`, `main.py`, `notebook_loader.py`, `schemas.py`, `benchmark_reader.py`, `tests/test_api.py`.
- **`frontend/`**: `package.json`, `vite.config.ts`, `index.html`, `src/` (`api/`, `components/`, `pages/`, `types/`, `utils/`).
- **`experiments/`**: `qcd_quark_ablation.py`, `generate_publication_evidence.py`, `run_full_validation.py`, `publication_evidence/` (5 CSVs, 4 300-DPI PNG figures, docs), `channel_resolved_analysis/` (3 CSVs, docs, 1 PNG), and `lifetime_sensitivity/` (`run_lifetime_sensitivity.py`, 2 CSVs, `validation_log.txt`, `fig_lifetime_sensitivity.png`).
- **`research_audit/`**: `project_inventory.md`, `literature_audit.md`, `novelty_assessment.md`, `lifetime_sensitivity_report.md`, `validation_report.md`, `channel_audit_report.md`, `normalization_audit.md`, `OJAp_readiness_report.md`, `execution_log.md`.
- **`manuscript/`**: OJAp `openjournal.cls` template, `main.tex`, `references.bib` (9 verified references), `figs/` (6 PNGs), `manuscript_revision_log.md`, `scientific_claim_audit.md`, `submission_checklist.md`.

---

## Part XIV — Chronological Development Timeline

| Phase / Date | Objective | Work Performed | Outcome | Evidence |
|---|---|---|---|---|
| **Prototype (Pre-2026-11-26)** | Initial Hawking + technosignature script | 308-line Colab notebook (`Option A2`) | Working prototype with heuristic/Kerr bugs | `black_hole_life_updated.ipynb.bak` |
| **Phase 1 (2026-11-26)** | Physics repair, $u=M^3$ ODE, Bondi | Fixed Kerr $2\times$ bug, isolated A2, added `solve_ivp` | 7/7 validation PASS, ISM sensitivity | `black_hole_life_updated.phase1.bak.ipynb` |
| **Phase 2 Initial (2026-11-26)** | Sourced SM emission & W/Z audit | Added `macgibbon_sm`, audited & fixed $W/Z$ L-modes | Initial 6/6 regression PASS, `f_SM(1e5)=15.3149` | `black_hole_life_updated.ipynb` |
| **BlackHawk Benchmark (2026-11-26)** | External reference check (Kali) | 6-mass runs, `src/` normalization audit, `1e18 g` `Emin=1e-8` | `5.3413e-11 g/s` (`+0.0246%` vs $f=1$) | `BlackHoleLife_Benchmark/README.md` |
| **P2 & Phase 4 Task 1 (2026-11-26)** | `M_crit` & lifetime API alignment | `brentq` $M_{\text{crit}}$, `quad` lifetime, boundary check | Expanded 8/8 Phase 2 PASS, `rel_diff=8.832e-12` | `black_hole_life_updated.ipynb` |
| **Release Freeze (2026-11-26)** | Scope, reproducibility & freeze | Sequential run (`1.326 s`), PDF & freeze docs | `v0.2-research-freeze` established | `BlackHoleLife_Release_Freeze_Summary.md` |
| **Frontend Phases 1–8 (2026-11-26)** | Backend adapter & Observatory UI | FastAPI (7 endpoints, `10/10` pytest) + React/Plotly (8 pages) | Production build PASS (`1.88 s`) | `backend/`, `frontend/` |
| **QCD/Gluon Sensitivity Evidence (2026-11-27)** | Convention sensitivity & publication package | Isolated 4-variant ablation (`C, A, B, D`), gluon audit, 4 figures & 5 CSVs | `9/9` validation PASS; freeze intact | `experiments/publication_evidence/` |
| **Channel-Resolved Analysis (2026-11-27)** | Residual audit (BlackHawk vs. Variant B) | `dof` & normalization audit (`1e13, 5e14, 1e16 g`), sector residuals | `5/5` validation PASS; `gamma+nu = 1.00025` | `experiments/channel_resolved_analysis/` |
| **Lifetime Sensitivity & Validation (2026-11-27)** | Integrated PBH $\tau(M_0)$ & 14-check suite | 16-mass `quad` + `DOP853` runs, `5.34e25` Page (1976) audit, `15.316` vs `15.35` | `-65.59%` peak at `2e15 g`; `14/14` PASS | `experiments/lifetime_sensitivity/`, `research_audit/` |
| **OJAp Manuscript & Polish (2026-11-27)** | Open Journal of Astrophysics submission prep | `openjournal.cls` migration, `Auffinger2023`, AI disclosure, Table 2/3 layout fixes | `9/9` cites, `6/6` figs; ready for TeX build | `manuscript/main.tex`, `references.bib` |

---

## Part XV — Current Research Status

- **Completed**: Frozen Schwarzschild + `macgibbon_sm` + Bondi engine (`7/7` + `8/8` PASS), isolated 4-variant ablation (`9/9` PASS), channel-resolved BlackHawk comparison (`5/5` PASS), PBH integrated lifetime sensitivity (`-52.03%` at $5\times 10^{14}\text{ g}$, `-65.59%` peak at $2\times 10^{15}\text{ g}$), `5.34e25` ($\gamma + 3\nu$, no gravitons) normalization resolution, comprehensive validation (`14/14` PASS), OJAp `openjournal.cls` manuscript + 9-reference bibliography + 6 figures + AI disclosure, FastAPI backend (`10/10` PASS), React/Plotly Observatory (`8/8` modules).
- **Partially Completed**: `BlackHawk_tot.x` $5\times 10^{14}\text{ g}$ lifetime cross-check (740 iterations completed, initial $dM/dt$ precision-limited); Validation & Benchmarks UI page (archived CSV endpoint not exposed).
- **Not Implemented**: Coupled Kerr $(M(t), a_*(t))$ evolution, Eddington-capped ODE integration, time-varying $(\rho(t), c_s(t))$, per-energy Teukolsky $\Gamma_s(E,M)$ decomposition of the remaining `9.8–27.8%` Variant B residual.
- **Scientific Maturity & Manuscript Readiness**: OJAp manuscript (`manuscript/main.tex`) is drafted, verified (`9/9` citations, `6/6` figures), and polished; awaiting final Overleaf / TeX Live compilation check and arXiv / OJAp upload.

---

## Part XVI — Next Research Steps (Submission & Future Extensions)

1. **Immediate Submission Tasks**:
   - Compile `manuscript/main.tex` + `references.bib` in Overleaf / TeX Live, verify zero `Overfull \hbox` on Table 2 and clean 5-page flow, and package `main.bbl` for arXiv / OJAp submission.
2. **Future Research Extensions (Post-Manuscript / Next Version)**:
   - Coupled Kerr $(M(t), a_*(t))$ integration using tabulated BlackHawk `f(M, a*)` and `g(M, a*)`.
   - Eddington-limited and time-varying environmental accretion.
   - Decoupled observational technosignature/anomaly analysis layer.

---

## Glossary
- **Bondi Accretion**: Spherically symmetric, steady-state hydrodynamic accretion onto a point mass from a uniform ambient medium.
- **Critical Equilibrium Mass ($M_{\text{crit}}$)**: Unstable crossover mass where Hawking mass loss equals net Bondi accretion growth.
- **Page Factor ($f(M)$)**: Dimensionless multiplier accounting for active particle species and greybody transmission probabilities in Hawking evaporation.
- **Stefan–Boltzmann Baseline**: Pure-photon geometric-optics Hawking emission limit ($\alpha_{\text{SB}} = 1/(15360\pi)$).

## List of Abbreviations
- **BH**: Black Hole | **PBH**: Primordial Black Hole | **SM**: Standard Model | **QCD**: Quantum Chromodynamics
- **HIM / WIM / CNM**: Hot Ionized / Warm Ionized / Cold Neutral Medium
- **ODE**: Ordinary Differential Equation | **DOP853**: 8th-order Dormand–Prince Runge–Kutta solver
- **CORS**: Cross-Origin Resource Sharing | **SHA-256**: Secure Hash Algorithm 256-bit
