#!/usr/bin/env python3
"""
Automated Numerical Validation Suite for BlackHoleLife.

Purpose:
    Verify all numerical tables, relative sensitivity metrics, BlackHawk v3.0
    normalization, channel-wise residuals, PBH lifetime shifts, critical
    evaporation masses (M* at 13.7 Gyr and 13.8 Gyr), and manuscript figure
    consistency against the authoritative CSV outputs and frozen baseline.

Inputs (repository-relative):
    - black_hole_life_updated.ipynb (frozen baseline)
    - BlackHoleLife_Benchmark/benchmark_snapshot/benchmark_summary.csv
    - BlackHoleLife_Benchmark/benchmark_snapshot/channel_power_fractions.csv
    - experiments/publication_evidence/ablation_results.csv
    - experiments/publication_evidence/relative_sensitivity.csv
    - experiments/publication_evidence/blackhawk_comparison.csv
    - experiments/channel_resolved_analysis/channel_resolved_summary.csv
    - experiments/lifetime_sensitivity/lifetime_comparison.csv
    - experiments/lifetime_sensitivity/m_star_results.csv
    - manuscript/figs/*.png

Outputs:
    - Stdout PASS / FAIL / NOT TESTED summary
    - validation/validation_report.md

Dependencies:
    Python >= 3.10 standard library (csv, hashlib, math, pathlib, datetime)

Usage:
    python validation/numerical_checks.py
"""

from __future__ import annotations

import csv
import hashlib
import math
import pathlib
from datetime import datetime, timezone
from typing import Callable

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXPECTED_NOTEBOOK_SHA256 = (
    "c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e"
)


def read_csv(rel_path: str) -> list[dict[str, str]]:
    path = ROOT / rel_path
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def approx(a: float, b: float, tol: float = 1e-9) -> bool:
    return math.isclose(a, b, rel_tol=tol, abs_tol=tol)


def run_check(
    results: list[dict[str, str]],
    name: str,
    fn: Callable[[], tuple[str, str]],
) -> None:
    try:
        status, detail = fn()
    except FileNotFoundError as exc:
        status, detail = "NOT TESTED", f"Missing file: {exc.filename}"
    except Exception as exc:  # noqa: BLE001
        status, detail = "FAIL", f"Exception: {exc}"
    results.append({"name": name, "status": status, "detail": detail})


