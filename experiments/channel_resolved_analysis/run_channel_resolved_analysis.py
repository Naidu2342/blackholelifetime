"""
Isolated, READ-ONLY Channel-Resolved Comparison: Historical BlackHawk vs BlackHoleLife Variant B.

Preservation guarantees:
- Does NOT modify black_hole_life_updated.ipynb, frozen physics engine, historical CSVs, or tests.
- Verifies frozen notebook SHA-256 before running.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
from datetime import datetime
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent
NOTEBOOK_PATH = ROOT / "black_hole_life_updated.ipynb"
SUMMARY_CSV = ROOT / "BlackHoleLife_Benchmark" / "benchmark_snapshot" / "benchmark_summary.csv"
CHANNEL_CSV = ROOT / "BlackHoleLife_Benchmark" / "benchmark_snapshot" / "channel_power_fractions.csv"
OUT_DIR = Path(__file__).resolve().parent

EXPECTED_FROZEN_SHA256 = "c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e"
TARGET_MASSES = ["1e13", "5e14", "1e16"]
AUDIT_MASSES = ["1e13", "5e14", "1e16", "1e18"]

BARE_QUARKS_EV = {
    "u_quarks": 2.16e6,
    "d_quarks": 4.67e6,
    "s_quarks": 93.4e6,
    "c_quarks": 1.27e9,
    "b_quarks": 4.18e9,
    "t_quarks": 172.7e9,
}

# Mapping from BlackHoleLife SM_MASSIVE_CHANNELS groups to BlackHawk channel names
# Note: W+- and Z0 are split into _T and _L in BlackHoleLife, combined in BlackHawk.
CHANNEL_GROUPS = [
    ("photon+neutrinos", "massless_baseline", ["photon", "neutrinos"], []),
    ("electron", "leptons", ["electron"], ["e+-"]),
    ("muon", "leptons", ["muon"], ["mu+-"]),
    ("tau", "leptons", ["tau"], ["tau+-"]),
    ("up", "quarks", ["up"], ["u_quarks"]),
    ("down", "quarks", ["down"], ["d_quarks"]),
    ("strange", "quarks", ["strange"], ["s_quarks"]),
    ("charm", "quarks", ["charm"], ["c_quarks"]),
    ("bottom", "quarks", ["bottom"], ["b_quarks"]),
    ("top", "quarks", ["top"], ["t_quarks"]),
    ("gluons", "gluons", ["gluons"], ["gluons"]),
    ("W+-", "EW_higgs", ["W+-"], ["W+-_T", "W+-_L"]),
    ("Z0", "EW_higgs", ["Z0"], ["Z0_T", "Z0_L"]),
    ("higgs", "EW_higgs", ["higgs"], ["H0"]),
]


def load_frozen_readonly() -> tuple[dict, str]:
    raw = NOTEBOOK_PATH.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != EXPECTED_FROZEN_SHA256:
        raise RuntimeError(
            f"FROZEN NOTEBOOK SHA-256 MISMATCH! Expected {EXPECTED_FROZEN_SHA256}, got {sha}"
        )
    nb = json.loads(raw.decode("utf-8"))
    ns = {"__name__": "channel_resolved_readonly"}
    for idx, cell in enumerate(nb["cells"]):
        if cell.get("cell_type") == "code":
            exec(compile("".join(cell["source"]), f"nb_cell_{idx}", "exec"), ns)
    return ns, sha


def load_blackhawk_data() -> tuple[dict[str, dict], dict[str, dict[str, dict]]]:
    summary: dict[str, dict] = {}
    with SUMMARY_CSV.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            summary[row["mass_g"]] = {
                "T_H_GeV": float(row["T_H_GeV"]),
                "P_GeV_s": float(row["P_GeV_s"]),
                "mdot_g_s": float(row["mdot_g_s"]),
                "macgibbon_f1_g_s": float(row["macgibbon_f1_g_s"]),
                "f_proxy": float(row["ratio_to_f1"]),
            }

    channels: dict[str, dict[str, dict]] = {}
    with CHANNEL_CSV.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            m = row["mass_g"]
            ch = row["channel"]
            channels.setdefault(m, {})[ch] = {
                "P_GeV_s": float(row["P_GeV_s"]),
                "fraction": float(row["fraction"]),
            }
    return summary, channels


def compute_variant_b_channels(M_kg: float, ns: dict) -> dict[str, float]:
    T_K = ns["hawking_temperature_K"](M_kg, a=0.0)
    kT_eV = (ns["kB"] * T_K) / ns["eV_to_J"]
    out: dict[str, float] = {}
    for name, dof, weight, mass_eV, beta_s in ns["SM_MASSIVE_CHANNELS"]:
        m_eff = BARE_QUARKS_EV[name] if name in BARE_QUARKS_EV else mass_eV
        arg = m_eff / (beta_s * kT_eV)
        out[name] = (dof * weight * math.exp(-arg)) if arg < 700.0 else 0.0
    return out


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    ns, nb_sha = load_frozen_readonly()
    bh_summary, bh_channels = load_blackhawk_data()

    # 1. Normalization audit across TARGET_MASSES + 1e18
    norm_rows = []
    for m_str in AUDIT_MASSES:
        f_proxy = bh_summary[m_str]["f_proxy"]
        ch_map = bh_channels[m_str]
        frac_sum = sum(v["fraction"] for v in ch_map.values())
        frac_photon = ch_map["photon"]["fraction"]
        frac_nu = ch_map["neutrinos"]["fraction"]
        bh_f_photon = frac_photon * f_proxy
        bh_f_nu = frac_nu * f_proxy
        bh_f_massless = bh_f_photon + bh_f_nu
        baseline_diff = bh_f_massless - 1.0
        baseline_rel_pct = (baseline_diff / 1.0) * 100.0
        norm_rows.append({
            "mass_g": m_str,
            "bh_f_proxy": f_proxy,
            "bh_fraction_sum": frac_sum,
            "frac_sum_err": frac_sum - 1.0,
            "bh_frac_photon": frac_photon,
            "bh_frac_neutrinos": frac_nu,
            "bh_f_photon": bh_f_photon,
            "bh_f_neutrinos": bh_f_nu,
            "bh_f_photon_plus_neutrinos": bh_f_massless,
            "baseline_diff_from_1": baseline_diff,
            "baseline_rel_pct": baseline_rel_pct,
            "status": "PASS" if (abs(frac_sum - 1.0) < 1e-12 and abs(baseline_diff) < 0.01) else "WARN",
        })

    with (OUT_DIR / "normalization_audit.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(norm_rows[0].keys()))
        w.writeheader()
        w.writerows(norm_rows)

    # 2. Channel-resolved comparison at 1e13, 5e14, 1e16 g
    resolved_rows = []
    summary_rows = []

    for m_str in TARGET_MASSES:
        M_kg = float(m_str) * 1e-3
        f_proxy = bh_summary[m_str]["f_proxy"]
        ch_map = bh_channels[m_str]
        b_ch = compute_variant_b_channels(M_kg, ns)

        sector_bh = {"massless_baseline": 0.0, "leptons": 0.0, "quarks": 0.0, "gluons": 0.0, "EW_higgs": 0.0}
        sector_b = {"massless_baseline": 0.0, "leptons": 0.0, "quarks": 0.0, "gluons": 0.0, "EW_higgs": 0.0}

        for label, sector, bh_names, b_names in CHANNEL_GROUPS:
            bh_frac = sum(ch_map[n]["fraction"] for n in bh_names)
            bh_f = bh_frac * f_proxy
            if not b_names:
                b_f = 1.0
            else:
                b_f = sum(b_ch[n] for n in b_names)

            abs_diff = b_f - bh_f
            # Relative diff meaningful when BH_f >= 1e-6 (avoid dividing by ~0 or 1e-75)
            rel_pct = ((b_f - bh_f) / bh_f * 100.0) if bh_f >= 1e-6 else float("nan")

            sector_bh[sector] += bh_f
            sector_b[sector] += b_f

            resolved_rows.append({
                "mass_g": m_str,
                "channel": label,
                "sector": sector,
                "bh_fraction": f"{bh_frac:.15e}",
                "bh_f_proxy_total": f"{f_proxy:.15e}",
                "bh_f_contrib": f"{bh_f:.15e}",
                "variant_b_f_contrib": f"{b_f:.15e}",
                "abs_diff_B_minus_BH": f"{abs_diff:.15e}",
                "rel_diff_pct": f"{rel_pct:.6f}" if math.isfinite(rel_pct) else "N/A",
            })

        total_bh_f = sum(sector_bh.values())
        total_b_f = sum(sector_b.values())
        total_diff = total_b_f - total_bh_f
        total_rel_pct = total_diff / total_bh_f * 100.0

        summary_rows.append({
            "mass_g": m_str,
            "bh_f_proxy": f"{f_proxy:.15e}",
            "bh_sum_channels": f"{total_bh_f:.15e}",
            "variant_b_f_sm": f"{total_b_f:.15e}",
            "abs_diff_B_minus_BH": f"{total_diff:.15e}",
            "rel_diff_pct": f"{total_rel_pct:.6f}",
            "bh_massless": f"{sector_bh['massless_baseline']:.8f}",
            "b_massless": f"{sector_b['massless_baseline']:.8f}",
            "bh_leptons": f"{sector_bh['leptons']:.8f}",
            "b_leptons": f"{sector_b['leptons']:.8f}",
            "bh_quarks": f"{sector_bh['quarks']:.8f}",
            "b_quarks": f"{sector_b['quarks']:.8f}",
            "bh_gluons": f"{sector_bh['gluons']:.8f}",
            "b_gluons": f"{sector_b['gluons']:.8f}",
            "residual_leptons_B_minus_BH": f"{sector_b['leptons'] - sector_bh['leptons']:.8f}",
            "residual_quarks_B_minus_BH": f"{sector_b['quarks'] - sector_bh['quarks']:.8f}",
            "residual_gluons_B_minus_BH": f"{sector_b['gluons'] - sector_bh['gluons']:.8f}",
        })

    with (OUT_DIR / "channel_resolved.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(resolved_rows[0].keys()))
        w.writeheader()
        w.writerows(resolved_rows)

    with (OUT_DIR / "channel_resolved_summary.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()))
        w.writeheader()
        w.writerows(summary_rows)

    # 3. Validation checks
    checks = []
    checks.append(("1. Frozen notebook SHA-256 unchanged", nb_sha == EXPECTED_FROZEN_SHA256, nb_sha))

    max_frac_err = max(abs(r["frac_sum_err"]) for r in norm_rows)
    checks.append(("2. BlackHawk channel fractions sum to 1.0", max_frac_err < 1e-12, f"max_err={max_frac_err:.3e}"))

    max_base_diff = max(abs(r["baseline_diff_from_1"]) for r in norm_rows)
    checks.append(("3. Photon+neutrinos baseline near 1.0", max_base_diff < 0.005, f"max_diff={max_base_diff:.6f}"))

    # Check Variant B totals match full-precision publication_evidence/ablation_results.csv
    pub_ablation_csv = ROOT / "experiments" / "publication_evidence" / "ablation_results.csv"
    expected_b = {}
    with pub_ablation_csv.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            m_val = float(row["mass_g"])
            for k in TARGET_MASSES:
                if abs(m_val - float(k)) / float(k) < 1e-12:
                    expected_b[k] = float(row["f_B"])
    max_b_err = max(abs(float(r["variant_b_f_sm"]) - expected_b[r["mass_g"]]) for r in summary_rows)
    checks.append(("4. Variant B total matches prior ablation", max_b_err < 1e-12, f"max_diff={max_b_err:.3e}"))

    # Check sum of BH channel f-contribs equals BH f_proxy
    max_bh_err = max(abs(float(r["bh_sum_channels"]) - float(r["bh_f_proxy"])) for r in summary_rows)
    checks.append(("5. Sum(BH channel f-contrib) == BH f-proxy", max_bh_err < 1e-12, f"max_err={max_bh_err:.3e}"))

    all_pass = all(c[1] for c in checks)

    report_lines = [
        "Channel-Resolved BlackHawk vs BlackHoleLife Variant B — Validation Report",
        f"Generated: {datetime.now().isoformat(timespec='seconds')}",
        f"Frozen Notebook SHA-256: {nb_sha}",
        "-" * 72,
    ]
    for name, ok, detail in checks:
        report_lines.append(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    report_lines.append("-" * 72)
    report_lines.append(f"Overall Status: {'ALL CHECKS PASS' if all_pass else 'FAILED'}")

    (OUT_DIR / "validation_report.txt").write_text("\n".join(report_lines) + "\n", encoding="utf-8")

    # 4. Generate publication-quality figure only if validation passes
    if all_pass:
        fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.6), dpi=300, sharey=False)
        sectors = ["massless_baseline", "leptons", "quarks", "gluons"]
        sector_labels = [r"$\gamma + \nu$", "Leptons\n($e,\\mu,\\tau$)", "Quarks\n($u,d,s,c,b,t$)", "Gluons\n($g$)"]
        x = np.arange(len(sectors))
        width = 0.36

        for ax, srow in zip(axes, summary_rows):
            m_str = srow["mass_g"]
            bh_vals = [float(srow["bh_massless"]), float(srow["bh_leptons"]), float(srow["bh_quarks"]), float(srow["bh_gluons"])]
            b_vals = [float(srow["b_massless"]), float(srow["b_leptons"]), float(srow["b_quarks"]), float(srow["b_gluons"])]

            ax.bar(x - width / 2, bh_vals, width, label="BlackHawk v3.0 (primary)", color="#1f77b4", edgecolor="#0f3d5e", linewidth=0.6)
            ax.bar(x + width / 2, b_vals, width, label="BlackHoleLife Variant B", color="#ff7f0e", edgecolor="#8c4300", linewidth=0.6)
            ax.set_xticks(x)
            ax.set_xticklabels(sector_labels, fontsize=8.5)
            ax.set_title(f"$M = {m_str}\\,\\mathrm{{g}}$ ($\\Delta = {float(srow['rel_diff_pct']):+.2f}\\%$)", fontsize=10, fontweight="bold")
            ax.grid(axis="y", linestyle="--", alpha=0.4)
            ax.set_axisbelow(True)

        axes[0].set_ylabel("Contribution in $f$-proxy units", fontsize=10)
        axes[0].legend(frameon=True, fontsize=8, loc="upper left")
        fig.suptitle("Channel-Sector Decomposition: Historical BlackHawk v3.0 vs. BlackHoleLife Variant B", fontsize=11.5, fontweight="bold", y=1.02)
        fig.tight_layout()
        fig.savefig(OUT_DIR / "fig_channel_resolved_comparison.png", dpi=300, bbox_inches="tight")
        plt.close(fig)

    print("\n".join(report_lines))
    if any(line.startswith("[FAIL]") for line in report_lines):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
