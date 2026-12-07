# Literature Verification & Audit

**Audit Date**: 2026-11-27  
**Scope**: Verification of primary Hawking evaporation, QCD jet fragmentation, Page-factor `f(M)` normalization, and BlackHawk v3.0 references used in the BlackHoleLife manuscript.

---

## 1. Search Log
- `search_web`: `"MacGibbon" "Phys. Rev. D 44, 376" 1991` — verified bibliographic metadata, DOI, lifetime-integrated scope, $\Lambda_{\text{QCD}} \sim 200\text{ MeV}$, and $M_* \sim 10^{14}\text{ g}$ context.
- `search_web`: `"MacGibbon" "Webber" 1990 "Phys. Rev. D 41" 3052` — verified instantaneous spectrum + Monte Carlo QCD jet fragmentation scope.
- `search_web`: `"Carr" "Kohri" "Sendouda" "Yokoyama" 2010 "Phys. Rev. D 81" 104019` — verified $f(M) \approx 15.35$ high-temperature asymptote and neutral (`0.147`) vs. charged (`0.142`) spin-$1/2$ weights.
- `search_web`: `"BlackHawk" "Arbey" "Auffinger" "Eur. Phys. J. C" 2019 2021` — verified BlackHawk v1.0 (`2019`) and v2.0 (`2021`) citations and arXiv IDs; v3.0 C source verified directly in `BlackHawk_Audit_Package/`.
- `search_web`: `"Don N. Page" 1976 "Phys. Rev. D 13, 198"` and `"S. W. Hawking" 1974 / 1975` — verified DOIs and publication details.

---

## 2. Primary Source Audits

### A. Hawking (1974, 1975)
- **Citation 1**: S. W. Hawking, *"Black hole explosions?"*, *Nature* **248**, 30–31 (1974), DOI: `10.1038/248030a0`.
- **Citation 2**: S. W. Hawking, *"Particle creation by black holes"*, *Commun. Math. Phys.* **43**, 199–220 (1975), DOI: `10.1007/BF02345020`.
- **Verified**: Foundational derivation of thermal black hole emission and temperature $T_H \propto M^{-1}$.
- **Manuscript Citation**: **Yes** (Introduction & Methods).

### B. Page (1976)
- **Citation**: D. N. Page, *"Particle emission rates from a black hole: Massless particles from an uncharged, nonrotating hole"*, *Phys. Rev. D* **13**, 198 (1976), DOI: `10.1103/PhysRevD.13.198`.
- **Verified**: Massless-particle Schwarzschild emission rates and spin-dependent greybody transmission factors.
- **Limitation / Guardrail**: Page (1976) does **not** introduce the $\Lambda_{\text{QCD}} = 200\text{ MeV}$ quark/gluon floor; the manuscript must attribute the 200 MeV floor to phenomenological QCD-jet / confinement prescriptions (MacGibbon 1991 / BlackHoleLife implementation) rather than Page (1976).
- **Manuscript Citation**: **Yes**.

### C. MacGibbon & Webber (1990)
- **Citation**: J. H. MacGibbon and B. R. Webber, *"Quark- and gluon-jet emission from primordial black holes: The instantaneous spectra"*, *Phys. Rev. D* **41**, 3052 (1990).
- **Verified**: Models **instantaneous** emission of fundamental quarks and gluons above $T_H \gtrsim \Lambda_{\text{QCD}}$, convolved with Monte Carlo QCD jet fragmentation into secondary hadrons, photons, leptons, and neutrinos.
- **Relevance**: Directly supports the distinction between **primary** spectra (compared here against BlackHawk `primary_only = 1`) and **secondary** hadronized spectra.
- **Manuscript Citation**: **Yes**.

### D. MacGibbon (1991)
- **Citation**: J. H. MacGibbon, *"Quark- and gluon-jet emission from primordial black holes. II. The emission over the black-hole lifetime"*, *Phys. Rev. D* **44**, 376 (1991), DOI: `10.1103/PhysRevD.44.376`.
- **Verified**: Computes **lifetime-integrated** emission and demonstrates how quark/gluon emission above $\Lambda_{\text{QCD}} \sim 200\text{ MeV}$ affects PBHs with $M \lesssim 10^{14}\text{ g}$ and the present-day expiring critical mass $M_*$.
- **Guardrail**: Do **not** cite MacGibbon (1991) lifetime-integrated spectra as instantaneous $dM/dt$ spectra; distinguish instantaneous $f_{\text{SM}}(M)$ from lifetime-integrated $\tau(M_0)$.
- **Manuscript Citation**: **Yes**.

### E. Carr, Kohri, Sendouda, & Yokoyama (2010)
- **Citation**: B. J. Carr, K. Kohri, Y. Sendouda, and J. Yokoyama, *"New cosmological constraints on primordial black holes"*, *Phys. Rev. D* **81**, 104019 (2010).
- **Verified**:
  - Defines $f(M)$ in $dM/dt \propto -f(M)/M^2$ normalized to the low-temperature massless baseline.
  - Uses spin-$1/2$ weights **`0.147`** for **neutral** fermions (neutrinos) and **`0.142`** for **charged** fermions (electrons, muons, taus, quarks).
  - High-temperature SM asymptote is reported as **$f(M) \approx 15.35$** (vs. `15.316` in BlackHoleLife; audited separately in `normalization_audit.md`).
- **Relevance**: Explains why `0.142` is used in `SM_MASSIVE_CHANNELS` for charged leptons and quarks while neutral neutrinos belong in the `1.0` massless baseline (`~0.880` vs `~0.120` photons).
- **Manuscript Citation**: **Yes**.

### F. BlackHawk v1.0 / v2.0 / v3.0 (Arbey & Auffinger 2019, 2021)
- **Citation 1**: A. Arbey and J. Auffinger, *"BlackHawk: A public code for calculating the Hawking evaporation spectra of any black hole distribution"*, *Eur. Phys. J. C* **79**, 693 (2019), `arXiv:1905.04268`.
- **Citation 2**: A. Arbey and J. Auffinger, *"Physics Beyond the Standard Model with BlackHawk v2.0"*, *Eur. Phys. J. C* **81**, 910 (2021), `arXiv:2108.02737`.
- **Verified in `BlackHawk_Audit_Package/src/`**:
  - Uses tabulated greybody factors $\Gamma(E, M, a_*)$ integrated over energy grids (`E_min` to `E_max`).
  - `include.h` uses bare PDG current-quark masses (`m_up = 2.2 MeV`, `m_down = 4.7 MeV`, `m_strange = 96 MeV`, `m_charm = 1.27 GeV`, `m_bottom = 4.18 GeV`, `m_top = 173.21 GeV`) and an effective gluon mass `m_gluon = 0.2 GeV` (`200 MeV`).
  - Historical benchmark runs used `metric = 0` (Schwarzschild), `grav = 0.`, `primary_only = 1`, `BH_number = 1`.
  - **Comparison Boundary**: BlackHawk `primary_only = 1` can be compared to `BlackHoleLife` only for Schwarzschild primary instantaneous power and derived mass-loss rates; `1e8 g` and `1e11 g` runs have `E_max / T_H = 9.4518` (upper-tail truncated), and `1e18 g` (`E_min = 1e-5 GeV`) has low-energy clipping (`~0.1465%` vs `E_min = 1e-8 GeV`).
- **Manuscript Citation**: **Yes**.
