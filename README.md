# Convention Sensitivity of Standard Model Hawking-Emission Prescriptions in Primordial Black Hole Evaporation

## 1. Research Overview

This repository contains the frozen computational baseline, analysis scripts, derived numerical datasets, validation suite, and LaTeX manuscript sources supporting:

> **Convention Sensitivity of Standard Model Hawking-Emission Prescriptions in Primordial Black Hole Evaporation**  
> *Target submission: arXiv (`astro-ph.CO`) and The Open Journal of Astrophysics (OJA)*

This work investigates the **convention sensitivity** of semi-analytic Standard Model Hawking-emission prescriptions $f_{\mathrm{SM}}(M)$ to particle-threshold definitions in primordial black hole (PBH) evaporation. In particular, it quantifies how switching between a phenomenological $200\text{ MeV}$ QCD confinement floor (`Variant C`, frozen baseline) and bare PDG quark-mass thresholds (`Variants A, B`) or massless gluons (`Variant D`, diagnostic) affects instantaneous mass-loss rates, integrated PBH lifetimes $\tau(M_0)$, and critical evaporation masses $M_*$, alongside an external comparison with **BlackHawk v3.0** (`primary_only = 1`).

---

## 2. Scientific Objectives

1. Quantify the sensitivity of semi-analytic $f_{\mathrm{SM}}(M)$ across four threshold conventions (**Variants C, A, B, D**) over $M \in [10^8, 10^{18}]\text{ g}$.
2. Perform channel-resolved comparisons against externally generated **BlackHawk v3.0** primary spectra ($10^{13}$, $5\times 10^{14}$, $10^{16}$, and $10^{18}\text{ g}$).
3. Propagate threshold-convention differences into integrated Schwarzschild PBH lifetimes $\tau(M_0)$ and critical evaporation masses $M_*$ at $t_{\mathrm{age}} = 13.7$ and $13.8\text{ Gyr}$.
4. Separate **Variant D**'s massless-gluon offset at $10^{18}\text{ g}$ across its three reference baselines: vs. **Variant C** ($+96.00\%$), vs. **refined BlackHawk** ($E_{\min}=10^{-8}\text{ GeV}$, $+95.95\%$), and vs. **snapshot BlackHawk** ($E_{\min}=10^{-5}\text{ GeV}$, $+96.24\%$).

---

## 3. Model Assumptions

- **Spacetime & Spin**: Spinless, uncharged Schwarzschild black holes ($a_* = 0$, $Q = 0$) in vacuum (zero accretion).
- **Spectrum**: Primary instantaneous Hawking emission only (`primary_only = 1`, no secondary hadronization or decay products).
- **Semi-Analytic Prescription**: Page-weighted species sum using the existing exponential threshold factor $\exp(-m_i c^2 / (\beta_s k_B T_H))$, normalized to the photon + 3-neutrino baseline ($f \to 1$ as $T_H \to 0$).
- **Variants**:
  - **Variant C (Frozen Baseline)**: $\max(m_q, 200\text{ MeV})$ for quarks and $200\text{ MeV}$ for gluons.
  - **Variant A**: Bare PDG $u, d$ quark masses; $200\text{ MeV}$ floor on $s,c,b,t$ and gluons.
  - **Variant B**: Bare PDG quark masses for all six flavors; $200\text{ MeV}$ gluon threshold.
  - **Variant D (Diagnostic)**: Bare PDG quark masses with massless gluons ($0\text{ MeV}$, yielding $f \to 1.96$ as $T_H \to 0$).

---

## 4. Repository Structure

```text
.
├── README.md                          # Project overview, reproduction, and citation guide
├── CITATION.cff                       # Citation metadata (Zenodo DOI pending archival)
├── requirements.txt                   # Pinned Python dependencies
├── environment.yml                    # Conda environment specification
├── SHA256SUMS.txt                     # Root SHA-256 manifest for key repository artifacts
├── .gitignore                         # Ignores caches, backups, LaTeX build files, and zips
├── black_hole_life_updated.ipynb      # Frozen baseline notebook (v0.2-research-freeze)
│
├── manuscript/                        # OJA / arXiv LaTeX manuscript
│   ├── main.tex
│   ├── references.bib
│   ├── openjournal.cls
│   └── figs/                          # 6 publication figures referenced by main.tex
│
├── experiments/                       # Reproducible analysis, lifetime, M*, and figure scripts
│   ├── qcd_quark_ablation.py
│   ├── generate_publication_evidence.py
│   ├── phase6_independent_verification.py
│   ├── run_full_validation.py
│   ├── channel_resolved_analysis/
│   ├── lifetime_sensitivity/
│   ├── publication_evidence/
│   └── improved_figures/
│
├── BlackHoleLife_Benchmark/           # Archived external BlackHawk v3.0 summary CSVs & configs
├── reproducibility_package/           # Self-contained submission package + SHA256SUMS.csv
├── validation/                        # Consolidated numerical & checksum verification scripts
│   ├── numerical_checks.py
│   ├── checksum_verification.py
│   └── validation_report.md
├── docs/                              # Methodology, reproducibility, changelog, and audit report
└── research_audit/                    # Detailed phase-by-phase provenance & audit logs
```

---

## 5. Installation Instructions

