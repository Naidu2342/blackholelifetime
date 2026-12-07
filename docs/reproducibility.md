# Reproducibility, Archiving, and Release Guide

## 1. Environment Setup

Verified on Python `3.13.14` (Windows 11) with:
- `numpy==2.3.1`
- `scipy==1.17.1`
- `matplotlib==3.10.9`

### Option A: `venv` + `pip`
```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Option B: Conda / Mamba
```bash
conda env create -f environment.yml
conda activate blackholelife-repro
```

---

## 2. Full Reproduction Sequence (Run from Repository Root)

All scripts load `black_hole_life_updated.ipynb` read-only in memory and must be executed from the repository root:

```bash
# 1. Verify frozen baseline and file checksums
python validation/checksum_verification.py

# 2. Run ablation and publication evidence tables + Figures 1-4
python experiments/qcd_quark_ablation.py
python experiments/generate_publication_evidence.py

# 3. Run channel-resolved BlackHawk comparison + Figure
python experiments/channel_resolved_analysis/run_channel_resolved_analysis.py

# 4. Run PBH lifetime sensitivity, M* root-finding, and BlackHawk interpolation audit
python experiments/lifetime_sensitivity/run_lifetime_sensitivity.py
python experiments/lifetime_sensitivity/compute_m_star.py
python experiments/lifetime_sensitivity/audit_bh_interpolation.py

# 5. Run independent Gauss-Legendre cross-check and full 14/14 baseline validation
python experiments/phase6_independent_verification.py
python experiments/run_full_validation.py

# 6. Regenerate improved manuscript figures (lifetime v2 & M* comparison)
python experiments/improved_figures/generate_improved_figures.py

# 7. Run consolidated repository numerical checks
python validation/numerical_checks.py
```

---

## 3. External Dependencies (Not Bundled)

1. **BlackHawk v3.0 (C / Linux)**:
   - BlackHawk v3.0 C source and precomputed greybody tables are **not redistributed** in this repository.
   - Archived benchmark inputs and parameter configurations (`params_verify_tot_5e14g.txt`, `params_verify_inst_1e18g_lowEmin.txt`) are preserved in `BlackHoleLife_Benchmark/` and `reproducibility_package/benchmark_inputs/`.
   - To re-run BlackHawk externally on Linux with GCC, download BlackHawk v3.0 from its official distribution, compile `BlackHawk_inst.x` and `BlackHawk_tot.x`, and supply the parameter files in `BlackHoleLife_Benchmark/verify_configs/`.
2. **LaTeX Toolchain (`pdflatex` + `bibtex`)**:
   - Compiling `manuscript/main.tex` requires TeX Live / MiKTeX / Overleaf with `openjournal.cls` (included in `manuscript/openjournal.cls`) and `manuscript/references.bib`.
   - Build sequence:
     ```bash
     cd manuscript
     pdflatex main.tex
     bibtex main
     pdflatex main.tex
     pdflatex main.tex
     ```

---

## 4. License Recommendation (Author Action Required)

No `LICENSE` file has been committed yet so the author can select the preferred license terms:
- **Code & Scripts**: **MIT License** or **BSD-3-Clause** (standard for astrophysics software).
- **Manuscript / Figures / Data**: **CC BY 4.0** (required/standard for Open Journal of Astrophysics and Zenodo datasets).

---

## 5. GitHub Release & Zenodo Archival Instructions

1. Choose and add `LICENSE` at the repository root.
2. Initialize/push the repository to GitHub (confirming `.gitignore` excludes caches, backups, and `*.zip`).
3. Create a tagged GitHub Release (e.g., `v1.0.0-oja-submission`).
4. Connect the GitHub repository to **Zenodo** (or upload the release tarball directly) to mint a permanent Zenodo DOI.
5. Replace the commented placeholder `doi` and `repository-code` fields in `CITATION.cff` and `README.md` with the minted Zenodo DOI and GitHub URL.
