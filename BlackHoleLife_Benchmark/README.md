# BlackHoleLife — External BlackHawk v3.0 Validation Archive (Frozen)

This directory archives the external **BlackHawk v3.0** (Kali Linux x86_64, GCC 14.2.0) benchmark runs, configuration files, and analysis outputs used to cross-check the **BlackHoleLife** Schwarzschild Hawking-evaporation baseline (`macgibbon_sm`).

> **Scope Statement:** These results establish **benchmark-specific numerical and normalization consistency** for the tested Schwarzschild, zero-accretion, `grav=0` configurations. They do **not** constitute universal physical validation of all mass regimes, accretion physics, or Kerr spin evolution.

---

## 1. Source-Level Normalization Verification (`PASS`)

Inspected in `BlackHawk_Audit_Package/src/` (`include.h`, `spectrum.c`, `primary.c`):
- For `spectrum_choice = 0` (Dirac single-BH distribution, `BH_number = 1`), `M_dist` sets `spec_table[0][0] = 1. / dens_conversion`, and `write_instantaneous_primary_spectra` multiplies by `rate_conversion`.
- The `1.e-100` and `leng_conversion^3` ($\text{cm}^{-3}$) factors cancel identically, leaving `time_conversion * dNdtdE_nat` in **$\text{GeV}^{-1}\text{s}^{-1}$** per black hole.
- The unit conversions in `benchmark_snapshot/analyze_blackhawk_v2.py` (`P_W = P_GeV_s * 1.602176634e-10`, `mdot_g_s = P_W / c^2 * 1e3`) are exact; no additional normalization factor is required.

---

## 2. Verified BlackHawk v3.0 Benchmark Results

### A. $10^{18}\text{ g}$ Schwarzschild Instantaneous Spectrum (`Emin = 1e-8 GeV`)
Configuration: `verify_configs/params_verify_inst_1e18g_lowEmin.txt` (`metric = 0`, $a_* = 0$, $Q = 0$, `BH_number = 1`, `primary_only = 1`, `grav = 0`, `Emin = 1e-8 GeV`, `Emax = 1e-2 GeV`, `E_number = 5000`).

| Quantity | Refined (`Emin = 1e-8 GeV`) | Original (`Emin = 1e-5 GeV`) |
|---|---:|---:|
| Integrated power [$\text{GeV/s}$] | `2.99625699e13` | `2.99186458e13` |
| Power [$\text{W}$] | `4.80053293e3` | `4.79349553e3` |
| Mass-loss rate [$\text{g/s}$] | `5.34131323e-11` | `5.3335e-11` (`5.33348307e-11`) |
| Reference $f = 1$ rate [$\text{g/s}$] | `5.34e-11` | `5.34e-11` |

- **Low-energy cutoff sensitivity**: The refined `Emin = 1e-8 GeV` result differs from the original `Emin = 1e-5 GeV` estimate by **~0.1465%** (removing the $\text{Emin}/T_H \approx 0.945$ low-energy clipping).
- **Difference from $f = 1$ reference**: **~0.0246%** relative to `5.34e-11 g/s`.

### B. $5 \times 10^{14}\text{ g}$ Schwarzschild Evolution Run (`BlackHawk_tot.x`)
Configuration: `verify_configs/params_verify_tot_5e14g.txt` (`metric = 0`, $a_* = 0$, $Q = 0$, `BH_number = 1`, `primary_only = 1`, `grav = 0`).
- **Status**: Execution completed successfully and generated `life_evolutions.txt`.
- **Iterations**: Solver completed **740 time iterations**.
- **Qualitative behavior**: Shows monotonically decreasing black-hole mass $M(t)$.
- **Limitation**: Direct initial mass-loss-rate extraction ($|\Delta M/\Delta t|$) from `life_evolutions.txt` was **not established** because the output floating-point precision was insufficient across the earliest timesteps.

---

## 3. Comparison Caveat: Bare-Quark vs. $\Lambda_{\text{QCD}}$ Prescription

Across the six-mass snapshot (`benchmark_snapshot/benchmark_summary.csv`, `benchmark_snapshot/channel_power_fractions.csv`), BlackHawk and `BlackHoleLife` (`macgibbon_sm`) agree closely at the asymptotic anchors ($10^{18}\text{ g}$: `0.9988` vs `1.0000`; $10^8\text{ g}$: `14.673` vs `15.3149`; $10^{11}\text{ g}$: `14.639` vs `14.3703`) but diverge at intermediate masses ($5\times 10^{14}\text{ g}$: `6.375` vs `2.3957`; $10^{16}\text{ g}$: `4.291` vs `1.5037`):
- **BlackHawk (`primary_only = 1`)**: Uses bare PDG current-quark masses in `src/include.h` (`m_up = 2.2e-3 GeV`, `m_down = 4.7e-3 GeV`), so primary $u$ (`39.67%`) and $d$ (`23.36%`) channels contribute `63.03%` of total power at $10^{16}\text{ g}$ ($T_H \approx 1.06\text{ MeV}$), while gluons remain suppressed (`1.22e-75`).
- **BlackHoleLife (`macgibbon_sm`)**: Follows MacGibbon (1991) / Carr et al. (2010) by imposing a phenomenological QCD confinement threshold $\Lambda_{\text{QCD}} = 200\text{ MeV}$ (`max(m_q, 200 MeV)`) on all quarks and gluons, suppressing hadronic emission at $10^{16}\text{ g}$.

---

## 4. Directory Contents & Reproducibility

### Existing Files
- `benchmark_snapshot/benchmark_summary.csv` — Six-mass (`1e8` to `1e18 g`) integrated BlackHawk summary.
- `benchmark_snapshot/channel_power_fractions.csv` — Per-channel power and fractional contributions.
- `benchmark_snapshot/analyze_blackhawk_v2.py` — Spectral integration and plotting script.
- `benchmark_snapshot/mdot_vs_mass.png` — Mass-loss rate comparison plot.
- `benchmark_snapshot/parameters.txt`, `parameters_1e8g_extended.txt`, `parameters_1e11g_extended.txt` — Snapshot parameter files.
- `verify_configs/params_verify_tot_5e14g.txt` — $5\times 10^{14}\text{ g}$ `BlackHawk_tot.x` verification config.
- `verify_configs/params_verify_inst_1e18g_lowEmin.txt` — $10^{18}\text{ g}$ `Emin = 1e-8 GeV` verification config.

### Reproducing the Verification Runs (Kali Linux, BlackHawk v3.0)
From `~/research/blackhawk/blackhawk_v3.0/`:
```bash
./BlackHawk_tot.x params_verify_tot_5e14g.txt
./BlackHawk_inst.x params_verify_inst_1e18g_lowEmin.txt
```
*(Note: Ensure `parameters.txt` templates are not confused with `metric = 0` Schwarzschild configs; both files in `verify_configs/` explicitly set `metric = 0`, `amin = amax = 0.`, `Qmin = Qmax = 0.`, `grav = 0.`, `primary_only = 1`.)*
