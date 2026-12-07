"""
Phase 6 — Independent Numerical Verification & Provenance Manifest (READ-ONLY).

Performs independent cross-checks using Gauss-Legendre quadrature in ln(M)
(independent of scipy.integrate.quad in u=M^3 and DOP853 ODE) and builds
validation/provenance_manifest.csv with SHA-256 hashes of all key assets.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK_PATH = ROOT / "black_hole_life_updated.ipynb"
AUDIT_DIR = ROOT / "validation"
AUDIT_DIR.mkdir(parents=True, exist_ok=True)
OUT_MANIFEST = AUDIT_DIR / "provenance_manifest.csv"
OUT_XCHECK = AUDIT_DIR / "phase6_independent_crosscheck.csv"

EXPECTED_NB_SHA256 = "c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e"

BARE_QUARKS_EV = {
    "u_quarks": 2.16e6,
    "d_quarks": 4.67e6,
    "s_quarks": 93.4e6,
    "c_quarks": 1.27e9,
    "b_quarks": 4.18e9,
    "t_quarks": 172.7e9,
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_frozen_constants():
    raw = NOTEBOOK_PATH.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    assert sha == EXPECTED_NB_SHA256, f"Notebook SHA mismatch: {sha}"
    nb = json.loads(raw.decode("utf-8"))
    ns = {"__name__": "phase6_independent"}
    for idx, cell in enumerate(nb["cells"]):
        if cell.get("cell_type") == "code":
            exec(compile("".join(cell["source"]), f"nb_cell_{idx}", "exec"), ns)
    return ns, sha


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


def tau_gauss_legendre_lnm(M_kg: float, channels: list[tuple], ns: dict, n_pts: int = 96) -> float:
    """
    Independent coordinate (x = ln M) and independent quadrature (composite Gauss-Legendre)
    without calling scipy.integrate.quad or u = M^3.
    tau = int_{M_min}^{M_0} M^3 / (alpha0 * f_SM(M)) d(ln M)
    """
    alpha0 = ns["MACGIBBON_ALPHA0_KG3_S"]
    M_min = min(ns["M_planck"], 1e-6 * M_kg)
    nodes, weights = np.polynomial.legendre.leggauss(n_pts)
    # Split into sub-intervals across decades for sharp threshold resolution
    edges = np.linspace(math.log(M_min), math.log(M_kg), 12)
    total = 0.0
    for a, b in zip(edges[:-1], edges[1:]):
        half = 0.5 * (b - a)
        mid = 0.5 * (a + b)
        x = mid + half * nodes
        w = half * weights
        for xi, wi in zip(x, w):
            m = math.exp(float(xi))
            total += float(wi) * (m**3) / (alpha0 * eval_f_sm(m, channels, ns))
    return total


def main() -> None:
    ns, nb_sha = load_frozen_constants()
    year_sec = ns["year_sec"]
    base = ns["SM_MASSIVE_CHANNELS"]

    # 1. Provenance manifest
    asset_paths = [
        NOTEBOOK_PATH,
        ROOT / "BlackHoleLife_Benchmark" / "benchmark_snapshot" / "benchmark_summary.csv",
        ROOT / "BlackHoleLife_Benchmark" / "benchmark_snapshot" / "channel_power_fractions.csv",
        ROOT / "BlackHoleLife_Benchmark" / "benchmark_snapshot" / "analyze_blackhawk_v2.py",
        ROOT / "experiments" / "qcd_quark_ablation.py",
        ROOT / "experiments" / "generate_publication_evidence.py",
        ROOT / "experiments" / "publication_evidence" / "ablation_results.csv",
        ROOT / "experiments" / "channel_resolved_analysis" / "run_channel_resolved_analysis.py",
        ROOT / "experiments" / "channel_resolved_analysis" / "channel_resolved.csv",
        ROOT / "experiments" / "lifetime_sensitivity" / "run_lifetime_sensitivity.py",
        ROOT / "experiments" / "lifetime_sensitivity" / "lifetime_comparison.csv",
        ROOT / "experiments" / "lifetime_sensitivity" / "compute_m_star.py",
        ROOT / "experiments" / "lifetime_sensitivity" / "m_star_results.csv",
        ROOT / "experiments" / "lifetime_sensitivity" / "audit_bh_interpolation.py",
        ROOT / "experiments" / "lifetime_sensitivity" / "bh_interpolation_robustness.csv",
        ROOT / "experiments" / "run_full_validation.py",
        ROOT / "validation" / "numerical_checks.py",
        ROOT / "validation" / "checksum_verification.py",
    ]
    manifest_rows = []
    for p in asset_paths:
        manifest_rows.append({
            "relative_path": str(p.relative_to(ROOT)).replace("\\", "/"),
            "size_bytes": p.stat().st_size,
            "sha256": sha256_file(p),
        })
    with OUT_MANIFEST.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["relative_path", "size_bytes", "sha256"])
        w.writeheader()
        w.writerows(manifest_rows)

    # 2. Independent Gauss-Legendre in ln(M) cross-check against quad(u=M^3) CSVs
    ch_C = list(base)
    ch_B = [
        (n, d, w, BARE_QUARKS_EV[n] if n in BARE_QUARKS_EV else m, b)
        for n, d, w, m, b in base
    ]

    prior_tau = {}
    with (ROOT / "experiments" / "lifetime_sensitivity" / "lifetime_comparison.csv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            prior_tau[row["mass_g"]] = {"C": float(row["tau_C_s"]), "B": float(row["tau_B_s"])}

    prior_mstar = {}
    with (ROOT / "experiments" / "lifetime_sensitivity" / "m_star_results.csv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["age_gyr"] == "13.8":
                prior_mstar[row["prescription"]] = float(row["M_star_g"])

    xcheck_rows = []
    for m_str, m_kg in [("5.000000e+14", 5e11), ("1.000000e+16", 1e13), ("1.000000e+18", 1e15)]:
        for label, ch in [("C", ch_C), ("B", ch_B)]:
            t_gl = tau_gauss_legendre_lnm(m_kg, ch, ns)
            t_ref = prior_tau[m_str][label]
            rel_err = abs(t_gl - t_ref) / t_ref
            xcheck_rows.append({
                "quantity": f"tau({m_str}_g)",
                "variant": label,
                "independent_GL_lnM": f"{t_gl:.12e}",
                "prior_quad_uM3": f"{t_ref:.12e}",
                "rel_diff": f"{rel_err:.3e}",
            })

    t_13_8_s = 13.8 * 1e9 * year_sec
    for label, ch in [("C", ch_C), ("B", ch_B)]:
        ln_star = brentq(
            lambda lnm: tau_gauss_legendre_lnm(math.exp(lnm), ch, ns, n_pts=64) - t_13_8_s,
            math.log(4e11),
            math.log(1.5e12),
            xtol=1e-14,
            rtol=1e-13,
        )
        m_star_g = math.exp(ln_star) * 1e3
        m_ref = prior_mstar[label]
        xcheck_rows.append({
            "quantity": "M_star(13.8Gyr)_g",
            "variant": label,
            "independent_GL_lnM": f"{m_star_g:.10e}",
            "prior_quad_uM3": f"{m_ref:.10e}",
            "rel_diff": f"{abs(m_star_g - m_ref)/m_ref:.3e}",
        })

    with OUT_XCHECK.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(xcheck_rows[0].keys()))
        w.writeheader()
        w.writerows(xcheck_rows)

    for r in xcheck_rows:
        print(r)


if __name__ == "__main__":
    main()
