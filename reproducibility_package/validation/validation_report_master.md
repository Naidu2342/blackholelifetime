# Comprehensive Numerical Validation Report

**Execution Date**: 2026-11-27T20:51:35  
**Environment**: Python `3.13.14`, `numpy 2.3.1`, `scipy 1.17.1`, `matplotlib 3.10.9` (Windows 11)  
**Frozen Notebook SHA-256**: `c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e`  
**Overall Result**: **`14 / 14 PASS`**

| # | Test | Method | Actual Result | Status | Notes |
|---:|---|---|---|---|---|
| 1 | Frozen notebook SHA-256 | SHA-256 byte digest | `c6e0a7a749eaff52...` | **PASS** |  |
| 2 | Frozen Phase 1 validation suite | Execute Cell 6 `run_validation_suite(verbose=False)` | `7/7` passed | **PASS** |  |
| 3 | Frozen Phase 2 regression suite | Execute Cell 8 `run_phase2_regression_tests(verbose=False)` | `8/8` passed | **PASS** |  |
| 4 | Temperature & unit conversion (K <-> MeV) | Exact CODATA formula at M=1e12 kg | kT=10.572612 MeV, rel_err=1.68e-16 | **PASS** |  |
| 5 | Mass-loss sign & kg/g scaling | Check dM/dt < 0 and M^2 scaling | dM/dt=-9.018571e-08 kg/s | **PASS** |  |
| 6 | Massless-limit & high-T asymptote | Evaluate f_SM at 1e15 kg (1e18 g) and 1e2 kg (1e5 g) | f(1e18g)=1.0000034106, f(1e5g)=15.315999 | **PASS** |  |
| 7 | Checkpoint M_crit_SM & equilibrium residual | brentq at rho=1e-21 kg/m^3, cs=1e4 m/s, eta=0.1 | M_crit=1.804344e+17 kg, |net_rate|=8.493e-32 kg/s | **PASS** |  |
| 8 | Solver convergence (DOP853 ODE vs quad) | Compare quad(epsrel=1e-12) vs DOP853(rtol=1e-11) at 5e14, 1e16 g | max_rel_diff=1.029e-12 | **PASS** |  |
| 9 | Lifetime tolerance stability | Compare quad epsrel=1e-9 vs 1e-12 | max_rel_diff=1.089e-13 | **PASS** |  |
| 10 | Boundary behavior (extremal Kerr a*=1.0) | Evaluate hawking_temperature_K(1e12, a=1.0) | T_H=0.0 K | **PASS** |  |
| 11 | Input validation guards | Check ValueError on M<=0, |a*|>1, eta>=1 | `3/3` raised ValueError | **PASS** |  |
| 12 | Terminal evaporation event | Evolve 1e5 kg (1e8 g) PBH at rho=0 | terminated=evaporated, t_final=4.075831e-04 s | **PASS** |  |
| 13 | BlackHawk channel normalization | Verify sum(channel fractions) == 1.0 across 1e13-1e18 g | max_err=2.220e-16 | **PASS** |  |
| 14 | Deterministic reproducibility | Repeat evaluation of macgibbon_page_factor(5e11 kg) | diff=0.0e+00 | **PASS** |  |
