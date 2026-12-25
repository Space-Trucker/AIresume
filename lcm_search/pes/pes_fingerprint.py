#!/usr/bin/env python3
"""Predicted valence-band photoemission of ordered cubic Sr2CrRuO6 for the two families of methods.

Reads pdos/<run>.csv (aggregate_pdos.py) and cross_sections_yeh_lindau.json; writes
  pes_fingerprint.txt  - fingerprint numbers for every run
  pes_spectra.csv      - the plotted spectra (binding energy grid, one column per run and technique)
  pes_fingerprint.png  - figure

Model: occupied Kohn-Sham PDOS (both spins), aligned at the valence-band top (BE = 0), Gaussian-broadened.
  Cr-resonant PES (Cr 2p->3d, on minus off resonance) ~ occupied Cr 3d PDOS,                FWHM 0.4 eV
  Al K-alpha XPS (1486.6 eV)  ~ sum over El, l of sigma(El, l) x PDOS(El, l),                FWHM 0.5 eV
  He II UPS (40.8 eV)         ~ same with 40.8 eV cross-sections,                            FWHM 0.3 eV
sigma: Yeh & Lindau (1985) per electron. Sr d is left out (its tabulated d value is the 3d core level).
No final-state (multiplet, satellite), matrix-element or lifetime effects: the positions of the Cr 3d weight
relative to the valence-band top are the prediction, not the line shapes."""
import json
import numpy as np

RUNS = [  # label, csv, legend name, colour slot (fixed per method)
    ("hse06_k4", "HSE06 (k = 4)", "#257de0"),
    ("lr_UV", "DFT+U+V, linear response", "#f47230"),
    ("pbeu_U3_3", "PBE+U, U_Cr = U_Ru = 3 eV", "#00b894"),
    ("lr_U", "PBE+U, linear-response U", "#f2a600"),
]
EXTRA = [("hse06_k2", "HSE06 (k = 2)"), ("pbeu_U3_0.5", "PBE+U, U_Cr = 3, U_Ru = 0.5 eV")]
NATIVE_FWHM = 1.665 * 0.005 * 13.6057  # projwfc Gaussian, degauss = 0.005 Ry
FWHM = {"cr_res": 0.4, "alka": 0.5, "he2": 0.3}
XS = json.load(open("cross_sections_yeh_lindau.json"))
BE = np.round(np.arange(-1.0, 9.0001, 0.01), 3)


def load(label):
    f = f"pdos/{label}.csv"
    meta = open(f).readline().split()
    vbm = max(float(meta[3]), float(meta[5])); cbm = min(float(meta[7]), float(meta[9]))
    d = np.genfromtxt(f, delimiter=",", names=True, skip_header=1)
    occ = d["E"] <= 0.5 * (vbm + cbm)
    return d, occ, vbm, cbm


def broaden(be, y, fwhm):
    """Add Gaussian broadening so the total FWHM (with projwfc's own) is fwhm; return y on the BE grid."""
    extra = np.sqrt(max(fwhm ** 2 - NATIVE_FWHM ** 2, 1e-6)) / 2.3548
    dx = be[1] - be[0]
    k = np.arange(-5 * extra, 5 * extra + dx, dx)
    g = np.exp(-0.5 * (k / extra) ** 2); g /= g.sum()
    yb = np.convolve(y, g, mode="same")
    return np.interp(BE, be, yb, left=0.0, right=0.0)


def channels(d, occ):
    names = d.dtype.names
    out = {}
    for n in names:
        if n == "E":
            continue
        el, l, s = n.split("_")
        if l in ("t2g", "eg"):
            continue
        out[(el, l)] = out.get((el, l), 0) + np.where(occ, d[n], 0.0)
    return out


