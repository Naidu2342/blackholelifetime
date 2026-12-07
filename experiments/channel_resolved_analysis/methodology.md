# Methodology & Scientific Interpretation

## 1. Calculation Protocol
All calculations were performed in read-only mode by [run_channel_resolved_analysis.py](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/channel_resolved_analysis/run_channel_resolved_analysis.py):
1. **Frozen Engine Verification**: Verified `black_hole_life_updated.ipynb` SHA-256 (`c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e`) and loaded `SM_MASSIVE_CHANNELS`, `hawking_temperature_K`, `kB`, and `eV_to_J` without modification.
2. **Historical BlackHawk Data (Measured)**: Read `benchmark_summary.csv` (`ratio_to_f1`, i.e., `f-proxy` normalized to $5.34 \times 10^{25}\text{ g}^3\text{s}^{-1} / M_g^2$) and `channel_power_fractions.csv` (`fraction = P_channel / P_total` from trapezoidal integration of $E \, d^2N/dtdE$ in `analyze_blackhawk_v2.py`).
3. **Derived BlackHawk Channel Contributions**: For each mapped channel $i$, computed:
   $$f_{\text{BH}, i} = \text{fraction}_i \times f_{\text{proxy, BH}}$$
4. **BlackHoleLife Variant B Contributions**: Evaluated `dof * weight * exp(-m_eff / (beta_s * kT_eV))` using bare PDG current-quark masses and $\Lambda_{\text{QCD}} = 200\text{ MeV}$ for gluons.
5. **Normalization Audit**: Verified that $\sum_i \text{fraction}_i = 1.0$ (`max_err = 2.22e-16`), $\sum_i f_{\text{BH}, i} = f_{\text{proxy, BH}}$ (`max_err = 8.88e-16`), and $f_{\text{BH}, \gamma+\nu} \approx 1.00025$ at `1e13 g`, `5e14 g`, and `1e16 g`.

## 2. Separation of Evidence vs. Hypotheses

### A. Directly Measured Historical Data & Derived Contributions
- **Massless Baseline ($\gamma + \nu$)**: `1.000246` in BlackHawk vs. `1.000000` in Variant B (`-0.025%` across `1e13–1e16 g`).
- **Sector Totals ($f_{\text{Variant B}} - f_{\text{BH}}$)**:
  - **`1e13 g`** (`BH = 11.9669`, `Var B = 10.3978`, total residual `-1.5691` / `-13.11%`):
    - Quarks: `-1.2783` (`6.9734` vs. `8.2517`; dominated by `bottom`: `-0.5839`, `charm`: `-0.4883`)
    - Leptons: `-0.2549` (`1.4959` vs. `1.7508`; dominated by `tau`: `-0.2039`)
    - Gluons: `-0.0357` (`0.9285` vs. `0.9642`)
  - **`5e14 g`** (`BH = 6.3748`, `Var B = 5.7516`, total residual `-0.6232` / `-9.78%`):
    - Quarks: `-0.6412` (`3.8421` vs. `4.4832`; dominated by `strange`: `-0.3964`, `down`: `-0.1465`, `up`: `-0.0982`)
    - Leptons: `-0.1127` (`0.7285` vs. `0.8411`; dominated by `muon`: `-0.0908`)
    - Gluons: `+0.1309` (`0.1811` vs. `0.0502`, `+260.98%` — opposite sign to quarks/leptons)
  - **`1e16 g`** (`BH = 4.2914`, `Var B = 3.0966`, total residual `-1.1947` / `-27.84%`):
    - Quarks: `-1.1117` (`1.5930` vs. `2.7047`; `up`: `-0.6771` / `-39.78%`, `down`: `-0.4346` / `-43.35%`)
    - Leptons: `-0.0828` (`0.5037` vs. `0.5864`; `electron`: `-0.0828` / `-14.11%`)
    - Gluons: `0.0000` (both suppressed)

### B. Physical Hypotheses (Not Yet Established)
1. **Exponential Proxy vs. Full Greybody Integration**: Even for nearly massless `electron` at `1e13 g` ($T_H \approx 1.06\text{ GeV} \gg 0.511\text{ MeV}$), Variant B (`0.5679`) is `-3.16%` below BlackHawk (`0.5865`), and `up`/`down` at `1e13 g` are `-3.20%`/`-3.26%` below BlackHawk (`1.7031`/`1.7021` vs. `1.7595`), consistent with `f_{s=1/2, ch} = 0.142` vs. BlackHawk's `~0.1466` (`6 * 0.1466 = 0.8797` for neutrinos, `4 * 0.1466 = 0.5865` for `e+-`, `12 * 0.1466 = 1.7595` for `u/d`).
2. **Near-Threshold Turn-On Shape**: At `T_H ~ m / beta_s` (e.g., `bottom` at `1e13 g`, `strange`/`muon` at `5e14 g`, `up`/`down`/`electron` at `1e16 g`), Variant B's $\exp(-m/(\beta_s T_H))$ underpredicts BlackHawk's integrated Fermi-Dirac + Teukolsky greybody power by `14%–48%`, whereas for `gluons` at `5e14 g` ($m_g = 200\text{ MeV}$, $\beta_1 = 5.67$), Variant B *overpredicts* BlackHawk by `+0.1309` (`+261%`), partially masking the quark/lepton deficit in the `5e14 g` total!
