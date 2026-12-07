# Channel-Resolved Residual Audit Report

**Source Analysis**: [run_channel_resolved_analysis.py](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/channel_resolved_analysis/run_channel_resolved_analysis.py)  
**Data**: [channel_resolved.csv](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/channel_resolved_analysis/channel_resolved.csv), [channel_resolved_summary.csv](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/channel_resolved_analysis/channel_resolved_summary.csv), [normalization_audit.csv](file:///C:/Users/Naidu/Downloads/blackholelifenewup/experiments/channel_resolved_analysis/normalization_audit.csv)

---

## 1. Verification Summary (`5 / 5 PASS`)
- **Channel Fractions**: Sum to `1.0` at all masses (`max_err = 2.220e-16`).
- **Massless Baseline ($\gamma + \nu$)**: BlackHawk `photon + neutrinos` equals `1.000246` in `f-proxy` units at `1e13 g`, `5e14 g`, and `1e16 g` (`photon = 0.12052`, `neutrinos = 0.87973`), confirming normalization compatibility with `BlackHoleLife`'s `1.0` baseline.
- **Degeneracies & Mapping**: `BlackHawk_inst.c` and `SM_MASSIVE_CHANNELS` match identically in particle/antiparticle, spin, and color `dof` across all 15 primary channels (with `W+-_T/L` and `Z0_T/L` summed to match BlackHawk's `W+-` and `Z0`).

---

## 2. Diagnostic Findings on the Remaining `-9.8%` to `-27.8%` Residual
Even after aligning bare current-quark masses (**Variant B**), Variant B underpredicts BlackHawk `f-proxy` by `-13.11%` (`1e13 g`), `-9.78%` (`5e14 g`), and `-27.84%` (`1e16 g`).

1. **The residual is NOT caused by normalization or missing channels**: $\gamma + \nu$ agrees to `+0.025%` (`1.00025` vs `1.00000`).
2. **Sector distribution**:
   - Quarks contribute **`81.5%`** of the deficit at `1e13 g` (`-1.2783` of `-1.5691`) and **`93.1%`** at `1e16 g` (`-1.1117` of `-1.1947`).
   - Leptons contribute **`16.2%`** at `1e13 g` (`-0.2549`) and **`6.9%`** at `1e16 g` (`-0.0828`).
   - At `5e14 g`, quark (`-0.6412`) and lepton (`-0.1127`) deficits are partially masked by **gluons** (`+0.1309`, `+260.98%`, opposite sign).
3. **Diagnostic vs. Causal Status**:
   - Above-threshold channels (`electron`, `up`, `down` at `1e13 g`) already show a consistent `-3.16%` to `-3.26%` deficit (`0.142` vs `~0.1466` effective fermion weight in BlackHawk).
   - Near-threshold channels (`bottom`/`charm`/`tau` at `1e13 g`; `strange`/`muon` at `5e14 g`; `up`/`down`/`electron` at `1e16 g`) show larger deficits (`14%–48%`), while `gluons` at `5e14 g` show an excess (`+261%`).
   - **Causal Limitation**: Because `BlackHoleLife` uses an integrated exponential proxy $\exp(-m/(\beta_s T_H))$ rather than integrating BlackHawk's energy-dependent greybody tables $\Gamma_s(E, M)$, separating the exact shares of (a) spin-weight normalization vs. (b) spectral-shape / threshold-turn-on differences remains a **diagnostic observation**, not a full causal decomposition.