def spectra(label):
    d, occ, vbm, cbm = load(label)
    be = vbm - d["E"]                       # binding energy below the valence-band top
    order = np.argsort(be); be = be[order]
    ch = {k: v[order] for k, v in channels(d, occ).items()}
    sp = {"cr_res": broaden(be, ch[("Cr", "d")], FWHM["cr_res"])}
    for src in ("alka", "he2"):
        tot = np.zeros_like(be); crd = np.zeros_like(be)
        for (el, l), y in ch.items():
            if el == "Sr" and l == "d":
                continue
            sig = XS[src]["Mb_per_electron"][el].get(l) or 0.0
            tot += sig * y
            if (el, l) == ("Cr", "d"):
                crd = sig * y
        sp[src] = broaden(be, tot, FWHM[src])
        sp[src + "_crfrac"] = np.trapezoid(np.where((be >= 0) & (be <= 8), crd, 0), be) / \
            np.trapezoid(np.where((be >= 0) & (be <= 8), tot, 0), be)
    # fingerprint numbers from the native-broadening occupied Cr 3d weight, 0-8 eV below the top
    w = np.where((be >= -0.3) & (be <= 8), ch[("Cr", "d")], 0.0)
    crt = np.where((be >= -0.3) & (be <= 8), sum(np.where(occ[order], d[n][order], 0) for n in ("Cr_t2g_up", "Cr_t2g_dn")), 0.0)
    sp["centroid"] = np.trapezoid(w * be, be) / np.trapezoid(w, be)
    sp["t2g_centroid"] = np.trapezoid(crt * be, be) / np.trapezoid(crt, be)
    sp["frac1"] = np.trapezoid(np.where(be <= 1.0, w, 0), be) / np.trapezoid(w, be)
    for key, lo, hi in (("top", 0.0, 1.2), ("deep", 3.5, 6.0)):
        m = (BE >= lo) & (BE <= hi)
        i = np.argmax(sp["cr_res"][m])
        sp[key + "_be"], sp[key + "_h"] = BE[m][i], sp["cr_res"][m][i]
    sp["ratio"] = sp["top_h"] / sp["deep_h"]
    sp["gap"] = cbm - vbm
    return sp


S = {lab: spectra(lab) for lab, *_ in RUNS + EXTRA}

with open("pes_fingerprint.txt", "w") as fh:
    fh.write("# Predicted photoemission fingerprint of ordered cubic Sr2CrRuO6 (pes_fingerprint.py). Binding energies in eV\n"
             "# below the valence-band top. Cr 3d centroid and t2g centroid: occupied Cr 3d (t2g) weight within 8 eV.\n"
             "# 'Cr 3d within 1 eV': share of that weight in the top 1 eV. Cr-resonant spectrum (FWHM 0.4 eV): top peak =\n"
             "# maximum within 0-1.2 eV, deep peak = maximum within 3.5-6 eV, ratio = top / deep height (scale-free).\n"
             "# Cr share of XPS/UPS: Cr 3d part of the cross-section-weighted intensity, 0-8 eV.\n")
    fh.write("run | gap | Cr 3d centroid | Cr t2g centroid | Cr 3d within 1 eV | top peak | deep peak | top/deep | Cr share Al Ka | Cr share He II\n")
    for lab, name in [(r[0], r[1]) for r in RUNS] + EXTRA:
        s = S[lab]
        fh.write(f"{name} | {s['gap']:.2f} | {s['centroid']:.2f} | {s['t2g_centroid']:.2f} | {100 * s['frac1']:.0f}% | "
                 f"{s['top_be']:.2f} | {s['deep_be']:.2f} | {s['ratio']:.2f} | {100 * s['alka_crfrac']:.0f}% | {100 * s['he2_crfrac']:.0f}%\n")

with open("pes_spectra.csv", "w") as fh:
    cols = [(lab, t) for lab, *_ in RUNS for t in ("cr_res", "alka", "he2")]
    fh.write("# Spectra on a binding-energy grid (eV below the valence-band top). cr_res: Cr 3d states/eV per f.u.;\n"
             "# alka, he2: Yeh-Lindau-weighted intensity, Mb/eV per f.u. Gaussian FWHM 0.4 / 0.5 / 0.3 eV.\n")
    fh.write(",".join(["BE"] + [f"{lab}_{t}" for lab, t in cols]) + "\n")
    for i, x in enumerate(BE):
        fh.write(",".join([f"{x:.2f}"] + [f"{S[lab][t][i]:.5g}" for lab, t in cols]) + "\n")

# ---------------------------------------------------------------- figure
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

