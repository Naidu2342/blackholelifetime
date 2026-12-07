# Manuscript Revision Log

**Latest Audit**: 2026-12-07  
**Target Class**: `openjournal` (`manuscript/openjournal.cls`)

## Revision History
1. **Initial OJAp Migration (2026-11-27)**: Migrated to `\documentclass[twocolumn,numberedappendix]{openjournal}`, removed all `lipsum`/template placeholders, structured into 10 sections + Appendix A.
2. **Layout & Boilerplate Fixes (2026-11-27)**: Added visible `\affiliation{E-mail: ...}`, removed duplicate `\email` footnote, suppressed `Version \today` via `\submitted{}\journalinfo{}`, removed `openjournal.cls` template header/footer boilerplate, set Table 2 to `\footnotesize\setlength{\tabcolsep}{2.5pt}`, set Table 3 to `[t]` without `\FloatBarrier`, added AI-use disclosure in Acknowledgments.
3. **Literature & Audit Integrations (2026-11-28)**: Added `Auffinger2023`, `Carr2021`, `Coogan2021` (`11/11` citations); integrated Phase 3 $M_*$ table & subsection (`Table 4`, `Fig. 6`), Phase 7 `fig_lifetime_sensitivity_v2.png` (removing redundant `fig4`), Phase 8 Discussion, Phase 9 Abstract & Conclusion, Section 3 `P_BH` unit definition, and Section 7 `1e18 g` `12.04%` sparse-interpolation caveat.
4. **Final Pre-Submission Audit (2026-12-07)**:
   - Updated `\affiliation` to `Department of Artificial Intelligence and Machine Learning, Dadi Institute of Engineering and Technology, Andhra Pradesh, India` (`main.tex.bak13`).
   - Fixed `fig_m_star_comparison.png` legend overlap (`loc="upper right"`, `xlim(0, 9.6)`) and nudged `fig_lifetime_sensitivity_v2.png` peak annotation (`xytext=(2.8e15, -24)`), syncing both to `manuscript/figs/` and `reproducibility_package/figures/`.
   - Refreshed `reproducibility_package/SHA256SUMS.csv`.
