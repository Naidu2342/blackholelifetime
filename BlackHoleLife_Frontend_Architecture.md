# BlackHoleLife — Frontend Architecture & Integration Proposal

**Target Snapshot:** `v0.2-research-freeze`  
**Project Root:** `c:\Users\Naidu\Downloads\blackholelifenewup`  
**Frozen Engine:** `black_hole_life_updated.ipynb` (9 cells; **must not be modified or refactored**)  
**Status:** Architecture & Integration Audit (Frontend Phase 1 — No Code Implemented Yet)

---

## 1. Project Root & Existing Inventory

All existing files at `c:\Users\Naidu\Downloads\blackholelifenewup` remain untouched:
- **Frozen Physics Notebook**: `black_hole_life_updated.ipynb` (Cells 0–8)
- **Preserved Backups**: `black_hole_life_updated.ipynb.bak`, `black_hole_life_updated.phase1.bak.ipynb`
- **Frozen Documentation**: `BlackHoleLife_Scientific_Scope_and_Limitations.md`, `BlackHoleLife_Reproducibility_Audit.md`, `BlackHoleLife_Release_Freeze_Summary.md`, `BlackHoleLife_Final_Project_Report.pdf`
- **Frozen Benchmark Archive**: `BlackHoleLife_Benchmark/README.md`, `benchmark_snapshot/` (`benchmark_summary.csv`, `channel_power_fractions.csv`, `mdot_vs_mass.png`), `verify_configs/`
- **External Reference Source**: `BlackHawk_Audit_Package/`

---

## 2. Safe, Non-Invasive Notebook Integration Strategy

To expose `black_hole_life_updated.ipynb` via FastAPI **without modifying or refactoring the notebook**:

1. **Read-Only AST/JSON Loader (`backend/notebook_loader.py`)**:
   - At FastAPI startup (`lifespan`), read `black_hole_life_updated.ipynb` with `json.loads(...)`.
   - Compute and log the SHA-256 hash of `black_hole_life_updated.ipynb` (optional integrity check against accidental edits).
   - Execute only `cell["cell_type"] == "code"` cells sequentially into an isolated dictionary namespace:
     ```python
     ns = {"__name__": "blackholelife_engine"}
     for idx, cell in enumerate(nb["cells"]):
         if cell["cell_type"] == "code":
             exec(compile("".join(cell["source"]), f"notebook_cell_{idx}", "exec"), ns)
     ```
   - Because `__name__ != "__main__"`, Cell 8's `if __name__ == "__main__":` benchmark/sensitivity runner does **not** auto-execute on import, and Cell 5's `run_interactive()` (which calls `input()`) is never invoked.
2. **Thread-Safe Execution**:
   - ODE integrations (`evolve_black_hole_mass`) and `quad` calls (`corrected_lifetime_years(..., mode="macgibbon_sm")`) are executed via `anyio.to_thread.run_sync(...)` so the FastAPI event loop stays responsive.
3. **JSON Safety Wrapper (`Infinity` / `NaN` Sanitization)**:
   - `critical_equilibrium_mass_kg` returns `math.inf` when `rho <= 0`, and `eddington_accretion_rate_kg_s` returns `math.inf` when `eta == 0`.
   - Standard JSON (`Starlette` / `FastAPI`) rejects `inf`/`nan` (`ValueError: Out of range float values`). The adapter **must** convert `math.inf` to `null` paired with an explicit boolean flag (e.g., `M_crit_is_infinite: true`).

---

## 3. Function-to-API Endpoint Mapping

### 3.1 Core Physics & Simulation Endpoints

