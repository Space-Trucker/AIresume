#!/usr/bin/env python3
"""Photoemission test on Cr2O3: where each method puts the occupied Cr 3d band relative to the O 2p band.

Reads pdos/<run>.csv (../pes/aggregate_pdos.py; species Cr1, Cr2, O). Writes pes_cr2o3.txt and pes_cr2o3.png.
Model as in ../pes/pes_fingerprint.py: occupied PDOS, both spins, aligned at the valence-band top (BE = 0).
  Cr-resonant PES ~ occupied Cr 3d PDOS, FWHM 0.4 eV
  Al K-alpha XPS  ~ sigma(Cr 3d) Cr d + sigma(O 2p) O p + sigma(O 2s) O s (Yeh-Lindau), FWHM 0.5 eV
  O 2p partial    ~ occupied O p PDOS, FWHM 0.5 eV
Numbers reported: Cr 3d peak (maximum of the Cr-resonant spectrum within 0-3 eV), main O 2p peak (maximum of the
O p spectrum within 2-9 eV), their separation, and the dip of the XPS spectrum between them relative to the Cr
peak height (small = the Cr band is split off by a pseudogap, as measured)."""
import json, sys
import numpy as np

RUNS = [("pbe", "PBE (U = 0)", "#9e9e9e"), ("u3", "PBE+U, U = 3 eV", "#00b894"), ("hse", "HSE06", "#257de0"),
        ("lr", "PBE+U, linear-response U", "#f2a600"), ("uv", "DFT+U+V, linear response", "#f47230")]
NATIVE_FWHM = 1.665 * 0.005 * 13.6057
XS = json.load(open("../pes/cross_sections_yeh_lindau.json"))["alka"]["Mb_per_electron"]
BE = np.round(np.arange(-1.0, 10.0001, 0.01), 3)
GAP_EXP = 3.4


def broaden(be, y, fwhm):
    s = np.sqrt(max(fwhm ** 2 - NATIVE_FWHM ** 2, 1e-6)) / 2.3548
    dx = be[1] - be[0]
    k = np.arange(-5 * s, 5 * s + dx, dx)
    g = np.exp(-0.5 * (k / s) ** 2); g /= g.sum()
    return np.interp(BE, be, np.convolve(y, g, mode="same"), left=0.0, right=0.0)


def run(label):
    f = f"pdos/{label}.csv"
    meta = open(f).readline().split()
    vbm = max(float(meta[3]), float(meta[5])); cbm = min(float(meta[7]), float(meta[9]))
    d = np.genfromtxt(f, delimiter=",", names=True, skip_header=1)
    occ = d["E"] <= 0.5 * (vbm + cbm)
    be = vbm - d["E"]; o = np.argsort(be); be = be[o]
    g = lambda cols: np.where(occ[o], sum(d[c][o] for c in cols), 0.0)
    crd = g([n for n in d.dtype.names if n.startswith("Cr") and "_d_" in n])
    op, os_ = g(["O_p_up", "O_p_dn"]), g(["O_s_up", "O_s_dn"])
    sp = {"cr": broaden(be, crd, 0.4), "op": broaden(be, op, 0.5),
          "xps": broaden(be, XS["Cr"]["d"] * crd + XS["O"]["p"] * op + XS["O"]["s"] * os_, 0.5), "gap": cbm - vbm}
    m = (BE >= 0) & (BE <= 3); i = np.argmax(sp["cr"][m]); sp["cr_pk"] = BE[m][i]
    m = (BE >= 2) & (BE <= 9); i = np.argmax(sp["op"][m]); sp["o_pk"] = BE[m][i]
    # XPS dip between the Cr peak and the O 2p main peak, relative to the XPS height at the Cr peak
    m = (BE >= sp["cr_pk"]) & (BE <= sp["o_pk"])
    h = np.interp(sp["cr_pk"], BE, sp["xps"])
    j = np.argmin(sp["xps"][m]); sp["dip_be"], sp["dip"] = BE[m][j], sp["xps"][m][j] / h
    w = (be >= -0.3) & (be <= 10)
    sp["cr_cent"] = np.trapezoid(crd[w] * be[w], be[w]) / np.trapezoid(crd[w], be[w])
    sp["cr_top2"] = np.trapezoid(np.where(be[w] <= 2.0, crd[w], 0), be[w]) / np.trapezoid(crd[w], be[w])
    return sp


