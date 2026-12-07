"""
Phase 7 — Improved Experimental Figures (Non-Destructive).

Saves improved figure alternatives in experiments/improved_figures/ without
modifying manuscript/figs/ or original experiment figures.
"""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent
LIFE_CSV = ROOT / "experiments" / "lifetime_sensitivity" / "lifetime_comparison.csv"
MSTAR_CSV = ROOT / "experiments" / "lifetime_sensitivity" / "m_star_results.csv"
OUT_DIR = Path(__file__).resolve().parent

YEAR_SEC = 3.15576e7

# Colorblind-safe Okabe-Ito palette
C_BLUE = "#0072B2"
C_ORANGE = "#D55E00"
C_GREEN = "#009E73"
C_PURPLE = "#CC79A7"
C_GREY = "#6B7280"


def make_lifetime_v2() -> None:
    rows = list(csv.DictReader(LIFE_CSV.open("r", encoding="utf-8")))
    ms = np.array([float(r["mass_g"]) for r in rows])
    tau_c = np.array([float(r["tau_C_yr"]) for r in rows])
    tau_b = np.array([float(r["tau_B_yr"]) for r in rows])
    tau_bh = np.array([float(r["tau_BH_interp_s"]) / YEAR_SEC for r in rows])
    rel_a = np.array([float(r["rel_A_vs_C_pct"]) for r in rows])
    rel_b = np.array([float(r["rel_B_vs_C_pct"]) for r in rows])
    rel_d = np.array([float(r["rel_D_vs_C_pct"]) for r in rows])

    # Mask sparse [1e16, 1e18] g gap points (5e16, 1e17 g) for BH_interp curve clarity
    mask_dense = (ms <= 1e16) | (ms >= 1e18)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.2, 7.4), dpi=300, sharex=True)

    ax1.loglog(ms, tau_c, "o-", color=C_BLUE, lw=1.8, ms=4.5, label="Variant C (200 MeV QCD floor)")
    ax1.loglog(ms, tau_b, "s--", color=C_ORANGE, lw=1.8, ms=4.5, label="Variant B (Bare 6 quarks)")
    ax1.loglog(ms[mask_dense], tau_bh[mask_dense], "^:", color=C_GREEN, lw=1.6, ms=5, label="BlackHawk PCHIP (anchored points)")
    ax1.axhline(13.8e9, color=C_GREY, linestyle="-.", lw=1.1, label="Cosmic age (13.8 Gyr)")
    ax1.axvspan(1e16, 1e18, color="#f3f4f6", alpha=0.8, zorder=0, label="Sparse BlackHawk anchor gap")
    ax1.set_ylabel(r"Integrated PBH Lifetime $\tau(M_0)$ [yr]", fontsize=10)
    ax1.set_title("Integrated Schwarzschild PBH Lifetime Sensitivity Across Threshold Prescriptions", fontsize=11, fontweight="bold")
    ax1.grid(True, which="both", alpha=0.28)
    ax1.legend(fontsize=8.2, frameon=True, loc="upper left")

    ax2.semilogx(ms, rel_a, "o-", color=C_PURPLE, lw=1.6, ms=4.2, label="Variant A (Bare u, d) vs. C")
    ax2.semilogx(ms, rel_b, "s-", color=C_ORANGE, lw=1.9, ms=4.5, label="Variant B (Bare 6 quarks) vs. C")
    ax2.semilogx(ms, rel_d, "d:", color=C_GREY, lw=1.4, ms=4.2, label="Variant D (Massless gluons, diagnostic) vs. C")
    ax2.axhline(0.0, color="black", lw=0.8)
    ax2.axvspan(1e16, 1e18, color="#f3f4f6", alpha=0.8, zorder=0)
    ax2.annotate("Peak shift: -65.59%\n($M_0 = 2\\times 10^{15}$ g)", xy=(2e15, -65.59), xytext=(1.2e12, -52),
                 arrowprops=dict(arrowstyle="->", color=C_ORANGE, lw=1.0), fontsize=8.5, color=C_ORANGE, fontweight="bold")
    ax2.set_xlabel(r"Initial PBH Mass $M_0$ [g]", fontsize=10)
    ax2.set_ylabel(r"Relative Shift $(\tau - \tau_C)/\tau_C$ [%]", fontsize=10)
    ax2.grid(True, which="both", alpha=0.28)
    ax2.legend(fontsize=8.2, frameon=True, loc="lower left")

    fig.tight_layout()
    fig.savefig(OUT_DIR / "fig_lifetime_sensitivity_v2.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_m_star_figure() -> None:
    rows = list(csv.DictReader(MSTAR_CSV.open("r", encoding="utf-8")))
    order = ["C", "A", "B", "BH_pchip", "D"]
    labels = {
        "C": "Variant C\n(200 MeV floor)",
        "A": "Variant A\n(Bare u, d)",
        "B": "Variant B\n(Bare 6 quarks)",
        "BH_pchip": "BlackHawk PCHIP\n(interp. primary)",
        "D": "Variant D\n(diagnostic)",
    }

    y = np.arange(len(order))
    h = 0.34
    m137 = [float(next(r["M_star_g"] for r in rows if r["age_gyr"] == "13.7" and r["prescription"] == k)) / 1e14 for k in order]
    m138 = [float(next(r["M_star_g"] for r in rows if r["age_gyr"] == "13.8" and r["prescription"] == k)) / 1e14 for k in order]

    fig, ax = plt.subplots(figsize=(7.8, 4.4), dpi=300)
    ax.barh(y - h / 2, m137, height=h, color=C_BLUE, edgecolor="#003f66", label=r"$t_{\mathrm{age}} = 13.7$ Gyr")
    ax.barh(y + h / 2, m138, height=h, color=C_ORANGE, edgecolor="#7a3500", label=r"$t_{\mathrm{age}} = 13.8$ Gyr")
    ax.axvline(5.0, color=C_GREY, linestyle="--", lw=1.2, label=r"Carr et al. (2010) ref. ($\sim 5\times 10^{14}$ g)")

    for yi, v in zip(y, m138):
        ax.text(v + 0.08, yi + h / 2, f"{v:.2f}", va="center", fontsize=8.2, color="#1f2937")

    ax.set_yticks(y)
    ax.set_yticklabels([labels[k] for k in order], fontsize=9)
    ax.invert_yaxis()
    ax.set_xlim(0, 8.8)
    ax.set_xlabel(r"Model Critical Evaporation Mass $M_*$ [$10^{14}$ g]", fontsize=10)
    ax.set_title(r"Prescription Dependence of Critical Mass $M_*$ ($\tau(M_*) = t_{\mathrm{age}}$)", fontsize=11, fontweight="bold", pad=32)
    ax.grid(axis="x", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)
    ax.legend(fontsize=8.3, frameon=True, loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=3)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "fig_m_star_comparison.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    make_lifetime_v2()
    make_m_star_figure()
    print("Generated improved figures in", OUT_DIR)
