# Phase 8 — Scientific Discussion Reconstruction (Isolated Draft)

**Target**: Replacement draft for Section 7 (`\section{Discussion}`) of `manuscript/main.tex` *(not yet applied to `main.tex`)*.

---

## 1. Proposed LaTeX Discussion Text

```latex
\section{Discussion}
\label{sec:discussion}

Our controlled comparison establishes that quark-mass and gluon-threshold conventions in semi-analytic Standard Model Hawking-emission proxies substantially alter intermediate-mass evaporation rates ($10^{13}\text{--}10^{16}\,\mathrm{g}$), integrated PBH lifetimes, and the resulting model critical mass $M_*$. Replacing the frozen $200\,\mathrm{MeV}$ QCD floor (Variant~\textbf{C}) with bare PDG current-quark masses (Variant~\textbf{B}) increases $f_{\mathrm{SM}}(M)$ by $+140.08\%$ at $5\times 10^{14}\,\mathrm{g}$ and $+105.94\%$ at $10^{16}\,\mathrm{g}$, while preserving exact agreement ($<0.02\%$) at $10^8\text{--}10^{11}\,\mathrm{g}$ and $10^{18}\,\mathrm{g}$. By contrast, Variant~\textbf{D} demonstrates why single-mass agreement can be misleading: although massless gluon activation brings $f_D(10^{16}\,\mathrm{g})=4.0566$ within $-5.47\%$ of \textsc{BlackHawk}, it leaves a spurious $g_g f_{s=1}=0.9600$ offset at low temperatures ($+95.95\%$ above the refined \textsc{BlackHawk} benchmark at $10^{18}\,\mathrm{g}$), confirming that Variant~\textbf{D} is unphysical at low $T_H$ and strictly diagnostic.

Because $\tau(M_0) \propto \int M^2 / f_{\mathrm{SM}}(M)\,dM$, instantaneous rate differences across $5\times 10^{14}\text{--}10^{16}\,\mathrm{g}$ do not average out under $u=M^3$ integration. Switching from Variant~\textbf{C} to Variant~\textbf{B} shortens $\tau(M_0)$ by $52.03\%$ at $5\times 10^{14}\,\mathrm{g}$ ($8.395 \to 4.026\,\mathrm{Gyr}$), $63.51\%$ at $10^{15}\,\mathrm{g}$, and a peak of $65.59\%$ at $2\times 10^{15}\,\mathrm{g}$, before converging to $-0.004\%$ at $10^{18}\,\mathrm{g}$ where the massless $\gamma+3\nu$ tail dominates the cubic integral. Propagating these prescriptions into the present-day evaporation condition $\tau(M_*)=t_{\mathrm{age}}$ yields $M_* = 5.722\times 10^{14}\,\mathrm{g}$ (\textbf{C}, $f_{\mathrm{SM}}=2.189$), $7.187\times 10^{14}\,\mathrm{g}$ (\textbf{A}, $+25.60\%$), and $7.339\times 10^{14}\,\mathrm{g}$ (\textbf{B}, $+28.26\%$, $f_{\mathrm{SM}}=5.291$) at $t_{\mathrm{age}}=13.8\,\mathrm{Gyr}$ (with corresponding $13.7\,\mathrm{Gyr}$ values lower by $\approx 0.2\%$). Interpolating the archived \textsc{BlackHawk} primary benchmarks gives $M_{*, \mathrm{BH}} = 7.605\times 10^{14}\,\mathrm{g}$ ($+32.92\%$ vs.\ \textbf{C}), robust to $<0.62\%$ across interpolation methods and anchor subsets because $M_*$ lies close to the $5\times 10^{14}\,\mathrm{g}$ anchor.

These $M_*$ values clarify how our approximations relate to the PBH literature. \citet{MacGibbon1991} obtained $M_* \simeq 4\text{--}6\times 10^{14}\,\mathrm{g}$ using lifetime-integrated QCD jet fragmentation, and \citet{Carr2010} adopted $M_* \approx 5\times 10^{14}\,\mathrm{g}$ with $f_* \approx 1.9$ (for $t_0 \approx 13.7\,\mathrm{Gyr}$, accounting for muons and pions near $T_H \sim 21\,\mathrm{MeV}$). Variant~\textbf{C} ($5.711\times 10^{14}\,\mathrm{g}$ at $13.7\,\mathrm{Gyr}$) lies close to \citet{Carr2010} only because its $200\,\mathrm{MeV}$ floor suppresses light quarks similarly to a pion threshold, even though Variant~\textbf{C} omits explicit pion degrees of freedom. Conversely, \textsc{BlackHawk} \texttt{primary\_only=1} and Variant~\textbf{B} emit unconfined bare $u$ and $d$ quarks ($f \approx 5.3\text{--}6.0$), shifting the model $M_*$ upward by $28\text{--}33\%$. Importantly, these $M_*$ shifts represent prescription sensitivity within Schwarzschild primary models rather than direct revisions to observational PBH abundance constraints, which depend on secondary hadronization spectra and cosmological mass functions \citep{Carr2021,Auffinger2023}.

Physically, the $200\,\mathrm{MeV}$ floor in Variant~\textbf{C} must be interpreted as a phenomenological threshold-suppression parameter rather than a dynamical model of QCD confinement. Below $\Lambda_{\mathrm{QCD}}$, physical black holes radiate color-singlet hadrons—predominantly neutral and charged pions ($m_\pi \approx 135\text{--}140\,\mathrm{MeV}$)—before transitioning to quark and gluon jets above $\Lambda_{\mathrm{QCD}}$ \citep{MacGibbonWebber1990,Coogan2021}; indeed, \textsc{BlackHawk} itself provides a dedicated low-energy pion mode (\texttt{hadronization\_choice=3}) separate from its default bare-quark \texttt{primary\_only=1} tables. Our results therefore do not imply that \textsc{BlackHawk} is incorrect or that Variant~\textbf{C} is physically superior across the confinement transition.

From a methodological standpoint, our numerical verification must be distinguished from physical validation. Cross-checks between breakpoint-guided \texttt{quad} ($u=M^3$), \texttt{DOP853} ODE integration ($\le 1.03\times 10^{-12}$), and independent 96-point Gauss--Legendre quadrature in $\ln M$ ($\le 4.18\times 10^{-12}$ for $M_*$ and $\le 2.97\times 10^{-13}$ for $\tau$) verify that the mathematical equations are solved accurately. They do not validate the exponential proxy $\exp(-m/(\beta_s T_H))$ against full Teukolsky greybody integration or QCD hadronization. Even after aligning bare quark masses (Variant~\textbf{B}), $-9.78\%$ to $-27.84\%$ residuals persist against \textsc{BlackHawk}, with quarks contributing $81.5\%\text{--}93.1\%$ of the deficit at $10^{13}$ and $10^{16}\,\mathrm{g}$ and above-threshold $e^\pm, u, d$ channels already differing by $\approx 3.2\%$ ($f_{s=1/2,\mathrm{ch}}=0.142$ vs.\ \textsc{BlackHawk}'s inferred ultra-relativistic rate $\approx 0.1466$ per degree of freedom). Separating spin-weight normalization from near-threshold greybody spectral shapes requires direct integration of tabulated $\Gamma_s(E,M)$ factors and remains open.

Additional limitations bound this study: (i) the $10^{16}\text{--}10^{18}\,\mathrm{g}$ \textsc{BlackHawk} benchmark interval is sparse, producing $>12\%$ interpolation-method sensitivity at $5\times 10^{16}\,\mathrm{g}$ and precluding reliable \texttt{BH\_interp} lifetimes there; (ii) the archived $10^8$ and $10^{11}\,\mathrm{g}$ \textsc{BlackHawk} snapshots are truncated at $E_{\max}/T_H = 9.4518$; (iii) secondary hadronization spectra \citep{MacGibbonWebber1990,Coogan2021} and coupled Kerr $(M,a_*)$ spin-down are excluded; and (iv) the archived \texttt{BlackHawk\_tot.x} $5\times 10^{14}\,\mathrm{g}$ evolution output (\texttt{life\_evolutions.txt}) is not available locally for direct time-domain cross-checking. Future work should integrate \textsc{BlackHawk}'s tabulated $\Gamma_s(E,M)$ directly over dense mass grids ($10^{14}\text{--}10^{18}\,\mathrm{g}$), incorporate low-energy pion emission below $\Lambda_{\mathrm{QCD}}$, and extend the comparison to coupled Kerr $(M,a_*)$ evolution.
```

