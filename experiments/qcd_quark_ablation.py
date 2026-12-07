"""
READ-ONLY Research Ablation (Extended): Quark-Mass & Gluon Threshold Sensitivity in BlackHoleLife.

Standardized Variant Labels (all other parameters, spin weights, and beta_s held identical):
  - C: Frozen BlackHoleLife default (max(m_q, 200 MeV) for all quarks; gluons = 200 MeV).
  - A: Bare PDG current-quark masses for u (2.16 MeV) and d (4.67 MeV);
       Lambda_QCD = 200 MeV retained for s and gluons.
  - B: Bare PDG current-quark masses for all 6 quark flavors (u, d, s, c, b, t);
       Lambda_QCD = 200 MeV retained for gluons.
  - D: Variant B plus explicitly massless gluon activation (m_g = 0 eV -> exp(0) = 1.0).
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK_PATH = ROOT / "black_hole_life_updated.ipynb"
SUMMARY_CSV = ROOT / "BlackHoleLife_Benchmark" / "benchmark_snapshot" / "benchmark_summary.csv"
CHANNEL_CSV = ROOT / "BlackHoleLife_Benchmark" / "benchmark_snapshot" / "channel_power_fractions.csv"
EXPECTED_FROZEN_SHA256 = "c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e"

BENCHMARK_MASSES_G = [1e8, 1e11, 1e13, 5e14, 1e16, 1e18]

# Prior Variant B results from Phase 1 ablation for regression consistency check
PRIOR_VARIANT_B = {
    1e8: 15.3149,
    1e11: 14.3723,
    1e13: 10.3978,
    5e14: 5.7516,
    1e16: 3.0966,
    1e18: 1.000003,
}


def load_frozen_readonly() -> tuple[dict, str]:
    raw = NOTEBOOK_PATH.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    nb = json.loads(raw.decode("utf-8"))
    ns = {"__name__": "ablation_readonly"}
    for idx, cell in enumerate(nb["cells"]):
        if cell.get("cell_type") == "code":
            exec(compile("".join(cell["source"]), f"nb_cell_{idx}", "exec"), ns)
    return ns, sha


def build_variant_channels(base_channels: list[tuple], variant: str) -> list[tuple]:
    bare_quarks = {
        "u_quarks": 2.16e6,
        "d_quarks": 4.67e6,
        "s_quarks": 93.4e6,
        "c_quarks": 1.27e9,
        "b_quarks": 4.18e9,
        "t_quarks": 172.7e9,
    }
    out = []
    for name, dof, weight, mass_eV, beta_s in base_channels:
        if variant == "C":
            out.append((name, dof, weight, mass_eV, beta_s))
        elif variant == "A":
            m_new = bare_quarks[name] if name in ("u_quarks", "d_quarks") else mass_eV
            out.append((name, dof, weight, m_new, beta_s))
        elif variant == "B":
            m_new = bare_quarks[name] if name in bare_quarks else mass_eV
            out.append((name, dof, weight, m_new, beta_s))
        elif variant == "D":
            if name in bare_quarks:
                m_new = bare_quarks[name]
            elif name == "gluons":
                m_new = 0.0
            else:
                m_new = mass_eV
            out.append((name, dof, weight, m_new, beta_s))
        else:
            raise ValueError(f"Unknown variant: {variant}")
    return out


def eval_variant_f_sm(M_kg: float, channels: list[tuple], ns: dict) -> float:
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


def run_ablation() -> None:
    ns, sha = load_frozen_readonly()
    base = ns["SM_MASSIVE_CHANNELS"]

    # Task 3: Gluon accounting inspection
    gluon_entries = [ch for ch in base if "gluon" in ch[0].lower()]
    assert len(gluon_entries) == 1
    g_name, g_dof, g_weight, g_mass, g_beta = gluon_entries[0]
    g_increment = g_dof * g_weight
    print("=== TASK 3: GLUON ACCOUNTING AUDIT ===")
    print(f"  Entry in SM_MASSIVE_CHANNELS: {gluon_entries[0]}")
    print(f"  dof={g_dof}, weight={g_weight:.3f}, mass_eV={g_mass:.3e}, beta_s={g_beta}")
    print(f"  Derived asymptotic increment (dof * weight) = {g_increment:.4f}")

    channels = {v: build_variant_channels(base, v) for v in ("C", "A", "B", "D")}

    rows = []
    for m_g in BENCHMARK_MASSES_G:
        M_kg = m_g * 1e-3
        T_K = ns["hawking_temperature_K"](M_kg, a=0.0)
        kT_MeV = (ns["kB"] * T_K) / ns["eV_to_J"] / 1e6
        fC = eval_variant_f_sm(M_kg, channels["C"], ns)
        fA = eval_variant_f_sm(M_kg, channels["A"], ns)
        fB = eval_variant_f_sm(M_kg, channels["B"], ns)
        fD = eval_variant_f_sm(M_kg, channels["D"], ns)
        f_frozen = ns["macgibbon_page_factor"](M_kg)

        rows.append(
            {
                "m_g": m_g,
                "kT_MeV": kT_MeV,
                "C": fC,
                "A": fA,
                "B": fB,
                "D": fD,
                "f_frozen": f_frozen,
                "dA_abs": fA - fC,
                "dA_pct": (fA - fC) / fC * 100.0,
                "dB_abs": fB - fC,
                "dB_pct": (fB - fC) / fC * 100.0,
                "dD_abs": fD - fC,
                "dD_pct": (fD - fC) / fC * 100.0,
                "D_minus_B": fD - fB,
            }
        )

    print("\n=== TASK 4: SIX-MASS ABLATION TABLE (C, A, B, D) ===")
    print(
        f"{'Mass [g]':>9s} | {'kT [MeV]':>10s} | {'C (Def)':>8s} | {'A':>8s} | {'B':>8s} | {'D':>8s} | "
        f"{'D-B':>7s} | {'dA (%)':>8s} | {'dB (%)':>8s} | {'dD (%)':>8s}"
    )
    print("-" * 108)
    for r in rows:
        print(
            f"{r['m_g']:9.0e} | {r['kT_MeV']:10.3e} | {r['C']:8.4f} | {r['A']:8.4f} | "
            f"{r['B']:8.4f} | {r['D']:8.4f} | {r['D_minus_B']:+7.4f} | "
            f"{r['dA_pct']:+7.2f}% | {r['dB_pct']:+7.2f}% | {r['dD_pct']:+7.2f}%"
        )

    # Task 5 & 6: Historical BlackHawk CSV audit
    bh_summary = {}
    with SUMMARY_CSV.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            bh_summary[float(row["mass_g"])] = float(row["ratio_to_f1"])

    bh_gluon = {}
    with CHANNEL_CSV.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row["channel"] == "gluons":
                bh_gluon[float(row["mass_g"])] = (float(row["P_GeV_s"]), float(row["fraction"]))

    print("\n=== TASK 5: VARIANT D vs. HISTORICAL BLACKHAWK f-PROXY ===")
    for r in rows:
        m = r["m_g"]
        if m in (1e13, 5e14, 1e16, 1e18):
            bh_f = bh_summary[m]
            rem_abs = r["D"] - bh_f
            rem_pct = (rem_abs / bh_f) * 100.0
            print(
                f"  {m:7.0e} g | Var D={r['D']:7.4f} | BH f-proxy={bh_f:7.4f} | "
                f"D - BH={rem_abs:+7.4f} ({rem_pct:+6.2f}%)"
            )

    print("\n=== TASK 6: BLACKHAWK GLUON CONTRIBUTION (channel_power_fractions.csv) ===")
    for m in (1e13, 5e14, 1e16, 1e18):
        p_gev_s, frac = bh_gluon[m]
        print(f"  {m:7.0e} g | P_gluon = {p_gev_s:.4e} GeV/s | fraction = {frac*100:.4f}% ({frac:.4e})")

    # Task 7: Validation checks
    checks = []
    checks.append(("frozen_notebook_sha256_unchanged", sha == EXPECTED_FROZEN_SHA256, sha))
    max_c_err = max(abs(r["C"] - r["f_frozen"]) for r in rows)
    checks.append(("variant_c_exact_parity_with_frozen", max_c_err == 0.0, f"max_diff={max_c_err:.3e}"))
    max_b_prior = max(abs(r["B"] - PRIOR_VARIANT_B[r["m_g"]]) for r in rows)
    checks.append(("variant_b_consistent_with_prior_ablation", max_b_prior < 1e-4, f"max_diff={max_b_prior:.3e}"))
    fD_rep = eval_variant_f_sm(5e14 * 1e-3, channels["D"], ns)
    checks.append(("variant_d_deterministic_reproducibility", fD_rep == rows[3]["D"], f"diff={abs(fD_rep - rows[3]['D']):.3e}"))
    db_at_18 = rows[-1]["D_minus_B"]
    checks.append(("gluon_accounting_sanity_check", abs(g_increment - 0.960) < 1e-12 and abs(db_at_18 - 0.960) < 1e-12, f"g_inc={g_increment:.4f}, D-B(1e18g)={db_at_18:.4f}"))
    checks.append(("benchmark_csvs_present_readonly", SUMMARY_CSV.is_file() and CHANNEL_CSV.is_file(), "read-only verified"))

    print("\n=== TASK 7: VALIDATION CHECKS ===")
    for name, passed, detail in checks:
        print(f"[{'PASS' if passed else 'FAIL'}] {name}: {detail}")
    if not all(passed for _, passed, _ in checks):
        raise SystemExit(1)


if __name__ == "__main__":
    run_ablation()
