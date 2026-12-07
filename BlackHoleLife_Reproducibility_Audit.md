# BlackHoleLife — Reproducibility Audit Report

**Audit Date:** 2026-11-26  
**Target Notebook:** `black_hole_life_updated.ipynb`  
**Supporting Documents Examined:** `BlackHoleLife_Scientific_Scope_and_Limitations.md`, `BlackHoleLife_Benchmark/README.md`, `BlackHoleLife_Benchmark/benchmark_snapshot/analyze_blackhawk_v2.py`, `BlackHoleLife_Benchmark/benchmark_snapshot/parameters.txt`, `BlackHoleLife_Benchmark/verify_configs/`

---

## 1. Executive Verdict

- **Core `BlackHoleLife` Notebook (`black_hole_life_updated.ipynb`)**: **REPRODUCIBLE**  
  A fresh, top-to-bottom sequential execution of all 8 code cells in a clean Python namespace completed in **1.326 s** with **0 errors** and **0 warnings**, passing **7/7 Phase 1 validation tests** and **8/8 Phase 2 regression tests**.
- **External BlackHawk v3.0 Benchmark (`BlackHoleLife_Benchmark/`)**: **PARTIALLY REPRODUCIBLE ON THIS HOST**  
  All C source (`BlackHawk_Audit_Package/src/`), configuration files (`verify_configs/`), and 6-mass snapshot summaries (`benchmark_snapshot/`) are present, but re-running BlackHawk v3.0 binaries requires a Linux/GCC/Make environment (the Kali Linux VM) rather than native Windows, and the raw `verify_*` output files are not archived locally.

---

## 2. Notebook Execution Order & Cell Dependency Graph

`black_hole_life_updated.ipynb` contains **9 cells** (Cell 0 Markdown + Cells 1–8 Code) with strictly linear, acyclic top-to-bottom dependencies:

| Cell | Type | Role | Depends On |
|---|---|---|---|
| Cell 0 | Markdown | Title, equations, scope & benchmark link | — |
| Cell 1 | Code | Imports (`math`, `numpy`, `scipy.integrate.solve_ivp`) & SI constants | Python stdlib, `numpy`, `scipy` |
| Cell 2 | Code | Kerr $T_H$, `schwarzschild_photon` & `macgibbon_sm` emission, `corrected_lifetime_years` | Cell 1, `scipy.integrate.quad` |
| Cell 3 | Code | Bondi accretion, luminosity conversions, Eddington limits | Cell 1, Cell 2 (`_validate_positive_finite`) |
| Cell 4 | Code | `net_mass_change_rate_kg_s`, `critical_equilibrium_mass_kg`, `evolve_black_hole_mass` | Cells 1–3, `scipy.optimize.brentq` |
| Cell 5 | Code | Legacy `analyze_bh`, `run_interactive` (not invoked by `__main__`) | Cells 1–3 |
| Cell 6 | Code | `run_validation_suite()` (7 Phase 1 tests) | Cells 1–4 |
| Cell 7 | Code | `run_sensitivity_analysis()` | Cells 1–4 |
| Cell 8 | Code | `run_hawking_benchmark()`, `run_phase2_regression_tests()` (8 Phase 2 tests), `__main__` entrypoint | Cells 1–7 |

- **Hidden State**: None. All functions are pure/stateless given their arguments; no global mutable state is modified during test or benchmark execution.
- **Interactive Input**: `run_interactive()` (Cell 5) is not called in the `__main__` block, so automated sequential execution runs non-interactively without blocking on `input()`.

---

## 3. Software Dependencies & Environment Assumptions

### Core Notebook (`black_hole_life_updated.ipynb`)
Verified in the current environment:
- **Python**: `3.13.14` (uses `math` from stdlib)
- **NumPy**: `2.3.1`
- **SciPy**: `1.17.1` (`scipy.integrate.solve_ivp`, `scipy.integrate.quad`, `scipy.optimize.brentq`)
- **External data files required by notebook**: **None** (all constants and `SM_MASSIVE_CHANNELS` are self-contained in Cells 1–2).

### External Benchmark Analysis (`BlackHoleLife_Benchmark/benchmark_snapshot/analyze_blackhawk_v2.py`)
- Requires `numpy`, `matplotlib` (with `Agg` backend), and `csv`/`os`.
- Assumes execution from BlackHawk's `analysis/` directory (`BASE = "../results"`).

---

## 4. Fresh Sequential Notebook Execution Outcome