import os
have = [r for r in RUNS if os.path.exists(f"pdos/{r[0]}.csv")]
S = {r[0]: run(r[0]) for r in have}
with open("pes_cr2o3.txt", "w") as fh:
    fh.write("# Cr2O3 photoemission test (pes_cr2o3.py). Energies in eV below the valence-band top.\n"
             "# Measured: gap 3.4 eV; sharp Cr 3d (t2g) peak at the valence-band top, split off from the O 2p band by a\n"
             "# pseudogap (Shi et al. PRB 79, 104404); Cr3+ 3d resonant peak ~1.6 eV below E_F (Shiga et al. 2023).\n"
             "# dip = XPS intensity minimum between the Cr peak and the main O 2p peak / XPS height at the Cr peak.\n"
             "# Cr share within 2 eV = fraction of all occupied Cr 3d weight lying in the top 2 eV.\n")
    fh.write("run | gap | Cr 3d peak | main O 2p peak | separation | XPS dip (at BE) | Cr 3d centroid | Cr share within 2 eV\n")
    for lab, name, _ in have:
        s = S[lab]
        fh.write(f"{name} | {s['gap']:.2f} | {s['cr_pk']:.2f} | {s['o_pk']:.2f} | {s['o_pk'] - s['cr_pk']:.2f} | "
                 f"{s['dip']:.2f} ({s['dip_be']:.2f}) | {s['cr_cent']:.2f} | {100 * s['cr_top2']:.0f}%\n")
print(open("pes_cr2o3.txt").read())

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
TXT, TXT2, GRID = "#191919", "#666666", "#e3e3e3"
plt.rcParams.update({"font.size": 9.5, "axes.edgecolor": GRID, "axes.labelcolor": TXT2, "xtick.color": TXT2,
                     "ytick.color": TXT2, "axes.titlecolor": TXT, "axes.titlesize": 10.5, "axes.titleweight": "bold",
                     "axes.titlelocation": "left", "lines.linewidth": 1.5})
fig, axes = plt.subplots(2, 1, figsize=(7.2, 6.6), sharex=True)
for ax, key, title, ylab, sc in ((axes[0], "cr", "A  Cr-resonant photoemission: occupied Cr 3d weight", "Cr 3d states / eV / cell", 1),
                                 (axes[1], "xps", "B  Al Kα XPS, cross-section weighted", "Intensity (10⁻³ Mb / eV / cell)", 1e3)):
    for lab, name, c in have:
        ax.plot(BE, S[lab][key] * sc, color=c, label=name)
    ax.axvline(0, color=TXT2, lw=1.0, ls=(0, (6, 4)))
    ax.set_title(title, pad=6); ax.set_ylabel(ylab)
    ax.grid(True, axis="y", color=GRID, lw=0.7); ax.set_axisbelow(True)
    for s_ in ("top", "right"):
        ax.spines[s_].set_visible(False)
    ax.set_ylim(bottom=0); ax.tick_params(length=0)
axes[0].set_xlim(9.5, -0.8)
axes[1].set_xlabel("Binding energy below the valence-band top (eV)")
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc="upper left", ncol=3, frameon=False, fontsize=8.6, bbox_to_anchor=(0.085, 0.995), labelcolor=TXT)
fig.text(0.085, 0.006, "Cr2O3, experimental R-3c cell, +−+− AFM. Kohn–Sham PDOS, both spins, aligned at the valence-band top.\n"
         "Measured: sharp Cr 3d peak split off from the O 2p band by a pseudogap; gap 3.4 eV. Data: pes_cr2o3.txt.",
         fontsize=7.6, color=TXT2, va="bottom")
fig.tight_layout(rect=(0, 0.06, 1, 0.94))
fig.savefig("pes_cr2o3.png", dpi=200, facecolor="white")
