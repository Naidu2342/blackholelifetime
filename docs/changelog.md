# Repository Changelog

## Repository Preparation & Reproducibility Audit (2026-12-07)
- Added root-level `README.md` covering all 14 scientific, computational, and archival sections.
- Added `CITATION.cff` with author ORCID (`0009-0001-5855-2225`) and explicit `[PENDING_ZENODO_DOI]` placeholder.
- Added `requirements.txt`, `environment.yml`, and `.gitignore` (excluding caches, `.bak*`, LaTeX build artifacts, and `*.zip`).
- Added `validation/numerical_checks.py`, `validation/checksum_verification.py`, and `validation/validation_report.md`.
- Added `docs/methodology.md`, `docs/reproducibility.md`, `docs/changelog.md`, and `docs/repository_audit_report.md`.
- Added root `SHA256SUMS.txt` manifest covering frozen baseline, manuscript sources, figures, scripts, and authoritative CSVs.
- Updated `reproducibility_package/README.md` to reference `openjournal.cls` instead of `revtex4-1.cls` and removed LaTeX `\textsc{}` markup from Markdown.
- Preserved `black_hole_life_updated.ipynb` unchanged (`SHA-256: c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e`).

## Manuscript & Figure Finalization (Prior Audits)
- Updated `manuscript/main.tex` author affiliation to Department of Artificial Intelligence and Machine Learning, Dadi Institute of Engineering and Technology, Andhra Pradesh, India.
- Improved `fig_lifetime_sensitivity_v2.png` and `fig_m_star_comparison.png` label/legend placement (`experiments/improved_figures/generate_improved_figures.py`).
- Synced `manuscript/figs/` and `reproducibility_package/` and verified `43/43` checksums in `reproducibility_package/SHA256SUMS.csv`.
