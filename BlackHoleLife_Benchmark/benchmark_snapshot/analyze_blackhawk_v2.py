import os, csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

trapz = getattr(np, "trapezoid", None) or np.trapz

BASE = "../results"
masses = ["1e8", "1e11", "1e13", "5e14", "1e16", "1e18"]
channels = ["photon", "gluons", "higgs", "W+-", "Z0", "neutrinos",
            "electron", "muon", "tau", "up", "down", "charm",
            "strange", "top", "bottom"]

GEV_TO_J = 1.602176634e-10
C = 2.99792458e8
T_COEFF_GEV_G = 1.058e13
MACGIBBON_G3_S = 5.34e25

summary, chan_rows = [], []

folder_map = {
    "1e8": "benchmark_extended_1e8g",
    "1e11": "benchmark_extended_1e11g",
    "1e13": "benchmark_schwarzschild_1e13g",
    "5e14": "benchmark_schwarzschild_5e14g",
    "1e16": "benchmark_schwarzschild_1e16g",
    "1e18": "benchmark_schwarzschild_1e18g",
}

for m in masses:
    fn = os.path.join(BASE, folder_map[m],
                      "instantaneous_primary_spectra.txt")
    if not os.path.exists(fn):
        print("Missing:", fn)
        continue

    data = np.loadtxt(fn, skiprows=2)
    E, S = data[:, 0], data[:, 1:]

    if not (np.all(np.isfinite(data)) and np.all(np.diff(E) > 0)):
        print("Bad data/grid:", m)
        continue

    if S.shape[1] != len(channels):
        print("Unexpected column count:", m, S.shape[1])
        continue

    M = float(m)
    T = T_COEFF_GEV_G / M
    Stot = S.sum(axis=1)
    i_pk = int(np.argmax(E * E * Stot))
    E_pk = E[i_pk]

    P_gev_s = trapz(E * Stot, E)
    P_W = P_gev_s * GEV_TO_J
    mdot_g_s = P_W / C**2 * 1e3
    ref = MACGIBBON_G3_S / M**2
    ratio = mdot_g_s / ref

    print(f"\n--- {m} g --- T_H={T:.3e} GeV")
    print(f"Grid: {E[0]:.2e}..{E[-1]:.2e} GeV ({len(E)} points)")
    print(f"Emin/T={E[0]/T:.3g} Emax/T={E[-1]/T:.3g} Epeak/T={E_pk/T:.3g}")
    print(f"P={P_gev_s:.4e} GeV/s = {P_W:.4e} W")
    print(f"|dM/dt|={mdot_g_s:.4e} g/s")
    print(f"Reference f=1={ref:.4e} g/s ratio={ratio:.4e}")

    summary.append(dict(
        mass_g=m, T_H_GeV=T, E_min=E[0], E_max=E[-1],
        n_pts=len(E), Emin_over_T=E[0]/T, Emax_over_T=E[-1]/T,
        Epeak_over_T=E_pk/T, P_GeV_s=P_gev_s, P_W=P_W,
        mdot_g_s=mdot_g_s, macgibbon_f1_g_s=ref, ratio_to_f1=ratio
    ))

    for i, nm in enumerate(channels):
        ci = trapz(E * S[:, i], E)
        chan_rows.append(dict(
            mass_g=m, channel=nm, P_GeV_s=ci,
            fraction=ci/P_gev_s if P_gev_s > 0 else 0
        ))

def dump(name, rows):
    if rows:
        with open(name, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)

dump("benchmark_summary.csv", summary)
dump("channel_power_fractions.csv", chan_rows)

if summary:
    Ms = [float(r["mass_g"]) for r in summary]
    plt.figure()
    plt.loglog(Ms, [r["mdot_g_s"] for r in summary], "o-")
    plt.loglog(Ms, [r["macgibbon_f1_g_s"] for r in summary], "--")
    plt.xlabel("Mass (g)")
    plt.ylabel("Mass loss rate (g/s) [units provisional]")
    plt.grid(True, which="both")
    plt.savefig("mdot_vs_mass.png", dpi=200, bbox_inches="tight")

print("\nAnalysis completed.")
