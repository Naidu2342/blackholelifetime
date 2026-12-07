# Project Inventory — BlackHoleLife (`v0.2-research-freeze`)

**Audit Date**: 2026-11-27  
**Project Root**: `C:\Users\Naidu\Downloads\blackholelifenewup`  
**Environment**: Python `3.13.14`, `numpy 2.3.1`, `scipy 1.17.1`, `matplotlib 3.10.9`

---

## 1. Frozen Core & Historical Backups
| Path | Status | Notes |
|---|---|---|
| `black_hole_life_updated.ipynb` | **FROZEN** | SHA-256 verified: `c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e` |
| `black_hole_life_updated.ipynb.bak` | Frozen backup | Pre-Phase 1 legacy Colab prototype |
| `black_hole_life_updated.phase1.bak.ipynb` | Frozen backup | Phase 1 checkpoint prior to `macgibbon_sm` |
| `BlackHoleLife_Release_Freeze_Summary.md` | Frozen doc | `v0.2-research-freeze` specification |
| `BlackHoleLife_Reproducibility_Audit.md` | Frozen doc | Reproducibility audit & runtime timings |
| `BlackHoleLife_Scientific_Scope_and_Limitations.md` | Frozen doc | Scope & claims boundary |
| `BlackHoleLife_Final_Project_Report.pdf` | Frozen artifact | Project summary PDF |

## 2. Historical BlackHawk v3.0 Benchmark & Source Archive (Read-Only)
| Path | Status | Notes |
|---|---|---|
| `BlackHoleLife_Benchmark/README.md` | Frozen archive | Benchmark documentation (`1e18 g` `Emin=1e-8`, `5e14 g` `BlackHawk_tot.x`) |
| `BlackHoleLife_Benchmark/benchmark_snapshot/benchmark_summary.csv` | Frozen data | 6-mass (`1e8`–`1e18 g`) integrated BlackHawk summary |
| `BlackHoleLife_Benchmark/benchmark_snapshot/channel_power_fractions.csv` | Frozen data | Per-channel power (`P_GeV_s`) and `fraction` for 15 primary channels |
| `BlackHoleLife_Benchmark/benchmark_snapshot/analyze_blackhawk_v2.py` | Frozen script | Spectral trapezoidal integration (`E * S`) and `ratio_to_f1` |
| `BlackHoleLife_Benchmark/benchmark_snapshot/parameters*.txt` | Frozen configs | `parameters.txt`, `parameters_1e8g_extended.txt`, `parameters_1e11g_extended.txt` |
| `BlackHoleLife_Benchmark/verify_configs/` | Frozen configs | `params_verify_tot_5e14g.txt`, `params_verify_inst_1e18g_lowEmin.txt` |
| `BlackHawk_Audit_Package/BlackHawk_inst.c`, `src/` | External source | BlackHawk v3.0 C source (`include.h`, `primary.c`, `spectrum.c`) |
| `BlackHawk_Audit_Package/results/benchmark_*` | Frozen outputs | Raw BlackHawk `instantaneous_primary_spectra.txt` directories |

## 3. Experimental & Audit Directories
| Path | Status | Notes |
|---|---|---|
| `experiments/qcd_quark_ablation.py` | Experimental | 4-variant (`C, A, B, D`) QCD/quark/gluon sensitivity script |
| `experiments/generate_publication_evidence.py` | Experimental | Generates `experiments/publication_evidence/` (5 CSVs, 4 PNGs, 4 docs) |
| `experiments/publication_evidence/` | Experimental | Validated (`9/9 PASS`) ablation evidence package |
| `experiments/channel_resolved_analysis/` | Experimental | Validated (`5/5 PASS`) channel-resolved BlackHawk vs. Variant B comparison |
| `experiments/lifetime_sensitivity/` | *To be created* | Priority PBH integrated lifetime sensitivity experiment |
| `research_audit/` | *In progress* | Master audit reports, validation suite report, OJAp readiness |

## 4. Application Layer & Research Handnotes
| Path | Status | Notes |
|---|---|---|
| `backend/` | Frozen app layer | FastAPI adapter (`notebook_loader.py`, `main.py`, `schemas.py`, `tests/test_api.py`) |
| `frontend/` | Frozen app layer | React/Vite/Plotly Observatory UI (Phases 1–8) |
| `BlackHoleLife_Complete_Research_Handnotes.md` | Living doc | Comprehensive research handnotes |
| `BlackHoleLife_Complete_Research_Handnotes.html` | Generated doc | HTML export with PDF print/download button |

## 5. Missing Files & Reproducibility Constraints
1. **No Pre-Existing LaTeX Manuscript**: Searches for `*.tex`, `*.bib`, `*.cls`, `*.bst` across the workspace returned **zero files**. A `manuscript/` directory will be created from the verified handnotes and experimental outputs.
2. **No Local LaTeX Toolchain**: `pdflatex`, `xelatex`, `lualatex`, and `bibtex` are not installed on this Windows host (`Get-Command` returned none). LaTeX syntax and bibliography cross-references can be audited programmatically, but PDF compilation requires an external TeX distribution (e.g. TeX Live / MiKTeX / Overleaf).
3. **BlackHawk Execution**: BlackHawk v3.0 binaries require Linux/GCC; only archived raw outputs and C source are present on Windows.