| API Endpoint | Underlying Frozen Function(s) | Inputs (Validated via Pydantic) | Outputs | Physical Assumptions & Limitations |
|---|---|---|---|---|
| `GET /api/health` | Loader + `black_hole_life_updated.ipynb` metadata | None | Engine status, snapshot `v0.2-research-freeze`, notebook SHA-256 | Read-only status check |
| `POST /api/hawking/properties` | `hawking_temperature_K(M_kg, a=0.0)`, `hawking_power(M_kg, emissivity_factor=1.0)`, `hawking_mass_loss_rate_kg_s(...)`, `macgibbon_page_factor(M_kg)`, `corrected_lifetime_years(...)` | `M_kg` (or `M_solar`), `a` ($\|a_*\| \le 1$), `emission_model` (`schwarzschild_photon` \| `macgibbon_sm`), `emissivity_factor` | `T_K`, `P_hawk_W`, `dM_dt_kg_s`, `f_SM`, `tau_yr`, `tau0_yr` | $T_H$ is exact Kerr; `dM/dt` and $\tau$ are **Schwarzschild ($a_*=0$)** only (no coupled $M,a_*$ evolution). |
| `POST /api/evolution/simulate` | `evolve_black_hole_mass(M0_kg, t_span_s, rho, cs, eta, lambda_bondi, emissivity_factor, include_hawking, include_accretion, M_min_kg, M_max_kg, rtol, t_eval, emission_model)` | `M0_kg`, `t_max_yr`, `rho`, `cs`, `eta` ($0 \le \eta < 1$), `lambda_bondi`, `include_hawking`, `include_accretion`, `emission_model`, `n_points` ($\le 500$) | `t_yr[]`, `M_kg[]`, `M_solar[]`, `termination_reason`, `timescale_yr`, `regime`, `M_crit_kg`, `M_crit_is_infinite`, `nfev` | Constant $(\rho, c_s)$ Bondi accretion; no Eddington cap; Schwarzschild Hawking loss only; `n_points` downsamples `t_eval` for UI plotting. |
| `POST /api/models/compare` | `hawking_mass_loss_rate_kg_s`, `macgibbon_page_factor`, `corrected_lifetime_years` | Mass grid `M_kg[]` (capped at $\le 100$ points) | Side-by-side `schwarzschild_photon` vs. `macgibbon_sm` arrays (`f_SM`, `dM_dt`, `tau_yr`, ratio) | `macgibbon_sm` uses exponential Boltzmann threshold proxy + $\Lambda_{\text{QCD}} = 200\text{ MeV}$. |
| `POST /api/equilibrium/analyze` | `critical_equilibrium_mass_kg(rho, cs, eta, lambda_bondi, emissivity_factor, emission_model)`, `net_mass_change_rate_kg_s(...)` | `rho`, `cs`, `eta`, `lambda_bondi`, `emission_model`, optional `M_kg[]` sweep | `M_crit_kg`, `M_crit_is_infinite`, `dM_dt_hawking[]`, `dM_dt_bondi[]`, `dM_dt_net[]` | Assumes steady-state Bondi vs. Schwarzschild Hawking balance. |
| `POST /api/accretion/analyze` | `bondi_rate`, `accretion_luminosity_from_dotM`, `bh_mass_growth_rate_from_dotM`, `eddington_luminosity_W`, `eddington_accretion_rate_kg_s`, `implied_accretion_rate` | `M_kg`, `rho`, `cs`, `eta`, `lambda_bondi`, optional `observed_L_W` | `bondi_dotM_kg_s`, `natural_L_W`, `bh_growth_kg_s`, `L_Edd_W`, `dotM_Edd_kg_s`, `eddington_ratio`, optional `implied_dotM_kg_s` | Spherical, non-relativistic, zero-angular-momentum Bondi flow; Eddington limits shown as reference bounds only. |
| `GET /api/validation/run` | `run_validation_suite(verbose=False)`, `run_phase2_regression_tests(verbose=False)` | None | Phase 1 (7 tests) & Phase 2 (8 tests) pass/fail records & details | Runs live against the frozen notebook in ~0.5 s. |
| `GET /api/benchmarks/records` | Static reader for `BlackHoleLife_Benchmark/benchmark_snapshot/benchmark_summary.csv`, `channel_power_fractions.csv`, `README.md` | None | Six-mass BlackHawk v3.0 summary, channel fractions, $10^{18}\text{ g}$ (`Emin=1e-8`) & $5\times 10^{14}\text{ g}$ (`tot`) records | Read-only archived data from Kali Linux BlackHawk v3.0; does **not** execute BlackHawk. |

### 3.2 Legacy Heuristic / Technosignature Isolation
- `analyze_bh()` (Cell 5) and `mode="legacy_heuristic"` (Cell 2) are **excluded** from the 8 primary scientific UI tabs.
- If exposed at all for archival inspection, they must live under a separate `/api/legacy/diagnostics` route with an explicit UI badge: `[LEGACY / UNVALIDATED HEURISTIC — OUT OF PRIMARY SCIENTIFIC SCOPE]`.

---

## 4. Recommended Project & Folder Structure

Add `backend/` and `frontend/` alongside the frozen files without altering existing files:

