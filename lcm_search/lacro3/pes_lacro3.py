#!/usr/bin/env python3
"""Photoemission test on LaCrO3: valence-band feature positions from each method against the measured spectrum.

Reads pdos/<run>.csv (../pes/aggregate_pdos.py; species Cr1, Cr2, La, O). Writes pes_lacro3.txt and pes_lacro3.png.
Measured (Al K-alpha XPS / UPS; Zhang et al. PRB 91, 155129 (2015); Sarma et al. PRB 54, 1622 (1996)):
  feature C, Cr 3d t2g, ~1.5 eV below E_F; feature B, non-bonding O 2p, ~3.2 eV; feature A, main bonding O 2p, ~6 eV.
  So C-B ~ 1.7 eV and C-A ~ 4.5 eV. Only separations are compared: the measured E_F sits in the gap, not at the VBM.
Model as in ../cr2o3/pes_cr2o3.py: occupied PDOS, both spins, aligned at the valence-band top (BE = 0).
  XPS ~ sigma(Cr 3d) Cr d + sigma(O 2p) O p + sigma(O 2s) O s (Yeh-Lindau, Al K-alpha), FWHM 0.6 eV. La 5d is left
  out (no tabulated cross-section in ../pes/cross_sections_yeh_lindau.json; its occupied weight is a small admixture).
Feature picks:
  C = maximum of the Cr 3d spectrum within 0-3 eV
  B = shallowest local maximum of the O 2p spectrum deeper than C + 0.8 eV
  A = largest local maximum of the O 2p spectrum within 2-9 eV deeper than B + 0.8 eV (falls back to the largest peak)."""
import json, os
import numpy as np

RUNS = [("pbe", "PBE (U = 0)", "#9e9e9e"), ("u3", "PBE+U, U = 3 eV", "#00b894"),
        ("u51", "PBE+U, U = 5.11 eV (linear-response U of Sr2CrRuO6)", "#f2a600"), ("hse", "HSE06", "#257de0")]
NATIVE_FWHM = 1.665 * 0.005 * 13.6057
XS = json.load(open("../pes/cross_sections_yeh_lindau.json"))["alka"]["Mb_per_electron"]
BE = np.round(np.arange(-1.0, 10.0001, 0.01), 3)
EXP = {"C-B": 1.7, "C-A": 4.5, "gap": 3.4}


def broaden(be, y, fwhm):
    s = np.sqrt(max(fwhm ** 2 - NATIVE_FWHM ** 2, 1e-6)) / 2.3548
    dx = be[1] - be[0]
    k = np.arange(-5 * s, 5 * s + dx, dx)
    g = np.exp(-0.5 * (k / s) ** 2); g /= g.sum()
    return np.interp(BE, be, np.convolve(y, g, mode="same"), left=0.0, right=0.0)


def local_max(y, lo, hi):
    i = np.where((BE[1:-1] >= lo) & (BE[1:-1] <= hi) & (y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])
                 & (y[1:-1] > 0.05 * y.max()))[0] + 1
    return i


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
    s = {"cr": broaden(be, crd, 0.6), "op": broaden(be, op, 0.6),
         "xps": broaden(be, XS["Cr"]["d"] * crd + XS["O"]["p"] * op + XS["O"]["s"] * os_, 0.6), "gap": cbm - vbm}
    m = (BE >= 0) & (BE <= 3); s["C"] = BE[m][np.argmax(s["cr"][m])]
    ib = local_max(s["op"], s["C"] + 0.8, 9.0)
    s["B"] = BE[ib[0]] if len(ib) else np.nan
    ia = [i for i in local_max(s["op"], max(2.0, s["B"] + 0.8), 9.0)]
    s["A"] = BE[max(ia, key=lambda i: s["op"][i])] if ia else BE[(BE >= 2) & (BE <= 9)][np.argmax(s["op"][(BE >= 2) & (BE <= 9)])]
    # is feature C resolved? XPS minimum between C and the next deeper XPS peak, relative to the XPS height at C
    # (1.00 = no minimum: C is only a shoulder of the O 2p band)
    ix = [i for i in local_max(s["xps"], s["C"] + 0.15, 9.0)]
    jc = np.argmin(abs(BE - s["C"]))
    s["dip"] = (s["xps"][jc:ix[0] + 1].min() / s["xps"][jc]) if ix else 1.0
    if ix and s["xps"][ix[0]] < s["xps"][jc] and s["dip"] > 0.97:
        s["dip"] = 1.0
    s["peaks"] = {k: [round(float(BE[i]), 2) for i in local_max(s[k], 0, 9.5)] for k in ("cr", "op", "xps")}
    w = (be >= -0.3) & (be <= 10)
    s["cr_top2"] = np.trapezoid(np.where(be[w] <= 2.0, crd[w], 0), be[w]) / np.trapezoid(crd[w], be[w])
    return s