Verified with **Python 3.13.14**:

```bash
python -m venv .venv
# Linux / macOS:
source .venv/bin/activate
# Windows PowerShell:
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

Alternatively, using Conda:

```bash
conda env create -f environment.yml
conda activate blackholelife-repro
```

---

## 6. Reproduction Instructions

All analysis scripts load `black_hole_life_updated.ipynb` read-only in memory and must be run from the **repository root**:

```bash
python experiments/qcd_quark_ablation.py
python experiments/generate_publication_evidence.py
python experiments/channel_resolved_analysis/run_channel_resolved_analysis.py
python experiments/lifetime_sensitivity/run_lifetime_sensitivity.py
python experiments/lifetime_sensitivity/compute_m_star.py
python experiments/lifetime_sensitivity/audit_bh_interpolation.py
python experiments/phase6_independent_verification.py
python experiments/run_full_validation.py
```

See [docs/reproducibility.md](docs/reproducibility.md) for expected outputs, external BlackHawk v3.0 setup, and LaTeX compilation commands (`pdflatex` + `bibtex`).

---

## 7. Numerical Validation Instructions

Run the consolidated repository validation and checksum checks from the repository root:

```bash
python validation/checksum_verification.py
python validation/numerical_checks.py
```

These verify:
- Frozen notebook SHA-256 (`c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e`) and exact Variant C parity.
- All $f_{\mathrm{SM}}(M)$ ablation tables, relative sensitivities, and BlackHawk normalization checks.
- The explicit baseline distinction between Variant D vs. Variant C ($+96.00\%$ at $10^{18}\text{ g}$), vs. refined BlackHawk ($+95.95\%$), and vs. snapshot BlackHawk ($+96.24\%$).
- Archived BlackHawk benchmark data normalization (distinct from live BlackHawk v3.0 C execution, which is `NOT TESTED` locally).
- Channel-wise residuals, integrated lifetime shifts, and critical masses $M_*$ at $13.7$ and $13.8\text{ Gyr}$.
- Presence of all 6 manuscript figures and SHA-256 manifests (`SHA256SUMS.txt` and `reproducibility_package/SHA256SUMS.csv`).

Latest verification results are recorded in [validation/validation_report.md](validation/validation_report.md).

---

## 8. Figure Regeneration Instructions

To regenerate the publication figures from derived CSVs and scripts:

```bash
python experiments/generate_publication_evidence.py
python experiments/channel_resolved_analysis/run_channel_resolved_analysis.py
python experiments/lifetime_sensitivity/run_lifetime_sensitivity.py
python experiments/improved_figures/generate_improved_figures.py
```

Manuscript-ready PNGs are stored in `manuscript/figs/` and mirrored in `reproducibility_package/figures/`.

---

## 9. Data Availability

- **Generated Results**: Stored in `experiments/publication_evidence/`, `experiments/channel_resolved_analysis/`, `experiments/lifetime_sensitivity/`, and `reproducibility_package/results/`.
- **Externally Sourced Reference Data**: Archived **BlackHawk v3.0** six-mass benchmark summaries and parameter configs are stored in `BlackHoleLife_Benchmark/benchmark_snapshot/` and `BlackHoleLife_Benchmark/verify_configs/`. Raw BlackHawk C binaries and greybody tables are external dependencies and are not redistributed here.

---

## 10. Software Dependencies

- Python `3.13.14` (tested)
- `numpy==2.3.1`
- `scipy==1.17.1`
- `matplotlib==3.10.9`
- **External (Optional / Not Bundled)**: BlackHawk v3.0 (Linux/GCC) for regenerating raw primary spectra; TeX Live / MiKTeX / Overleaf (`pdflatex`, `bibtex`, `openjournal.cls`) for compiling `manuscript/main.tex`.

---

## 11. Limitations

1. **Convention Sensitivity vs. New Physics**: Reported differences quantify sensitivity to semi-analytic threshold prescriptions, not physical QCD confinement modeling or full spin-dependent greybody calculations.
2. **Sparse BlackHawk Anchor Grid**: The interpolated BlackHawk lifetime comparison at $10^{18}\text{ g}$ ($1.737\times 10^{20}\text{ yr}$ vs. Variant C's $1.974\times 10^{20}\text{ yr}$, $-12.04\%$) is dominated by sparse anchor spacing between $10^{16}$ and $10^{18}\text{ g}$.
3. **External Execution**: Live BlackHawk v3.0 binary execution and local `pdflatex` compilation are not available on the Windows verification host.

---

## 12. Citation & Licensing

See [CITATION.cff](CITATION.cff) for structured citation metadata (Zenodo DOI and repository URL placeholders are marked pending archival).  
**License**: Pending author selection (recommended: MIT or BSD-3-Clause for code; CC BY 4.0 for manuscript, figures, and data; see [docs/reproducibility.md](docs/reproducibility.md)).

---

## 13. Author & Affiliation

**Lakshmi Narayana Naidu Rapeta**  
ORCID: [0009-0001-5855-2225](https://orcid.org/0009-0001-5855-2225)  
Department of Artificial Intelligence and Machine Learning,  
Dadi Institute of Engineering and Technology, Andhra Pradesh, India  
Email: `rapetanaidu478@gmail.com`