---

## 2. Paragraph-by-Paragraph Explanation
1. **Paragraph 1 (Main Quantitative Findings & Variant D)**: Summarizes `+140.08%`/`+105.94%` instantaneous shifts and frames Variant D (`+95.95%` at `1e18 g`) strictly as diagnostic.
2. **Paragraph 2 (Lifetime Propagation & $M_*$)**: Explains why cubic $u=M^3$ weighting preserves `-52.03%` to `-65.59%` lifetime shifts and introduces the verified $M_*$ results (`5.722e14 g` vs `7.339e14 g` vs `7.605e14 g`).
3. **Paragraph 3 (Literature Comparison & Limits of Comparability)**: Aligns Variant C (`5.71e14 g`) with Carr et al. (2010) (`~5e14 g`, `f_* ~ 1.9`) and MacGibbon (1991) (`4–6e14 g`), while warning that $M_*$ shifts are model-convention sensitivities, not revised observational constraints.
4. **Paragraph 4 (Physical Interpretation of QCD Thresholds)**: Distinguishes phenomenological `200 MeV` suppression from dynamical pion confinement (Coogan et al. 2021 / `hadronization_choice=3`) and avoids declaring any prescription universally superior.
5. **Paragraph 5 (Verification vs. Validation & Residual Diagnostics)**: Separates numerical verification (`DOP853`, `quad`, Gauss-Legendre `ln M` $\le 4.18\times 10^{-12}$) from physical validation, and bounds the unresolved `-9.78%` to `-27.84%` Variant B residual.
6. **Paragraph 6 (Limitations & Future Work)**: Lists sparse `[1e16, 1e18] g` sampling, `1e8/1e11 g` truncation, primary-only / Schwarzschild-only scope, missing `life_evolutions.txt`, and concrete next steps.

