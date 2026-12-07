# Channel Mapping Audit: BlackHawk v3.0 vs. BlackHoleLife Variant B

## 1. Source Verification
- **BlackHawk C Source**: `BlackHawk_Audit_Package/BlackHawk_inst.c` (lines 250–290) and `src/include.h` (lines 35–52).
- **BlackHawk Benchmark Script**: `BlackHoleLife_Benchmark/benchmark_snapshot/analyze_blackhawk_v2.py`.
- **BlackHoleLife Frozen Engine**: `black_hole_life_updated.ipynb` Cell 2 (`SM_MASSIVE_CHANNELS`, `macgibbon_page_factor`, `MACGIBBON_ALPHA0_KG3_S = 5.34e16`).
- **Variant B Definition**: `experiments/qcd_quark_ablation.py` (bare PDG current-quark masses for all 6 quark flavors; $\Lambda_{\text{QCD}} = 200\text{ MeV}$ retained for gluons; all other parameters identical to the frozen engine).

## 2. Degree-of-Freedom (`dof`), Antiparticle, Color & Polarization Audit

| Mapped Channel | Sector | BlackHawk Channel (`BlackHawk_inst.c`) | BH `dof` | BlackHoleLife Channel (`SM_MASSIVE_CHANNELS`) | BHL `dof` | BHL Weight `f_s` | BHL `beta_s` | Mass Convention (BH vs. Variant B) | Mapping Status |
|---|---|---|---:|---|---:|---:|---:|---|---|
| `photon+neutrinos` | `massless_baseline` | `photon` + `neutrinos` | `2 + 6 = 8` | Implicit `1.0` baseline | — | — | — | `0` vs. implicit `1.0` | **Verified** (`BH = 1.00025` at `1e13–1e16 g`) |
| `electron` | `leptons` | `electron` (`2 hel * 2 anti`) | `4` | `e+-` | `4` | `0.142` | `4.02` | `0.5110 MeV` vs. `0.511 MeV` | **1:1 Exact** |
| `muon` | `leptons` | `muon` (`2 hel * 2 anti`) | `4` | `mu+-` | `4` | `0.142` | `4.02` | `105.658 MeV` vs. `105.66 MeV` | **1:1 Exact** |
| `tau` | `leptons` | `tau` (`2 hel * 2 anti`) | `4` | `tau+-` | `4` | `0.142` | `4.02` | `1776.86 MeV` vs. `1776.86 MeV` | **1:1 Exact** |
| `up` | `quarks` | `up` (`2 hel * 3 col * 2 anti`) | `12` | `u_quarks` | `12` | `0.142` | `4.02` | `2.2 MeV` vs. `2.16 MeV` | **1:1 Exact** |
| `down` | `quarks` | `down` (`2 hel * 3 col * 2 anti`) | `12` | `d_quarks` | `12` | `0.142` | `4.02` | `4.7 MeV` vs. `4.67 MeV` | **1:1 Exact** |
| `strange` | `quarks` | `strange` (`2 hel * 3 col * 2 anti`) | `12` | `s_quarks` | `12` | `0.142` | `4.02` | `96.0 MeV` vs. `93.4 MeV` | **1:1 Exact** |
| `charm` | `quarks` | `charm` (`2 hel * 3 col * 2 anti`) | `12` | `c_quarks` | `12` | `0.142` | `4.02` | `1.27 GeV` vs. `1.27 GeV` | **1:1 Exact** |
| `bottom` | `quarks` | `bottom` (`2 hel * 3 col * 2 anti`) | `12` | `b_quarks` | `12` | `0.142` | `4.02` | `4.18 GeV` vs. `4.18 GeV` | **1:1 Exact** |
| `top` | `quarks` | `top` (`2 hel * 3 col * 2 anti`) | `12` | `t_quarks` | `12` | `0.142` | `4.02` | `173.21 GeV` vs. `172.7 GeV` | **1:1 Exact** |
| `gluons` | `gluons` | `gluons` (`8 col * 2 hel`) | `16` | `gluons` | `16` | `0.060` | `5.67` | `200 MeV` vs. `200 MeV` | **1:1 Exact** |
| `W+-` | `EW_higgs` | `W+-` (`2 species * 3 hel`) | `6` | `W+-_T` (`4`) + `W+-_L` (`2`) | `6` | `0.060` / `0.267` | `5.67` / `2.66` | `80.403 GeV` vs. `80.379 GeV` | **2:1 Summed** (`~0` at `<=1e16 g`) |
| `Z0` | `EW_higgs` | `Z0` (`3 hel`) | `3` | `Z0_T` (`2`) + `Z0_L` (`1`) | `3` | `0.060` / `0.267` | `5.67` / `2.66` | `91.1876 GeV` vs. `91.1876 GeV` | **2:1 Summed** (`~0` at `<=1e16 g`) |
| `higgs` | `EW_higgs` | `higgs` (`1 hel`) | `1` | `H0` | `1` | `0.267` | `2.66` | `125.03 GeV` vs. `125.25 GeV` | **1:1 Exact** (`~0` at `<=1e16 g`) |

## 3. Accounting & Compatibility Conclusions
- **Antiparticles & Degeneracies**: All fermion channels in both BlackHawk and BlackHoleLife include particle + antiparticle (`*2`), spin/helicity states, and QCD color (`*3` for quarks, `8*2=16` for gluons). No channel is omitted or double-counted.
- **W/Z Polarization**: BlackHawk's `W+-` (`dof=6`) and `Z0` (`dof=3`) combine transverse and longitudinal polarizations; BlackHoleLife separates `_T` (`s=1` weight) and `_L` (`s=0` Goldstone-equivalence weight). Summing `_T + _L` yields an exact degree-of-freedom match, and both are exponentially suppressed (`< 1e-6`) at `1e13 g`, `5e14 g`, and `1e16 g`.
- **Gravitons**: Historical BlackHawk runs used `grav = 0.` (`0` graviton emission). BlackHoleLife's `1.0` massless baseline is compared against BlackHawk's `photon + neutrinos`, which sums to `1.000246` in `f-proxy` units at all three target masses.
