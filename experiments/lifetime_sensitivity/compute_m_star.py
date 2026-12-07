"""
Isolated, READ-ONLY Critical Evaporation Mass M* Calculation: tau(M*) = t_age.

Computes M* for t_age = 13.7 Gyr and 13.8 Gyr across:
  - Variant C (Frozen BlackHoleLife baseline: 200 MeV QCD floor)
  - Variant A (Bare u, d; 200 MeV floor for s, gluons)
  - Variant B (Bare 6 quarks; 200 MeV floor for gluons)
  - Variant D (Diagnostic only: Variant B + massless gluons; unphysical low-T baseline)
  - BH_interp (Piecewise PCHIP / linear log-log interpolation of BlackHawk 6-mass anchors)

Verifies:
  - Frozen notebook SHA-256
  - Parity with lifetime_comparison.csv
  - Strict monotonicity over [4e14, 1.5e15] g
  - Root residuals via independent quad AND DOP853 ODE evaluation
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
from datetime import datetime
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parent.parent.parent
NOTEBOOK_PATH = ROOT / "black_hole_life_updated.ipynb"
SUMMARY_CSV = ROOT / "BlackHoleLife_Benchmark" / "benchmark_snapshot" / "benchmark_summary.csv"
LIFETIME_CSV = Path(__file__).resolve().parent / "lifetime_comparison.csv"
OUT_DIR = Path(__file__).resolve().parent

EXPECTED_FROZEN_SHA256 = "c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e"
TARGET_AGES_GYR = [13.7, 13.8]

BARE_QUARKS_EV = {
    "u_quarks": 2.16e6,
    "d_quarks": 4.67e6,
    "s_quarks": 93.4e6,
    "c_quarks": 1.27e9,
    "b_quarks": 4.18e9,
    "t_quarks": 172.7e9,
}


def load_frozen_readonly() -> tuple[dict, str]:
    raw = NOTEBOOK_PATH.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != EXPECTED_FROZEN_SHA256:
        raise RuntimeError(f"FROZEN NOTEBOOK SHA-256 MISMATCH: {sha}")
    nb = json.loads(raw.decode("utf-8"))
    ns = {"__name__": "m_star_readonly"}
    for idx, cell in enumerate(nb["cells"]):
        if cell.get("cell_type") == "code":
            exec(compile("".join(cell["source"]), f"nb_cell_{idx}", "exec"), ns)
    return ns, sha


def build_variant_channels(base_channels: list[tuple], variant: str) -> list[tuple]:
    out = []
    for name, dof, weight, mass_eV, beta_s in base_channels:
        if variant == "C":
            m_new = mass_eV
        elif variant == "A":
            m_new = BARE_QUARKS_EV[name] if name in ("u_quarks", "d_quarks") else mass_eV
        elif variant == "B":
            m_new = BARE_QUARKS_EV[name] if name in BARE_QUARKS_EV else mass_eV
        elif variant == "D":
            if name in BARE_QUARKS_EV:
                m_new = BARE_QUARKS_EV[name]
            elif name == "gluons":
                m_new = 0.0
            else:
                m_new = mass_eV
        else:
            raise ValueError(variant)
        out.append((name, dof, weight, m_new, beta_s))
    return out


def eval_f_sm(M_kg: float, channels: list[tuple], ns: dict) -> float:
    T_K = ns["hawking_temperature_K"](M_kg, a=0.0)
    kT_eV = (ns["kB"] * T_K) / ns["eV_to_J"]
    f_val = 1.0
    for _name, dof, weight, mass_eV, beta_s in channels:
        if mass_eV == 0.0:
            f_val += dof * weight
        else:
            arg = mass_eV / (beta_s * kT_eV)
            if arg < 700.0:
                f_val += dof * weight * math.exp(-arg)
    return f_val


def tau_quad_s(M_kg: float, f_func, alpha0: float, M_planck: float) -> float:
    M_min = min(M_planck, 1e-6 * M_kg)
    u_min, u_max = M_min**3, M_kg**3
    pts = [10.0 ** (3.0 * p) for p in range(2, 16) if M_min < 10.0**p < M_kg]
    val, _ = quad(
        lambda u: 1.0 / (3.0 * alpha0 * f_func(u ** (1.0 / 3.0))),
        u_min,
        u_max,
        points=pts if pts else None,
        epsabs=0.0,
        epsrel=1e-12,
        limit=400,
    )
    return float(val)


def tau_ode_s(M_kg: float, f_func, alpha0: float, M_planck: float) -> float:
    M_min = min(M_planck, 1e-6 * M_kg)
    u0, u_min = M_kg**3, M_min**3
    t_est = u0 / (3.0 * alpha0)

    def rhs(_t, y):
        u = max(y[0], u_min)
        return [-3.0 * alpha0 * f_func(u ** (1.0 / 3.0))]

    def ev_evap(_t, y):
        return y[0] - u_min

    ev_evap.terminal = True
    ev_evap.direction = -1

    sol = solve_ivp(
        rhs,
        (0.0, 2.0 * t_est),
        [u0],
        method="DOP853",
        events=ev_evap,
        rtol=1e-11,
        atol=1e-15 * u0,
        max_step=0.05 * t_est,
    )
    if sol.t_events[0].size == 0:
        raise RuntimeError("DOP853 did not reach M_min")
    return float(sol.t_events[0][0])


def main() -> None:
    ns, nb_sha = load_frozen_readonly()
    alpha0 = ns["MACGIBBON_ALPHA0_KG3_S"]
    year_sec = ns["year_sec"]
    M_planck = ns["M_planck"]
    base_channels = ns["SM_MASSIVE_CHANNELS"]

    variants = {v: build_variant_channels(base_channels, v) for v in ("C", "A", "B", "D")}
    f_funcs = {v: (lambda m_kg, ch=ch: eval_f_sm(m_kg, ch, ns)) for v, ch in variants.items()}

    # Load BlackHawk 6-mass anchors (refined Emin=1e-8 at 1e18 g)
    bh_m_g, bh_f = [], []
    with SUMMARY_CSV.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            m_g = float(row["mass_g"])
            f_val = (5.34131323e-11 / 5.34e-11) if abs(m_g - 1e18) < 1e10 else float(row["ratio_to_f1"])
            bh_m_g.append(m_g)
            bh_f.append(f_val)

    log_m = np.log10(np.array(bh_m_g))
    log_f = np.log10(np.array(bh_f))
    pchip_logf = PchipInterpolator(log_m, log_f)

    def f_bh_pchip(M_kg: float) -> float:
        lm = math.log10(M_kg * 1e3)
        if lm <= 8.0:
            return bh_f[0]
        if lm >= 18.0:
            return bh_f[-1]
        return float(10.0 ** float(pchip_logf(lm)))

    def f_bh_linear(M_kg: float) -> float:
        lm = math.log10(M_kg * 1e3)
        return float(10.0 ** float(np.interp(lm, log_m, log_f)))

    f_funcs["BH_pchip"] = f_bh_pchip
    f_funcs["BH_linear"] = f_bh_linear

    # 1. Parity check against lifetime_comparison.csv at 5e14 g
    prior_5e14 = {}
    with LIFETIME_CSV.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if abs(float(row["mass_g"]) - 5e14) < 1e8:
                prior_5e14 = {
                    "C": float(row["tau_C_s"]),
                    "A": float(row["tau_A_s"]),
                    "B": float(row["tau_B_s"]),
                    "D": float(row["tau_D_s"]),
                    "BH_pchip": float(row["tau_BH_interp_s"]),
                }
    parity_errs = {
        k: abs(tau_quad_s(5e11, f_funcs[k], alpha0, M_planck) - v) / v
        for k, v in prior_5e14.items()
    }

    # 2. Monotonicity check over [4e14, 1.5e15] g (9 log-spaced points)
    mono_grid_g = np.geomspace(4e14, 1.5e15, 9)
    mono_ok = {}
    for k, fn in f_funcs.items():
        vals = [tau_quad_s(mg * 1e-3, fn, alpha0, M_planck) for mg in mono_grid_g]
        mono_ok[k] = all(vals[i + 1] > vals[i] for i in range(len(vals) - 1))

    # 3. Solve tau(M*) = t_age via brentq in ln(M_kg)
    rows = []
    baseline_mstar: dict[float, float] = {}

    for age_gyr in TARGET_AGES_GYR:
        t_age_s = age_gyr * 1e9 * year_sec
        for k in ("C", "A", "B", "D", "BH_pchip", "BH_linear"):
            fn = f_funcs[k]
            lo_kg, hi_kg = 4.0e11, 1.5e12  # 4e14 g to 1.5e15 g
            f_lo = tau_quad_s(lo_kg, fn, alpha0, M_planck) - t_age_s
            f_hi = tau_quad_s(hi_kg, fn, alpha0, M_planck) - t_age_s
            if not (f_lo < 0.0 and f_hi > 0.0):
                raise RuntimeError(f"Bracket failed for {k} at {age_gyr} Gyr: {f_lo}, {f_hi}")

            ln_star = brentq(
                lambda ln_m: tau_quad_s(math.exp(ln_m), fn, alpha0, M_planck) - t_age_s,
                math.log(lo_kg),
                math.log(hi_kg),
                xtol=1e-15,
                rtol=1e-14,
                maxiter=100,
            )
            m_star_kg = math.exp(ln_star)
            m_star_g = m_star_kg * 1e3

            # Independent verification at root
            t_check_quad_s = tau_quad_s(m_star_kg, fn, alpha0, M_planck)
            t_check_ode_s = tau_ode_s(m_star_kg, fn, alpha0, M_planck)
            rel_res_quad = abs(t_check_quad_s - t_age_s) / t_age_s
            rel_res_ode = abs(t_check_ode_s - t_age_s) / t_age_s
            f_at_mstar = fn(m_star_kg)

            if k == "C":
                baseline_mstar[age_gyr] = m_star_g

            rel_vs_c_pct = (m_star_g - baseline_mstar[age_gyr]) / baseline_mstar[age_gyr] * 100.0
            rows.append({
                "age_gyr": f"{age_gyr:.1f}",
                "prescription": k,
                "M_star_g": f"{m_star_g:.10e}",
                "M_star_5e14_units": f"{m_star_g / 5e14:.6f}",
                "f_SM_at_M_star": f"{f_at_mstar:.6f}",
                "tau_quad_gyr": f"{t_check_quad_s / (1e9 * year_sec):.12f}",
                "tau_ode_gyr": f"{t_check_ode_s / (1e9 * year_sec):.12f}",
                "rel_residual_quad": f"{rel_res_quad:.3e}",
                "rel_residual_ode": f"{rel_res_ode:.3e}",
                "rel_diff_vs_C_pct": f"{rel_vs_c_pct:.6f}",
                "monotonic": str(mono_ok[k]),
                "status": "PASS" if (mono_ok[k] and rel_res_quad < 1e-11 and rel_res_ode < 1e-9) else "FAIL",
            })

    with (OUT_DIR / "m_star_results.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    max_parity = max(parity_errs.values())
    all_mono = all(mono_ok.values())
    max_quad_res = max(float(r["rel_residual_quad"]) for r in rows)
    max_ode_res = max(float(r["rel_residual_ode"]) for r in rows)

    val_lines = [
        "Critical Evaporation Mass M* — Validation Log",
        f"Generated: {datetime.now().isoformat(timespec='seconds')}",
        f"Frozen Notebook SHA-256: {nb_sha}",
        "-" * 72,
        f"[{'PASS' if nb_sha == EXPECTED_FROZEN_SHA256 else 'FAIL'}] 1. Frozen notebook SHA-256 unchanged",
        f"[{'PASS' if max_parity < 1e-12 else 'FAIL'}] 2. Parity with lifetime_comparison.csv (5e14 g): max_rel={max_parity:.3e}",
        f"[{'PASS' if all_mono else 'FAIL'}] 3. Strict monotonicity over [4e14, 1.5e15] g: all={all_mono}",
        f"[{'PASS' if max_quad_res < 1e-11 else 'FAIL'}] 4. Brent root quad residuals: max_rel={max_quad_res:.3e}",
        f"[{'PASS' if max_ode_res < 1e-9 else 'FAIL'}] 5. Independent DOP853 ODE residuals at M*: max_rel={max_ode_res:.3e}",
    ]
    (OUT_DIR / "m_star_validation.txt").write_text("\n".join(val_lines) + "\n", encoding="utf-8")
    print("\n".join(val_lines))
    if any(line.startswith("[FAIL]") for line in val_lines):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
