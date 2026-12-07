# Phase 9 — Revised Abstract & Conclusion (Isolated Draft)

**Target**: Replacement drafts for Abstract and Section 8 (`\section{Conclusions}`) of `manuscript/main.tex` *(not yet applied to `main.tex`)*.

---

## 1. Proposed Abstract Draft

```latex
\begin{abstract}
Semi-analytic models of primordial black hole (PBH) evaporation commonly approximate Standard Model (SM) mass-loss enhancement via an exponential threshold factor $f_{\mathrm{SM}}(M)$ rather than full energy-dependent Teukolsky greybody integration. We quantify the convention sensitivity of the Schwarzschild SM emission proxy in \texttt{BlackHoleLife} (\texttt{v0.2-research-freeze}) against archived primary instantaneous spectra from \textsc{BlackHawk}~v3.0 across $M \in [10^8, 10^{18}]\,\mathrm{g}$. At $10^{18}\,\mathrm{g}$ ($E_{\min}=10^{-8}\,\mathrm{GeV}$, \texttt{grav=0}), \textsc{BlackHawk} recovers the massless photon-plus-three-neutrino normalization $5.34\times 10^{25}\,\mathrm{g^3\,s^{-1}}$ to $+0.0246\%$, whereas the baseline $200\,\mathrm{MeV}$ quantum chromodynamics (QCD) mass-floor proxy underpredicts \textsc{BlackHawk} by $2.66\times$ at $5\times 10^{14}\,\mathrm{g}$ and $2.85\times$ at $10^{16}\,\mathrm{g}$. Across four controlled variants—\textbf{C} (frozen $200\,\mathrm{MeV}$ floor), \textbf{A} (bare $u,d$), \textbf{B} (bare six quarks), and \textbf{D} (bare quarks plus massless gluons)—replacing the quark mass floor with bare current-quark masses (\textbf{B}) raises $f_{\mathrm{SM}}$ by $+140.08\%$ at $5\times 10^{14}\,\mathrm{g}$ and $+105.94\%$ at $10^{16}\,\mathrm{g}$, while Variant~\textbf{D} introduces an unphysical $+95.95\%$ offset at $10^{18}\,\mathrm{g}$ and is strictly diagnostic. Channel-resolved decomposition confirms massless-baseline parity ($\gamma+\nu = 1.00025$ vs.\ $1.00000$) while leaving $-9.78\%$ to $-27.84\%$ residuals concentrated in quark and lepton channels. Propagating these prescriptions into integrated Schwarzschild lifetimes—verified across adaptive \texttt{quad}, \texttt{DOP853} ODE, and Gauss--Legendre quadrature to $\le 4.18\times 10^{-12}$—shortens $\tau(M_0)$ between Variants~\textbf{B} and \textbf{C} by $52.03\%$ at $5\times 10^{14}\,\mathrm{g}$ and up to $65.59\%$ at $2\times 10^{15}\,\mathrm{g}$, shifting the model critical evaporation mass $M_*$ at $13.8\,\mathrm{Gyr}$ from $5.722\times 10^{14}\,\mathrm{g}$ (\textbf{C}) to $7.339\times 10^{14}\,\mathrm{g}$ (\textbf{B}, $+28.26\%$) and $7.605\times 10^{14}\,\mathrm{g}$ (\textsc{BlackHawk} interpolation, $+32.92\%$). These shifts quantify model-convention sensitivity rather than physical lifetime uncertainties or revised observational constraints; key limitations include phenomenological QCD threshold treatment, primary-only spectra without secondary hadronization, Schwarzschild-only evolution, and unresolved separation of spin-weight normalization from greybody spectral shapes.
\end{abstract}
```

---

## 2. Proposed Conclusion Draft

```latex
\section{Conclusions}
\label{sec:conclusions}

We conducted a controlled, reproducible convention-sensitivity comparison between the semi-analytic Schwarzschild SM emission proxy in \texttt{BlackHoleLife} (\texttt{v0.2-research-freeze}) and archived primary spectra from \textsc{BlackHawk}~v3.0. Our verified findings support four conclusions:

\begin{enumerate}
\item \textbf{Instantaneous emission sensitivity}: Replacing the phenomenological $200\,\mathrm{MeV}$ QCD floor (Variant~\textbf{C}) with bare PDG current-quark masses (Variant~\textbf{B}) increases $f_{\mathrm{SM}}(M)$ by $+140.08\%$ at $5\times 10^{14}\,\mathrm{g}$ and $+105.94\%$ at $10^{16}\,\mathrm{g}$, whereas massless gluon activation (Variant~\textbf{D}) produces an unphysical $+95.95\%$ excess at $10^{18}\,\mathrm{g}$ and is diagnostic only.
\item \textbf{Channel-resolved residuals}: \textsc{BlackHawk} (\texttt{grav=0}) and \texttt{BlackHoleLife} share identical massless $\gamma+3\nu$ normalization ($1.00025$ vs.\ $1.00000$), while $-9.78\%$ to $-27.84\%$ residuals persist between Variant~\textbf{B} and \textsc{BlackHawk} across $10^{13}\text{--}10^{16}\,\mathrm{g}$, concentrated in quark ($81.5\%\text{--}93.1\%$ at $10^{13}$ and $10^{16}\,\mathrm{g}$) and lepton channels.
\item \textbf{Lifetime and $M_*$ propagation}: Intermediate-mass rate differences propagate into $52.03\%\text{--}65.59\%$ reductions in integrated Schwarzschild model lifetimes ($5\times 10^{14}\text{--}2\times 10^{15}\,\mathrm{g}$) and shift the model critical mass $M_*$ at $13.8\,\mathrm{Gyr}$ from $5.722\times 10^{14}\,\mathrm{g}$ (\textbf{C}) to $7.339\times 10^{14}\,\mathrm{g}$ (\textbf{B}, $+28.26\%$) and $7.605\times 10^{14}\,\mathrm{g}$ (\textsc{BlackHawk} PCHIP interpolation, $+32.92\%$).
\item \textbf{Verification scope}: Independent \texttt{quad}, \texttt{DOP853} ODE, and Gauss--Legendre cross-checks verify mathematical and numerical accuracy ($\le 4.18\times 10^{-12}$), but do not constitute physical validation of the $200\,\mathrm{MeV}$ threshold proxy against QCD confinement, pion emission, secondary hadronization, or Kerr spin evolution.
\end{enumerate}
```