Executed Cells 1–8 sequentially in a fresh `{"__name__": "__main__"}` namespace (no files modified):
- **Wall-clock runtime**: `1.326 s` (`0` warnings, `0` exceptions)
- **Phase 1 Validation Suite**: **7 / 7 PASS**
  - `kerr_temperature_limits_and_bounds`: PASS (`rel_diff = 0.000e+00`, `T(a=1) = 0.0 K`)
  - `dimensional_and_equilibrium_consistency`: PASS (`power_rel_err = 1.674e-16`, `net_rel_err_at_Mcrit = 2.155e-16`)
  - `no_accretion_schwarzschild_baseline`: PASS (`tau_rel_err = 9.511e-16`, `max_M(t)_rel_err = 1.808e-15`)
  - `accretion_only_analytic_bondi_limit`: PASS (`max_M(t)_rel_err = 6.863e-11`)
  - `reference_pbh_lifetime_order_of_magnitude`: PASS (`3.332e+11 yr`)
  - `numerical_convergence_tolerance`: PASS (`3.804e-16`)
  - `audit_legacy_option_a2_artifact_detected`: PASS (`5.69x`)
- **Phase 2 Regression Suite**: **8 / 8 PASS**
  - `macgibbon_sm_massless_limit`: PASS (`f_SM = 1.000000000000`, `SM/SB = 13.475188`)
  - `macgibbon_sm_high_temp_saturation`: PASS (`f_SM(1e5 kg) = 15.3149`)
  - `macgibbon_sm_pbh_universe_lifetime`: PASS (`8.3945e+09 yr`, `evaporated`)
  - `macgibbon_sm_solver_convergence`: PASS (`2.464e-09`)
  - `accretion_utilities_regression`: PASS
  - `wz_longitudinal_mode_accounting`: PASS (`W/Z weight_sum = 1.161`, `f_SM(1e5 kg) = 15.3149`)
  - `macgibbon_sm_critical_mass_consistency`: PASS (`M_crit_SM = 1.8043e+17 kg`, `net_rel_err = 5.178e-14`)
  - `corrected_lifetime_emission_model_alignment`: PASS (`rel_diff = 8.832e-12`)
- **Phase 2 Benchmark & Sensitivity Analysis**: Executed cleanly (`39.690x` speedup at $5\times 10^{11}\text{ kg}$; all ISM sensitivity sweeps completed).

---

## 5. Identified Reproducibility Issues & Gaps

1. **Notebook Saved Without Cell Outputs**:
   - On disk, Cells 1–8 of `black_hole_life_updated.ipynb` all have `execution_count = None` and `outputs = []`. While there are no *stale* outputs, a reader opening the `.ipynb` file without executing it cannot inspect the test/benchmark outputs directly.
2. **External BlackHawk Re-Execution Requires Linux/GCC**:
   - BlackHawk v3.0 C source (`BlackHawk_Audit_Package/`) compiles with GCC/Make on Linux (Kali Linux VM) and cannot be compiled/executed on this native Windows host (no `gcc`, `make`, or `wsl` installed).
3. **Relative Path Assumption in `analyze_blackhawk_v2.py`**:
   - `analyze_blackhawk_v2.py` sets `BASE = "../results"`, so it must be run from `BlackHawk_Audit_Package/`'s sibling `analysis/` folder (or pointed to `BlackHawk_Audit_Package/results/`), not directly from `BlackHoleLife_Benchmark/benchmark_snapshot/`.
4. **Raw `verify_*` Output Files Not Archived Locally**:
   - `BlackHoleLife_Benchmark/README.md` records the exact numerical results from `verify_inst_1e18g_lowEmin` and `verify_tot_5e14g`, and `verify_configs/` preserves both exact parameter files, but the raw `instantaneous_primary_spectra.txt` and `life_evolutions.txt` files from those two Kali runs are not stored in `BlackHoleLife_Benchmark/`.
5. **Template `parameters.txt` Mismatch in `benchmark_snapshot/`**:
   - `BlackHoleLife_Benchmark/benchmark_snapshot/parameters.txt` is a `metric = 1, Mmin = 1e+16, primary_only = 0` template, whereas the actual 6-mass runs used `metric = 0, primary_only = 1` (as documented in `README.md` and `BlackHawk_Audit_Package/parameters_schwarzschild.txt`).
6. **Outdated Docstring in Cell 8 (`run_hawking_benchmark`)**:
   - Cell 8's docstring still notes *"BlackHawk is not installed in this environment"*, whereas the external Kali v3.0 benchmark has since been archived in `BlackHoleLife_Benchmark/README.md`.

---

## 6. Summary Recommendations (For Next Release Step)
- Save an executed copy of `black_hole_life_updated.ipynb` (or export cell outputs) if distributing the `.ipynb` as a self-contained record.
- Optionally copy the raw `verify_inst_1e18g_lowEmin/instantaneous_primary_spectra.txt` and `verify_tot_5e14g/life_evolutions.txt` files from Kali into `BlackHoleLife_Benchmark/` for complete raw-data provenance.
