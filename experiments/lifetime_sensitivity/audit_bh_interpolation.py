"""
Phase 4 — BlackHawk Benchmark Interpolation Robustness Audit (READ-ONLY).

Tests sensitivity of BH_interp(M) and derived M* (at t_age = 13.8 Gyr) to:
  1. Interpolation method: PCHIP(logM, logf), Linear(logM, logf), CubicSpline(logM, logf), Linear(logM, f)
  2. Anchor subset / leave-one-out tests:
     - Full 6 anchors: [1e8, 1e11, 1e13, 5e14, 1e16, 1e18] g
     - Drop truncated [1e8, 1e11]: [1e13, 5e14, 1e16, 1e18] g
     - Drop 1e16: [1e8, 1e11, 1e13, 5e14, 1e18] g
     - Drop 1e13: [1e8, 1e11, 5e14, 1e16, 1e18] g
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parent.parent.parent
NOTEBOOK_PATH = ROOT / "black_hole_life_updated.ipynb"
SUMMARY_CSV = ROOT / "BlackHoleLife_Benchmark" / "benchmark_snapshot" / "benchmark_summary.csv"
OUT_CSV = Path(__file__).resolve().parent / "bh_interpolation_robustness.csv"

EXPECTED_FROZEN_SHA256 = "c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e"


def load_frozen_constants() -> tuple[float, float, float]:
    raw = NOTEBOOK_PATH.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != EXPECTED_FROZEN_SHA256:
        raise RuntimeError(f"SHA mismatch: {sha}")
    nb = json.loads(raw.decode("utf-8"))
    ns = {"__name__": "bh_robustness_readonly"}
    for idx, cell in enumerate(nb["cells"]):
        if cell.get("cell_type") == "code":
            exec(compile("".join(cell["source"]), f"nb_cell_{idx}", "exec"), ns)
    return ns["MACGIBBON_ALPHA0_KG3_S"], ns["year_sec"], ns["M_planck"]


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


def make_interp(anchors_m: np.ndarray, anchors_f: np.ndarray, method: str):
    lm = np.log10(anchors_m)
    lf = np.log10(anchors_f)
    if method == "pchip_log_log":
        itp = PchipInterpolator(lm, lf)
        return lambda m_kg: float(10.0 ** float(itp(np.clip(math.log10(m_kg * 1e3), lm[0], lm[-1]))))
    if method == "linear_log_log":
        return lambda m_kg: float(10.0 ** float(np.interp(math.log10(m_kg * 1e3), lm, lf)))
    if method == "cubic_log_log":
        itp = CubicSpline(lm, lf, bc_type="natural")
        return lambda m_kg: max(0.5, float(10.0 ** float(itp(np.clip(math.log10(m_kg * 1e3), lm[0], lm[-1])))))
    if method == "linear_log_f":
        return lambda m_kg: float(np.interp(math.log10(m_kg * 1e3), lm, anchors_f))
    raise ValueError(method)


def main() -> None:
    alpha0, year_sec, M_planck = load_frozen_constants()
    t_age_s = 13.8 * 1e9 * year_sec

    anchors = {}
    with SUMMARY_CSV.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            m_g = float(row["mass_g"])
            f_val = (5.34131323e-11 / 5.34e-11) if abs(m_g - 1e18) < 1e10 else float(row["ratio_to_f1"])
            anchors[row["mass_g"]] = (m_g, f_val)

    subsets = {
        "all_6": ["1e8", "1e11", "1e13", "5e14", "1e16", "1e18"],
        "drop_truncated_1e8_1e11": ["1e13", "5e14", "1e16", "1e18"],
        "drop_1e16": ["1e8", "1e11", "1e13", "5e14", "1e18"],
        "drop_1e13": ["1e8", "1e11", "5e14", "1e16", "1e18"],
    }
    methods = ["pchip_log_log", "linear_log_log", "cubic_log_log", "linear_log_f"]

    rows = []
    ref_mstar = None
    for sub_name, keys in subsets.items():
        ms = np.array([anchors[k][0] for k in keys])
        fs = np.array([anchors[k][1] for k in keys])
        for method in methods:
            if sub_name != "all_6" and method not in ("pchip_log_log", "linear_log_log"):
                continue
            fn = make_interp(ms, fs, method)
            ln_star = brentq(
                lambda lnm: tau_quad_s(math.exp(lnm), fn, alpha0, M_planck) - t_age_s,
                math.log(4.0e11),
                math.log(1.5e12),
                xtol=1e-14,
                rtol=1e-13,
            )
            m_star_g = math.exp(ln_star) * 1e3
            if sub_name == "all_6" and method == "pchip_log_log":
                ref_mstar = m_star_g
            tau_5e16_yr = tau_quad_s(5e13, fn, alpha0, M_planck) / year_sec
            rows.append({
                "anchor_subset": sub_name,
                "method": method,
                "M_star_13_8Gyr_g": f"{m_star_g:.6e}",
                "shift_vs_ref_pct": f"{(m_star_g - ref_mstar) / ref_mstar * 100.0:+.4f}",
                "f_at_M_star": f"{fn(m_star_g * 1e-3):.4f}",
                "f_at_5e16g": f"{fn(5e13):.4f}",
                "tau_at_5e16g_yr": f"{tau_5e16_yr:.4e}",
            })

    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