---

## 3. Sentence-by-Sentence Claim Audit

### Abstract
| Sentence | Claim | Verification Source |
|---|---|---|
| S1 | Semi-analytic proxy uses exponential $f_{\mathrm{SM}}(M)$ rather than Teukolsky integration | `black_hole_life_updated.ipynb` Cell 2 |
| S2 | Controlled comparison against `BlackHawk` v3.0 primary spectra over $[10^8, 10^{18}]\,\mathrm{g}$ | `benchmark_summary.csv`, `README.md` |
| S3 | `+0.0246%` at `1e18 g` ($\gamma+3\nu$, `grav=0`), `2.66x` (`5e14 g`) and `2.85x` (`1e16 g`) deficit | `BlackHoleLife_Benchmark/README.md`, `ablation_results.csv` |
| S4 | Variants C/A/B/D: `+140.08%` (`5e14 g`), `+105.94%` (`1e16 g`), Var D `+95.95%` (`1e18 g`, diagnostic) | `relative_sensitivity.csv`, `main.tex` audit |
| S5 | Channel-resolved: $\gamma+\nu = 1.00025$, `-9.78%` to `-27.84%` quark/lepton residuals | `normalization_audit.csv`, `channel_resolved_summary.csv` |
| S6 | Numerical verification $\le 4.18\times 10^{-12}$; lifetime `-52.03%` / `-65.59%`; $M_*$ `5.722e14`, `7.339e14` (`+28.26%`), `7.605e14 g` (`+32.92%`) | `phase6_independent_crosscheck.csv`, `lifetime_comparison.csv`, `m_star_results.csv` |
| S7 | Shifts are prescription sensitivity, not physical uncertainties; explicit QCD/secondary/Kerr/greybody limits | Phase 5 & Phase 8 audits |

### Conclusion
| Item | Claim | Verification Source |
|---|---|---|
| Intro | Controlled, reproducible comparison (`v0.2-research-freeze` vs. `BlackHawk` v3.0 primary) | `provenance_manifest.csv` |
| 1 | Instantaneous `+140.08%`, `+105.94%`, Var D `+95.95%` diagnostic | `relative_sensitivity.csv` |
| 2 | $\gamma+3\nu$ (`1.00025` vs `1.00000`); `-9.78%` to `-27.84%` quark/lepton residuals | `channel_resolved_summary.csv` |
| 3 | `52.03%–65.59%` lifetime shift; $M_*$ at `13.8 Gyr` (`5.722e14`, `7.339e14`, `7.605e14 g`) | `lifetime_comparison.csv`, `m_star_results.csv` |
| 4 | Numerical verification ($\le 4.18\times 10^{-12}$) vs. physical validation boundary | `phase6_verification_audit.md` |

---

## 4. Comparison with Existing Abstract & Conclusion (`main.tex` lines 38 & 239)
- **Abstract**: Adds the verified $M_*$ findings (`5.722e14 -> 7.339e14 g`, `+28.26%`, `BH_pchip` `7.605e14 g`, `+32.92%`), numerical cross-check precision (`<= 4.18e-12`), and explicit `grav=0` $\gamma+3\nu$ framing, while removing nothing verified.
- **Conclusion**: Expands from a 4-sentence paragraph into 4 concise, numbered, evidence-backed conclusions that explicitly separate numerical verification from physical validation and align 1:1 with the Phase 8 Discussion draft.

---

## 5. Unresolved Citation or Scientific Issues
1. **Citations pending `references.bib` addition (only if Phase 8 Discussion is integrated)**: `Carr2021` (*Rep. Prog. Phys.* **84**, 116902) and `Coogan2021` (*Phys. Rev. Lett.* **126**, 171101).
2. **Unresolved Scientific Questions**: (a) Exact separation of spin-$1/2$ weight (`0.142` vs `~0.1466`) from near-threshold $\Gamma_s(E,M)$ shapes; (b) dense BlackHawk sampling in `[1e16, 1e18] g`; (c) missing local `life_evolutions.txt` for direct time-domain `BlackHawk_tot.x` comparison.