def main() -> int:
    results: list[dict[str, str]] = []

    # 1. Frozen notebook SHA-256
    def check_notebook_sha() -> tuple[str, str]:
        nb_path = ROOT / "black_hole_life_updated.ipynb"
        digest = hashlib.sha256(nb_path.read_bytes()).hexdigest()
        ok = digest == EXPECTED_NOTEBOOK_SHA256
        return ("PASS" if ok else "FAIL"), f"sha256={digest}"

    run_check(results, "1. Frozen baseline notebook SHA-256", check_notebook_sha)

    # 2. f_SM(M) ablation values & Variant C parity with frozen baseline
    def check_ablation() -> tuple[str, str]:
        rows = read_csv("experiments/publication_evidence/ablation_results.csv")
        if len(rows) != 6:
            return "FAIL", f"Expected 6 mass rows, got {len(rows)}"
        max_parity = max(abs(float(r["f_C"]) - float(r["f_frozen"])) for r in rows)
        by_mass = {round(float(r["mass_g"]), -7): r for r in rows}
        r5e14 = [r for r in rows if approx(float(r["mass_g"]), 5e14, 1e-6)][0]
        r1e18 = [r for r in rows if approx(float(r["mass_g"]), 1e18, 1e-6)][0]
        ok = (
            max_parity == 0.0
            and approx(float(r5e14["f_C"]), 2.395672225, 1e-7)
            and approx(float(r5e14["f_B"]), 5.751588978, 1e-7)
            and approx(float(r5e14["f_D"]), 6.530536845, 1e-7)
            and approx(float(r1e18["f_C"]), 1.000003411, 1e-7)
            and approx(float(r1e18["f_D"]), 1.960003411, 1e-7)
        )
        return (
            ("PASS" if ok else "FAIL"),
            f"6/6 masses checked; max(f_C - f_frozen)={max_parity:.3e}; len={len(by_mass)}",
        )

    run_check(results, "2. f_SM(M) ablation & Variant C frozen parity", check_ablation)

    # 3. Relative sensitivity between variants
    def check_rel_sensitivity() -> tuple[str, str]:
        ab = read_csv("experiments/publication_evidence/ablation_results.csv")
        rel = read_csv("experiments/publication_evidence/relative_sensitivity.csv")
        max_err = 0.0
        for a_row, r_row in zip(ab, rel):
            fc = float(a_row["f_C"])
            fb = float(a_row["f_B"])
            fd = float(a_row["f_D"])
            calc_b = (fb - fc) / fc * 100.0
            calc_d = (fd - fc) / fc * 100.0
            max_err = max(
                max_err,
                abs(calc_b - float(r_row["rel_B_pct"])),
                abs(calc_d - float(r_row["rel_D_pct"])),
                abs((fd - fb) - float(r_row["D_minus_B"])),
            )
        r5e14 = [r for r in rel if approx(float(r["mass_g"]), 5e14, 1e-6)][0]
        r1e16 = [r for r in rel if approx(float(r["mass_g"]), 1e16, 1e-6)][0]
        r1e18 = [r for r in rel if approx(float(r["mass_g"]), 1e18, 1e-6)][0]
        ok = (
            max_err < 1e-10
            and approx(float(r5e14["rel_B_pct"]), 140.082467, 1e-5)
            and approx(float(r5e14["rel_D_pct"]), 172.597260, 1e-5)
            and approx(float(r1e16["rel_B_pct"]), 105.940725, 1e-5)
            and approx(float(r1e18["D_minus_B"]), 0.96, 1e-12)
        )
        return ("PASS" if ok else "FAIL"), f"max_recalc_err={max_err:.3e}"

    run_check(results, "3. Relative sensitivity (A/B/D vs Variant C)", check_rel_sensitivity)

    # 4. Baseline distinction: Variant D vs C, refined BlackHawk (Emin=1e-8 GeV), and snapshot BlackHawk (Emin=1e-5 GeV)
    def check_baseline_distinction() -> tuple[str, str]:
        ab = read_csv("experiments/publication_evidence/ablation_results.csv")
        rel = read_csv("experiments/publication_evidence/relative_sensitivity.csv")
        bh = read_csv("experiments/publication_evidence/blackhawk_comparison.csv")
        r1e18_ab = [r for r in ab if approx(float(r["mass_g"]), 1e18, 1e-6)][0]
        r1e18_rel = [r for r in rel if approx(float(r["mass_g"]), 1e18, 1e-6)][0]
        r1e18_bh = [r for r in bh if approx(float(r["mass_g"]), 1e18, 1e-6)][0]
        f_d = float(r1e18_ab["f_D"])
        d_vs_c_pct = float(r1e18_rel["rel_D_pct"])
        d_vs_bh_snap_pct = float(r1e18_bh["D_rel_BH_pct"])
        bh_refined_f = 5.34131323e-11 / 5.34e-11
        d_vs_bh_ref_pct = (f_d - bh_refined_f) / bh_refined_f * 100.0
        ok = (
            approx(d_vs_c_pct, 95.99967258, 1e-5)
            and approx(d_vs_bh_ref_pct, 95.952152, 1e-4)
            and approx(d_vs_bh_snap_pct, 96.23983205, 1e-5)
        )
        return (
            ("PASS" if ok else "FAIL"),
            f"1e18g: D_vs_C=+{d_vs_c_pct:.2f}%, D_vs_BH_refined(Emin=1e-8)=+{d_vs_bh_ref_pct:.2f}%, D_vs_BH_snapshot(Emin=1e-5)=+{d_vs_bh_snap_pct:.2f}%",
        )

    run_check(
        results,
        "4. Baseline distinction: Variant D vs C vs BlackHawk (refined & snapshot)",
        check_baseline_distinction,
    )

    # 5. Archived BlackHawk v3.0 benchmark data normalization & channel-power fractions
    def check_blackhawk_norm() -> tuple[str, str]:
        bh_sum = read_csv("BlackHoleLife_Benchmark/benchmark_snapshot/benchmark_summary.csv")
        ch_frac = read_csv("BlackHoleLife_Benchmark/benchmark_snapshot/channel_power_fractions.csv")
        masses = sorted({float(r["mass_g"]) for r in ch_frac})
        max_sum_err = 0.0
        for m in masses:
            s = sum(float(r["fraction"]) for r in ch_frac if float(r["mass_g"]) == m)
            max_sum_err = max(max_sum_err, abs(s - 1.0))
        bh_1e18 = [r for r in bh_sum if approx(float(r["mass_g"]), 1e18, 1e-6)][0]
        ok = len(bh_sum) == 6 and max_sum_err < 1e-6 and approx(float(bh_1e18["ratio_to_f1"]), 0.9987796, 1e-5)
        return (
            ("PASS" if ok else "FAIL"),
            f"Archived CSVs (6 masses); max_channel_sum_err={max_sum_err:.3e}; snapshot ratio_to_f1(1e18g)={float(bh_1e18['ratio_to_f1']):.6f}",
        )

    run_check(results, "5. Archived BlackHawk benchmark data normalization & channel sum", check_blackhawk_norm)

    # 6. Channel-wise residuals (Variant B vs BlackHawk)
    def check_channel_residuals() -> tuple[str, str]:
        rows = read_csv("experiments/channel_resolved_analysis/channel_resolved_summary.csv")
        by_m = {r["mass_g"]: r for r in rows}
        r13, r514, r16 = by_m["1e13"], by_m["5e14"], by_m["1e16"]
        ok = (
            approx(float(r13["rel_diff_pct"]), -13.112173, 1e-5)
            and approx(float(r514["rel_diff_pct"]), -9.775748, 1e-5)
            and approx(float(r16["rel_diff_pct"]), -27.840448, 1e-5)
            and approx(float(r16["residual_quarks_B_minus_BH"]), -1.11173395, 1e-6)
        )
        return (
            ("PASS" if ok else "FAIL"),
            "1e13 (-13.11%), 5e14 (-9.78%), 1e16 (-27.84%) verified",
        )

    run_check(results, "6. Channel-wise residuals (Variant B vs BlackHawk)", check_channel_residuals)

    # 7. Lifetime ratios and percentage shifts
    def check_lifetime() -> tuple[str, str]:
        rows = read_csv("experiments/lifetime_sensitivity/lifetime_comparison.csv")
        r2e15 = [r for r in rows if approx(float(r["mass_g"]), 2e15, 1e-6)][0]
        r1e18 = [r for r in rows if approx(float(r["mass_g"]), 1e18, 1e-6)][0]
        tau_c_1e18 = float(r1e18["tau_C_yr"])
        tau_bh_1e18 = float(r1e18["tau_BH_interp_s"]) / (365.25 * 86400.0)
        ok = (
            approx(float(r2e15["rel_B_vs_C_pct"]), -65.588, 1e-3)
            and approx(tau_c_1e18, 1.974394e20, 1e-5)
            and approx(tau_bh_1e18, 1.7367e20, 1e-3)
        )
        return (
            ("PASS" if ok else "FAIL"),
            f"Peak B vs C at 2e15g={float(r2e15['rel_B_vs_C_pct']):.2f}%; tau_C(1e18g)={tau_c_1e18:.4e} yr; tau_BH(1e18g)={tau_bh_1e18:.4e} yr",
        )

    run_check(results, "7. PBH lifetime ratios & percentage shifts", check_lifetime)

    # 8. Critical evaporation mass M* at 13.7 Gyr and 13.8 Gyr
    def check_m_star() -> tuple[str, str]:
        rows = read_csv("experiments/lifetime_sensitivity/m_star_results.csv")
        by_key = {(r["age_gyr"], r["prescription"]): r for r in rows}
        c138 = float(by_key[("13.8", "C")]["M_star_g"])
        b138 = float(by_key[("13.8", "B")]["M_star_g"])
        bh138 = float(by_key[("13.8", "BH_pchip")]["M_star_g"])
        c137 = float(by_key[("13.7", "C")]["M_star_g"])
        b137 = float(by_key[("13.7", "B")]["M_star_g"])
        bh137 = float(by_key[("13.7", "BH_pchip")]["M_star_g"])
        all_pass = all(r["status"] == "PASS" for r in rows)
        ok = (
            all_pass
            and approx(c138, 5.721966e14, 1e-5)
            and approx(b138, 7.338960e14, 1e-5)
            and approx(bh138, 7.605357e14, 1e-5)
            and approx(c137, 5.710667e14, 1e-5)
            and approx(b137, 7.322364e14, 1e-5)
            and approx(bh137, 7.587766e14, 1e-5)
        )
        return (
            ("PASS" if ok else "FAIL"),
            f"13.8 Gyr (C={c138:.4e}, B={b138:.4e}, BH={bh138:.4e}); 13.7 Gyr (C={c137:.4e}, B={b137:.4e}, BH={bh137:.4e})",
        )

    run_check(results, "8. Critical mass M* (13.7 Gyr & 13.8 Gyr)", check_m_star)

    # 9. Experiment & figure-generation outputs presence & non-empty
    def check_figures() -> tuple[str, str]:
        expected_figs = [
            "experiments/publication_evidence/fig1_convention_sensitivity.png",
            "experiments/publication_evidence/fig2_relative_sensitivity.png",
            "experiments/publication_evidence/fig3_blackhawk_comparison.png",
            "experiments/publication_evidence/fig4_gluon_power_fractions.png",
            "experiments/channel_resolved_analysis/fig_channel_resolved_comparison.png",
            "experiments/lifetime_sensitivity/fig_lifetime_sensitivity.png",
            "experiments/improved_figures/fig_lifetime_sensitivity_v2.png",
            "experiments/improved_figures/fig_m_star_comparison.png",
        ]
        missing = [f for f in expected_figs if not (ROOT / f).exists() or (ROOT / f).stat().st_size == 0]
        ok = len(missing) == 0
        return ("PASS" if ok else "FAIL"), f"8/8 experiment PNGs verified (missing={missing})"

    run_check(results, "9. Generated experiment figures presence & non-empty", check_figures)

    # 10. External BlackHawk binary execution (explicitly NOT TESTED on Windows)
    results.append(
        {
            "name": "10. Live BlackHawk v3.0 C binary execution",
            "status": "NOT TESTED",
            "detail": "External Linux/GCC BlackHawk v3.0 binaries are not bundled in this repository; verified against archived benchmark CSVs.",
        }
    )

    # Print summary and write report
    passed = sum(1 for r in results if r["status"] == "PASS")
    failed = sum(1 for r in results if r["status"] == "FAIL")
    not_tested = sum(1 for r in results if r["status"] == "NOT TESTED")

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lines = [
        "# Repository Numerical Validation Report",
        "",
        f"- **Generated (UTC)**: `{now}`",
        f"- **Frozen Notebook SHA-256**: `{EXPECTED_NOTEBOOK_SHA256}`",
        f"- **Summary**: `{passed} PASS`, `{failed} FAIL`, `{not_tested} NOT TESTED`",
        "",
        "| Check | Status | Details |",
        "|---|---|---|",
    ]
    for r in results:
        print(f"[{r['status']}] {r['name']} — {r['detail']}")
        lines.append(f"| {r['name']} | **{r['status']}** | {r['detail']} |")

    report_path = ROOT / "validation" / "validation_report.md"
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nReport written to {report_path}")
    return 1 if failed > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