---

## 3. Claim-to-Evidence Mapping Table

| Claim in Discussion | Exact Supporting Source |
|---|---|
| `+140.08%` (`5e14 g`), `+105.94%` (`1e16 g`), `+95.95%` (`1e18 g` Var D) | `experiments/publication_evidence/relative_sensitivity.csv`, `BlackHoleLife_Benchmark/README.md` |
| `-52.03%` (`5e14 g`), `-65.59%` (`2e15 g`), `-0.004%` (`1e18 g`) lifetime shifts | `experiments/lifetime_sensitivity/lifetime_comparison.csv` |
| $M_*$ at `13.8 Gyr`: `5.722e14`, `7.187e14`, `7.339e14`, `7.605e14 g` (`<0.62%` BH spread) | `experiments/lifetime_sensitivity/m_star_results.csv`, `bh_interpolation_robustness.csv` |
| MacGibbon (1991) `4–6e14 g`, Carr et al. (2010) `~5e14 g` / `f_* ~ 1.9`, Coogan et al. (2021) pions | `research_audit/phase2_literature_benchmark.md`, `phase5_qcd_physics_report.md` |
| `quad` vs `DOP853` (`1.03e-12`) & Gauss-Legendre `ln M` (`<= 4.18e-12`) | `lifetime_convergence.csv`, `research_audit/phase6_independent_crosscheck.csv` |
| `-9.78%` to `-27.84%` Variant B residuals (`81.5–93.1%` quarks) | `experiments/channel_resolved_analysis/channel_resolved_summary.csv` |

---

## 4. Unresolved Scientific Issues
1. Exact separation of spin-$1/2$ weight (`0.142` vs `~0.1466`) from near-threshold Teukolsky $\Gamma_s(E,M)$ spectral shapes.
2. Dense BlackHawk sampling in `[1e16, 1e18] g` and `[5e14, 1e16] g` (requires Linux/GCC BlackHawk binary).
3. Direct `BlackHawk_tot.x` time-domain lifetime check (missing `life_evolutions.txt`).

---

## 5. Improvement Over Existing Discussion (`main.tex` lines 229–234)
- Replaces a compressed 2-paragraph summary (~220 words) with a structured 6-paragraph Discussion covering all 10 OJAp referee criteria, adding verified $M_*$ results, explicit Carr/MacGibbon/Coogan literature comparability, verification-vs-validation separation, and Gauss-Legendre cross-check evidence while preserving all scientific guardrails.
*(Note: Applying this draft to `main.tex` would require adding `Carr2021` and `Coogan2021` to `references.bib` in Phase 9/10.)*
