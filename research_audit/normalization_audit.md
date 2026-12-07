# Asymptotic & QCD Normalization Audit

**Audit Date**: 2026-11-27  
**Target Comparison**: `BlackHoleLife` high-$T$ asymptote (`15.316`) vs. Carr et al. (2010) (`~15.35`), and the $\Lambda_{\text{QCD}} = 200\text{ MeV}$ floor.

---

## 1. Exact Arithmetic Decomposition of `15.316`
From `black_hole_life_updated.ipynb` Cell 2 (`SM_MASSIVE_CHANNELS`, taking $T_H \to \infty$ so $\exp(-m/(\beta_s k_B T_H)) \to 1$):

| Sector | Species | `dof` | Weight $f_s$ | Contribution |
|---|---|---:|---:|---:|
| Massless baseline | $\gamma + 3\nu$ (+ $g$?) | — | — | `1.000` |
| Charged leptons | $e^\pm, \mu^\pm, \tau^\pm$ | `3 * 4 = 12` | `0.142` | `1.704` |
| Quarks | $u, d, s, c, b, t$ | `6 * 12 = 72` | `0.142` | `10.224` |
| Gluons | $g$ | `16` | `0.060` | `0.960` |
| $W^\pm$ transverse | $W^\pm_T$ | `4` | `0.060` | `0.240` |
| $W^\pm$ longitudinal | $W^\pm_L$ | `2` | `0.267` | `0.534` |
| $Z^0$ transverse | $Z^0_T$ | `2` | `0.060` | `0.120` |
| $Z^0$ longitudinal | $Z^0_L$ | `1` | `0.267` | `0.267` |
| Higgs | $H^0$ | `1` | `0.267` | `0.267` |
| **Total** | | **118 massive + baseline** | | **`15.316`** |

---

## 2. Comparison with Carr et al. (2010) `~15.35`
- **Difference**: `15.35 - 15.316 = 0.034` (**`0.22%`** relative difference).
- **Verified Factors**:
  1. Carr et al. (2010) distinguishes neutral spin-$1/2$ (`0.147`) vs. charged spin-$1/2$ (`0.142`) weights.
  2. `BlackHoleLife`'s `1.000` baseline (`5.34e25 g^3/s`) is documented in the notebook docstring as including gravitons, yet BlackHawk (`grav = 0`, $\gamma + 3\nu$ only) already yields `1.000246` in `5.34e25` units (`+0.0246%` at `1e18 g`).
  3. A spin-2 graviton contribution (`~0.014–0.02` in Page 1976) plus minor rounding of the MacGibbon (1991) / Carr et al. (2010) spin weights (`f_{s=1/2,ch} = 0.142`, `f_{s=0} = 0.267`, `f_{s=1} = 0.060`) is of order `0.034` (`0.22%`).
- **Status**: The `0.22%` difference (`15.316` vs. `15.35`) is **quantified and bounded**, and whether `5.34e25` includes gravitons remains **unresolved** without primary-source decomposition from Page (1976) / MacGibbon (1991).

---

## 3. Audit of the $\Lambda_{\text{QCD}} = 200\text{ MeV}$ Floor
- **Species Assigned the Floor**: In `SM_MASSIVE_CHANNELS`, `max(m_q, 200 MeV)` is applied to all six quark entries (`u, d, s, c, b, t` — affecting `u`, `d`, `s` whose bare masses are `< 200 MeV`) and `200 MeV` is assigned directly to `gluons`.
- **Implementation Role**: It acts as an **exponential threshold parameter** (`m_eff` in `exp(-m_eff / (beta_s * kT))`), NOT a dynamical confinement or pion-emission model.
- **Literature Attribution**: This `200 MeV` floor is a phenomenological QCD-jet threshold convention (MacGibbon 1991 / Carr et al. 2010) and an implementation choice of the approximate model — **not** a prescription from Page (1976). At low temperatures ($T_H \ll \Lambda_{\text{QCD}}$), the model is an approximate threshold cutoff rather than a physical description of hadronic confinement (e.g., pion emission).
