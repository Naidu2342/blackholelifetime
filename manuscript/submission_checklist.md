# arXiv (`astro-ph.CO`) & OJA Submission Checklist

**Manuscript**: `manuscript/main.tex`  
**Title**: *Convention Sensitivity of Standard Model Hawking-Emission Prescriptions in Primordial Black Hole Evaporation*  
**Author**: Lakshmi Narayana Naidu Rapeta (`0009-0001-5855-2225`, `rapetanaidu478@gmail.com`)  
**Affiliation**: Department of Artificial Intelligence and Machine Learning, Dadi Institute of Engineering and Technology, Andhra Pradesh, India  
**Frozen Baseline SHA-256**: `c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e`

| Item | Status | Notes |
|---|---|---|
| Author name, full affiliation, ORCID, email | **VERIFIED** | Updated to full department/location; email via `\affiliation{E-mail: ...}` |
| `openjournal.cls` & `references.bib` | **VERIFIED** | `11/11` citations resolve, `0` missing, `0` unused |
| Manuscript figures (`manuscript/figs/`) | **VERIFIED** | `6/6` PNGs visually inspected & referenced (`fig_m_star_comparison.png` legend overlap fixed) |
| All numerical claims vs. CSV outputs | **VERIFIED** | Exact match across `ablation_results.csv`, `channel_resolved_summary.csv`, `lifetime_comparison.csv`, `m_star_results.csv` |
| Reproducibility package (`reproducibility_package/`) | **VERIFIED** | `43` files, `SHA256SUMS.csv` refreshed; scripts run from repo root |
| Local `pdflatex` + `bibtex` compilation | **BLOCKED** | No TeX compiler installed on Windows host; must compile on Overleaf / TeX Live |
| arXiv upload bundle (`main.tex`, `openjournal.cls`, `main.bbl`, `figs/`) | **NEEDS REVIEW** | Generate `main.bbl` during Overleaf / TeX Live build for `astro-ph.CO` upload |
| OJA submission | **NEEDS REVIEW** | Requires arXiv identifier (`astro-ph.CO`) after arXiv posting and visual PDF check |