```text
blackholelifenewup/
├── black_hole_life_updated.ipynb              # FROZEN
├── black_hole_life_updated.ipynb.bak          # FROZEN
├── black_hole_life_updated.phase1.bak.ipynb   # FROZEN
├── BlackHoleLife_Benchmark/                   # FROZEN
├── BlackHoleLife_*.md / .pdf                  # FROZEN
├── backend/
│   ├── main.py                                # FastAPI app, CORS, lifespan, routers
│   ├── notebook_loader.py                     # Read-only .ipynb loader + SHA-256 check
│   ├── schemas.py                             # Pydantic v2 request/response models + inf sanitizer
│   ├── benchmark_reader.py                    # CSV/JSON reader for BlackHoleLife_Benchmark/
│   └── tests/
│       └── test_api.py                        # FastAPI TestClient contract tests
└── frontend/
    ├── package.json
    ├── vite.config.ts
    ├── tailwind.config.ts
    ├── index.html
    └── src/
        ├── api/client.ts                      # Typed fetch client + error handling
        ├── types/physics.ts                   # TypeScript interfaces matching Pydantic schemas
        ├── components/
        │   ├── layout/ObservatoryShell.tsx    # Sidebar nav + freeze/scope status bar
        │   ├── common/ScientificPlot.tsx      # Plotly.js dark-observatory wrapper
        │   ├── common/AssumptionBanner.tsx    # Explicit model limitations & regime badges
        │   └── common/MetricCard.tsx          # SI / astrophysical unit-formatted readouts
        └── pages/
            ├── OverviewPage.tsx               # 1. Overview
            ├── SimulationLabPage.tsx          # 2. Simulation Lab
            ├── MassEvolutionPage.tsx          # 3. Mass Evolution
            ├── HawkingPropertiesPage.tsx      # 4. Hawking Properties
            ├── ModelComparisonPage.tsx        # 5. Model Comparison
            ├── EquilibriumAnalysisPage.tsx    # 6. Equilibrium Analysis
            ├── AccretionLabPage.tsx           # 7. Accretion Lab
            └── ValidationRecordsPage.tsx      # 8. Validation & Benchmark Records
```

---

## 5. Design Direction & Core UI Sections

- **Aesthetic**: Dark scientific observatory — deep navy/charcoal surfaces (`#070B14`, `#0F172A`, `#1E293B`), subtle cyan (`#22D3EE`) and violet (`#A78BFA`) accents, monospace numeric readouts (`JetBrains Mono` / `ui-monospace`) for scientific notation, clean sans-serif labels, and restrained `framer-motion` transitions.
- **Plotting Library**: **Plotly.js (`plotly.js-dist-min` + `react-plotly.js`)** — essential because BlackHoleLife spans 70+ orders of magnitude ($10^{-53}$ to $10^{66}\text{ yr}$, $10^{-8}$ to $10^{37}\text{ kg}$), requiring true log-10 axes, scientific exponent tick formatting, hover readouts, and SVG/PNG export.
- **Core UI Sections**:
  1. **Overview**: Frozen snapshot `v0.2-research-freeze` summary, model equations, live `/api/health` + validation badge (`15/15 PASS`).
  2. **Simulation Lab**: Unified parameter cockpit ($M_0$, $t_{\text{horizon}}$, $\rho, c_s, \eta, \lambda_B$, `emission_model`, ISM presets: HIM/WIM/CNM/Molecular Cloud) driving `evolve_black_hole_mass`.
  3. **Mass Evolution**: Interactive log-log/linear $M(t)$ trajectory plot, termination reason, timescale, and regime badge.
  4. **Hawking Properties**: $T_H(M, a_*)$ vs. spin $a_*$, $P_H$, $|\dot{M}|$, $f_{\text{SM}}(M)$, and `corrected_lifetime_years` with explicit warning that Kerr $T_H$ does not imply coupled $(M, a_*)$ evolution.
  5. **Model Comparison**: `schwarzschild_photon` vs. `macgibbon_sm` across $M \in [10^5, 10^{18}]\text{ kg}$ showing $f_{\text{SM}}(M)$ activation thresholds ($e^\pm, \mu^\pm$, QCD, $W/Z/H$) and $\text{SM}/\text{SB}$ ratio.
  6. **Equilibrium Analysis**: $M_{\text{crit}}$ solver + intersecting $|\dot{M}_{\text{Hawking}}(M)|$ and $\dot{M}_{\text{Bondi}}(M)$ curves showing the evaporation-to-accretion crossover.
  7. **Accretion Lab**: Bondi rate, radiative luminosity, $(1-\eta)\dot{M}_B$ growth, and Eddington reference comparison ($\dot{M}_B / \dot{M}_{\text{Edd}}$ warning when Bondi exceeds Eddington).
  8. **Validation & Benchmark Records**: Live Phase 1 (7/7) & Phase 2 (8/8) test runner + archived BlackHawk v3.0 6-mass table, channel fractions, $10^{18}\text{ g}$ (`Emin=1e-8`) & $5\times 10^{14}\text{ g}$ (`tot`) records, and QCD caveat.