TXT, TXT2, GRID = "#191919", "#666666", "#e3e3e3"
plt.rcParams.update({"font.size": 9.5, "axes.edgecolor": GRID, "axes.labelcolor": TXT2, "xtick.color": TXT2,
                     "ytick.color": TXT2, "axes.titlecolor": TXT, "axes.titlesize": 10.5, "axes.titleweight": "bold",
                     "axes.titlelocation": "left", "lines.linewidth": 1.5, "lines.solid_capstyle": "round",
                     "lines.solid_joinstyle": "round"})
fig, axes = plt.subplots(3, 1, figsize=(7.2, 9.4), sharex=True)
panels = [("cr_res", "A  Cr-resonant photoemission (Cr 2p→3d): Cr 3d weight", "Cr 3d states / eV / f.u.", [r[0] for r in RUNS], 1.0),
          ("alka", "B  Al Kα XPS (1486.6 eV), cross-section weighted: HSE06 vs DFT+U+V", "Intensity (10⁻³ Mb / eV / f.u.)", ["hse06_k4", "lr_UV"], 1e3),
          ("he2", "C  He II UPS (40.8 eV), cross-section weighted: HSE06 vs DFT+U+V", "Intensity (Mb / eV / f.u.)", ["hse06_k4", "lr_UV"], 1.0)]
color = {r[0]: r[2] for r in RUNS}; name = {r[0]: r[1] for r in RUNS}
for ax, (key, title, ylab, labs, scale) in zip(axes, panels):
    for lab in labs:
        ax.plot(BE, S[lab][key] * scale, color=color[lab], label=name[lab], zorder=3)
    ax.axvline(0, color=TXT2, lw=1.0, ls=(0, (6, 4)), zorder=2)
    ax.set_title(title, pad=6)
    ax.set_ylabel(ylab)
    ax.grid(True, axis="y", color=GRID, lw=0.7)
    ax.set_axisbelow(True)
    for sp_ in ("top", "right"):
        ax.spines[sp_].set_visible(False)
    ax.set_ylim(bottom=0)
    ax.tick_params(length=0)
axes[0].set_xlim(8.5, -0.8)  # photoemission convention: binding energy increases to the left
axes[-1].set_xlabel("Binding energy below the valence-band top (eV)")
for ax in axes:
    ax.annotate("VB top", (0, 1.0), xycoords=("data", "axes fraction"), xytext=(0, 3), textcoords="offset points",
                ha="center", va="bottom", fontsize=8.3, color=TXT2)
# selective direct labels on panel A: the two camps' distinguishing features (leader lines to the peaks)
a0 = axes[0]
pt = S["hse06_k4"]; pu = S["lr_UV"]
a0.annotate(f"HSE06, PBE+U (U = 3 eV):\nCr t2g at the VB top\nnear-top / deep peak = {pt['ratio']:.2f}",
            (pt["top_be"], pt["top_h"]), xytext=(2.0, 2.35), ha="center", va="bottom", fontsize=8.3, color=TXT,
            arrowprops=dict(arrowstyle="-", color=TXT2, lw=0.7, shrinkA=2, shrinkB=3))
a0.annotate(f"Linear-response U and U+V:\nCr t2g pushed down\nnear-top / deep peak = {pu['ratio']:.2f}",
            (pu["deep_be"], pu["deep_h"]), xytext=(7.05, 2.35), ha="center", va="bottom", fontsize=8.3, color=TXT,
            arrowprops=dict(arrowstyle="-", color=TXT2, lw=0.7, shrinkA=2, shrinkB=3))
a0.set_ylim(0, 3.45)
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc="upper left", ncol=2, frameon=False, fontsize=8.8, bbox_to_anchor=(0.085, 0.995), labelcolor=TXT,
           handlelength=1.8)
fig.text(0.085, 0.006, "Kohn–Sham PDOS of ordered cubic Sr2CrRuO6, both spins, aligned at the valence-band top. Gaussian FWHM "
         "0.4 / 0.5 / 0.3 eV;\nYeh–Lindau cross-sections per electron. No multiplet, satellite or matrix-element effects: "
         "compare peak positions\nand the near-top / deep Cr peak ratio, not line shapes. Data: pes_spectra.csv, pes_fingerprint.txt.",
         fontsize=7.6, color=TXT2, va="bottom")
fig.tight_layout(rect=(0, 0.05, 1, 0.955))
fig.savefig("pes_fingerprint.png", dpi=200, facecolor="white")
print(open("pes_fingerprint.txt").read())
