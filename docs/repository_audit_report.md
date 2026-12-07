# Repository Audit Report

**Project**: *Convention Sensitivity of Standard Model Hawking-Emission Prescriptions in Primordial Black Hole Evaporation*  
**Author**: Lakshmi Narayana Naidu Rapeta  
**Audit Date**: 2026-12-07

---

## 1. Initial State Findings (Pre-Remediation)

| Category | Finding | Resolution |
|---|---|---|
| **Git & Ignore Rules** | No `.git` metadata or `.gitignore` present; `.pytest_cache/`, `__pycache__/`, `*.bak*` exposed | Added `.gitignore` protecting caches, backups, LaTeX build files, and `.zip` bundles without ignoring `.csv`, `.ipynb`, `.py`, `.tex`, or `.png` |
| **Root README** | Root `README.md` was a copy of the BlackHawk benchmark archive README rather than a repository-wide scientific README | Replaced root `README.md` with a 14-section scientific repository README (`BlackHoleLife_Benchmark/README.md` preserves the benchmark archive docs) |
| **Dependencies** | `requirements.txt` existed only inside `reproducibility_package/`; no root `requirements.txt` or `environment.yml` | Added root `requirements.txt` (`numpy==2.3.1`, `scipy==1.17.1`, `matplotlib==3.10.9`) and `environment.yml` |
| **Citation & License** | No `CITATION.cff` or `LICENSE` file | Added `CITATION.cff` with explicit pending DOI placeholder; documented MIT/BSD-3-Clause + CC-BY-4.0 recommendation in `docs/reproducibility.md` without choosing unilaterally |
| **Validation Suite** | Validation scripts existed inside `experiments/` and `reproducibility_package/`, but no consolidated root `validation/` check distinguishing Variant D vs Variant C from Variant D vs BlackHawk | Added `validation/numerical_checks.py`, `validation/checksum_verification.py`, and `validation/validation_report.md` |
| **Documentation** | `reproducibility_package/README.md` referenced `revtex4-1.cls` instead of `openjournal.cls` and used LaTeX `\textsc{}` in Markdown | Fixed `reproducibility_package/README.md` and added `docs/methodology.md`, `docs/reproducibility.md`, `docs/changelog.md` |
| **Duplicate / Backup / Legacy Files** | `manuscript/main.tex.bak9..13`, `black_hole_life_updated.ipynb.bak`, `Template_OJA__4_/`, `frontend/`, `backend/`, `manuscript.zip` present in workspace | Preserved without deleting research files; excluded backups/caches/zips via `.gitignore` and documented repository layout clearly |
| **Checksums** | Root-level `SHA256SUMS.txt` did not exist | Generated root `SHA256SUMS.txt` and verified alongside `reproducibility_package/SHA256SUMS.csv` |

---

## 2. Scientific & Numerical Integrity Check

- **Frozen Notebook**: `black_hole_life_updated.ipynb` SHA-256 `c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e` — **UNCHANGED**.
- **Raw Benchmark Data**: `BlackHoleLife_Benchmark/benchmark_snapshot/*.csv` — **UNCHANGED**.
- **All 9 Experiment & Validation Scripts**: Executed cleanly from repository root (`EXIT: 0`), noting the known `2.619e-07` quadrature-tolerance difference on Check 2 of `run_lifetime_sensitivity.py` (`4/5 PASS` against frozen `corrected_lifetime_years`, `14/14 PASS` on `run_full_validation.py`).
- **External Blockers**:
  - Live BlackHawk v3.0 C binary execution (`NOT TESTED` on Windows; Linux/GCC external dependency).
  - LaTeX PDF compilation (`BLOCKED` locally; no `pdflatex`/`bibtex` installed on host).