---

## 6. Dependency & Environment Conflict Audit

### Verified Installed Toolchain
- **Backend Python (`3.13.14`)**: `fastapi 0.129.0`, `uvicorn 0.41.0`, `pydantic 2.13.4`, `starlette 0.52.1`, `numpy 2.3.1`, `scipy 1.17.1` — **all already installed** (no Python package installs needed).
- **Frontend Node**: `node v25.2.1`, `npm 11.6.2`, `npx` — **all already installed**.

### Potential Conflicts & Mitigations
1. **`math.inf` JSON Serialization**: `critical_equilibrium_mass_kg` and `eddington_accretion_rate_kg_s` can return `math.inf`. Mitigated by converting `inf` to `null` + boolean flag in `schemas.py`.
2. **Large Log-Time Integration (`t_horizon` vs. `evaporated`)**: If a user picks $M_0 = 10^{10}\text{ kg}$ with `t_horizon = 13.8 Gyr`, `evolve_black_hole_mass` terminates early at `evaporated` (~$1.87\times 10^4\text{ yr}$); `t_eval` must **not** be pre-populated with points beyond evaporation if `solve_ivp` terminates early, or `t_eval=None` should be used and the adaptive solver output downsampled to $\le 500$ points.
3. **CORS**: Vite (`http://localhost:5173`) calling FastAPI (`http://localhost:8000`) requires `CORSMiddleware` restricted to local dev origins.
4. **Windows Path & React/Plotly Bundle**: `plotly.js-dist-min` avoids Node/webpack polyfill issues in Vite. Note that `framer-motion` is installed in `frontend/` during Phase 3 (`npm install framer-motion`).

---

## 7. Phased Frontend Implementation Plan

- **Phase 1 (Current)**: Architecture & integration audit (`BlackHoleLife_Frontend_Architecture.md`) — **Complete**.
- **Phase 2 (Backend Adapter)**: Implement `backend/` (`notebook_loader.py`, `schemas.py`, `benchmark_reader.py`, `main.py`) + `pytest` contract tests verifying exact numerical parity with `black_hole_life_updated.ipynb`.
- **Phase 3 (Frontend Shell & Verification Views)**: Initialize `frontend/` (Vite + React + TS + Tailwind + `framer-motion` + Plotly.js), build `ObservatoryShell`, **Overview**, and **Validation & Benchmark Records**.
- **Phase 4 (Core Interactive Labs)**: Build **Simulation Lab**, **Mass Evolution**, **Hawking Properties**, and **Equilibrium Analysis**.
- **Phase 5 (Comparison, Accretion & Polish)**: Build **Model Comparison** and **Accretion Lab**, verify end-to-end browser flows, unit formatting, and assumption banners.

---

## 8. Features That Cannot Currently Be Implemented (Without Modifying Frozen Engine)

1. **Coupled Kerr $(M(t), a_*(t))$ Spin-Mass Evolution**: `dJ/dt` and spin-dependent greybody factors $f(M, a_*), g(M, a_*)$ do not exist in the frozen notebook.
2. **Interactive Energy-Resolved Spectra $d^2N/(dt\,dE)$**: `BlackHoleLife` computes integrated $f_{\text{SM}}(M)$ and $dM/dt$, not per-energy spectra (only static archived BlackHawk v3.0 CSVs exist for the 6 benchmark masses).
3. **Live BlackHawk v3.0 Execution from UI**: BlackHawk v3.0 requires Linux/GCC and lives in the Kali Linux VM.
4. **Time-Varying Environment $\rho(t), c_s(t)$ or Eddington-Capped ODE Integration**: `evolve_black_hole_mass` only supports constant $(\rho, c_s)$ unregulated Bondi accretion (Eddington limits are static reference diagnostics only).
5. **Direct `BlackHawk_tot.x` Initial $dM/dt$ Comparison at $5\times 10^{14}\text{ g}$**: Marked unavailable in the frozen benchmark record due to `life_evolutions.txt` output precision.
