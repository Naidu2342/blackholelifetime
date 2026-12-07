# BlackHoleLife Reproducibility Package (`v0.2-research-freeze`)

## 1. Research Scope
This package archives the frozen computational baseline, external BlackHawk v3.0 benchmark summaries, isolated analysis scripts, derived CSV results, validation logs, and publication figures supporting:

> **Convention Sensitivity of Standard Model Hawking-Emission Prescriptions in Primordial Black Hole Evaporation**

---

## 2. Frozen Baseline & Provenance
- **Frozen Engine**: `baseline/black_hole_life_updated.ipynb` (`v0.2-research-freeze`)
- **Verified SHA-256**: `c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e`
- All analysis scripts load the frozen notebook in read-only memory without modifying it.

---

## 3. Computational Environment & Installation
- **Verified Environment**: Python `3.13.14` (Windows 11) with dependencies listed in `requirements.txt` (`numpy==2.3.1`, `scipy==1.17.1`, `matplotlib==3.10.9`).
- **Setup**:
  ```bash
  python -m venv .venv
  # Activate virtual environment, then:
  pip install -r requirements.txt
  ```

---

## 4. Package Layout & Contents
- `baseline/` — Frozen `black_hole_life_updated.ipynb`.
- `benchmark_inputs/` — Archived BlackHawk v3.0 summary CSVs (`benchmark_summary.csv`, `channel_power_fractions.csv`), integration script (`analyze_blackhawk_v2.py`), and verification configs (`verify_configs/`).
- `scripts/` — Read-only analysis, ablation, channel-resolved, lifetime, $M_*$, interpolation-robustness, Gauss-Legendre cross-check, validation, and figure-generation scripts. *(Note: scripts expect the full repository root layout when executed in-place from `experiments/`.)*
- `results/` — Derived CSV tables (`publication_evidence/`, `channel_resolved_analysis/`, `lifetime_sensitivity/`).
- `validation/` — Validation logs (`9/9` ablation, `5/5` channel, `4/5` lifetime, `5/5` $M_*$, `14/14` master suite, and Gauss-Legendre `ln M` cross-checks).
- `figures/` — Manuscript figures (`fig1`–`fig4`, `fig_channel_resolved_comparison.png`, `fig_lifetime_sensitivity.png`) plus Phase 7 improved figures (`fig_lifetime_sensitivity_v2.png`, `fig_m_star_comparison.png`).
- `SHA256SUMS.csv` — SHA-256 manifest for all packaged files.
- `PACKAGE_VERIFICATION.md` — Hash-parity and smoke-test verification record.

---

## 5. Execution Sequence (Important: Run from Repository Root)
The archived scripts in `scripts/` use repository-relative paths (`experiments/...`, `BlackHoleLife_Benchmark/...`, `black_hole_life_updated.ipynb`) and are therefore intended to be executed from the **repository root** (`blackholelifenewup/`), not from inside `reproducibility_package/scripts/`:
```bash
python experiments/qcd_quark_ablation.py
python experiments/generate_publication_evidence.py
python experiments/channel_resolved_analysis/run_channel_resolved_analysis.py
python experiments/lifetime_sensitivity/run_lifetime_sensitivity.py
python experiments/lifetime_sensitivity/compute_m_star.py
python experiments/lifetime_sensitivity/audit_bh_interpolation.py
python experiments/phase6_independent_verification.py
python experiments/run_full_validation.py
python experiments/improved_figures/generate_improved_figures.py
```
To verify the packaged frozen baseline standalone inside `reproducibility_package/`, run:
```bash
python -c "import hashlib, json; p='reproducibility_package/baseline/black_hole_life_updated.ipynb'; print(hashlib.sha256(open(p,'rb').read()).hexdigest())"
```

---

## 6. Reproducibility Limitations
1. **External BlackHawk v3.0 Execution**: Re-running BlackHawk C binaries requires Linux/GCC and precomputed greybody tables; only archived summary CSVs and configs are redistributed here. Raw `life_evolutions.txt` ($5\times 10^{14}\,\mathrm{g}$ `BlackHawk_tot.x`) and raw `verify_inst_1e18g_lowEmin` spectra are not included.
2. **LaTeX Compilation**: Compiling `manuscript/main.tex` requires an external TeX Live / Overleaf distribution with `openjournal.cls` (bundled in `manuscript/openjournal.cls`).
3. **DOI / Zenodo**: No DOI is fabricated; archive has not been uploaded to Zenodo.