have = [r for r in RUNS if os.path.exists(f"pdos/{r[0]}.csv")]
S = {r[0]: run(r[0]) for r in have}
with open("pes_lacro3.txt", "w") as fh:
    fh.write("# LaCrO3 photoemission test (pes_lacro3.py). Energies in eV below the valence-band top.\n"
             f"# Measured: C-B ~ {EXP['C-B']} eV, C-A ~ {EXP['C-A']} eV (Zhang 2015; Sarma 1996); optical gap ~3.4 eV.\n"
             "# C = Cr 3d peak, B = first O 2p peak below it, A = main O 2p peak (see the docstring for the picks).\n"
             "# XPS dip = XPS minimum between C and the next deeper XPS peak / XPS height at C (1.00 = C is only a shoulder).\n"
             "# The measured spectrum resolves C as a separate Cr 3d t2g peak.\n")
    fh.write("run | gap | C | B | A | C-B | C-A | XPS dip | Cr 3d share within 2 eV\n")
    for lab, name, _ in have:
        s = S[lab]
        fh.write(f"{name} | {s['gap']:.2f} | {s['C']:.2f} | {s['B']:.2f} | {s['A']:.2f} | {s['B'] - s['C']:.2f} | "
                 f"{s['A'] - s['C']:.2f} | {s['dip']:.2f} | {100 * s['cr_top2']:.0f}%\n")
    fh.write("# all local maxima (BE, eV) of the Cr 3d / O 2p / XPS spectra:\n")
    for lab, name, _ in have:
        fh.write(f"#   {lab}: " + " | ".join(f"{k} {v}" for k, v in S[lab]["peaks"].items()) + "\n")
print(open("pes_lacro3.txt").read())

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
TXT, TXT2, GRID = "#191919", "#666666", "#e3e3e3"
plt.rcParams.update({"font.size": 9.5, "axes.edgecolor": GRID, "axes.labelcolor": TXT2, "xtick.color": TXT2,
                     "ytick.color": TXT2, "axes.titlecolor": TXT, "axes.titlesize": 10.5, "axes.titleweight": "bold",
                     "axes.titlelocation": "left", "lines.linewidth": 1.5})
fig, axes = plt.subplots(2, 1, figsize=(7.2, 6.6), sharex=True)
for ax, key, title, ylab, sc in ((axes[0], "xps", "A  Al Kα XPS, cross-section weighted", "Intensity (10⁻³ Mb / eV / cell)", 1e3),
                                 (axes[1], "op", "B  O 2p partial spectrum", "O 2p states / eV / cell", 1)):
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
fig.legend(h, l, loc="upper left", ncol=2, frameon=False, fontsize=8.2, bbox_to_anchor=(0.085, 0.995), labelcolor=TXT)
fig.text(0.085, 0.006, "LaCrO3, measured Pnma cell, relaxed atoms, G-type AFM. Kohn–Sham PDOS, both spins, aligned at the valence-band top.\n"
         "Measured: Cr t2g feature 1.7 eV above the non-bonding O 2p and 4.5 eV above the main O 2p peak. Data: pes_lacro3.txt.",
         fontsize=7.6, color=TXT2, va="bottom")
fig.tight_layout(rect=(0, 0.06, 1, 0.92))
fig.savefig("pes_lacro3.png", dpi=200, facecolor="white")
