#!/usr/bin/env python3
"""Sum projwfc.x PDOS files (collinear, nspin = 2) by element and shell into one compact CSV per run.

usage: aggregate_pdos.py label pdos_prefix pw_output out.csv
  pdos_prefix: path + filpdos of the projwfc.x run (files <prefix>.pdos_atm#N(El)_wfc#M(l))
  pw_output:   the pw.x output of the same run (band edges via ../analyze.py)

Columns: E (eV, as printed by pw.x), then <El>_<l>_<up|dn> in states/eV per cell, plus Cr_t2g_* and Cr_eg_*
(m = 2, 3, 5 and m = 1, 4 of the real harmonics). Only E within [VBM - 12, CBM + 6] eV is kept.
The first line records the band edges: # label VBM_up VBM_dn CBM_up CBM_dn."""
import glob, re, sys
import numpy as np
sys.path.insert(0, "/home/user/AIresume/lcm_search")
import analyze

label, prefix, pwout, out = sys.argv[1:5]
data, *_ = analyze.parse(pwout)
r = analyze.edges(data)
vbm, cbm = max(r["up"][0], r["dn"][0]), min(r["up"][1], r["dn"][1])

cols, E = {}, None
files = sorted(glob.glob(glob.escape(prefix) + ".pdos_atm#*"))
assert files, prefix
for f in files:
    m = re.search(r"atm#\d+\((\w+)\)_wfc#\d+\((\w)\)$", f)
    el, l = m.group(1), m.group(2)
    a = np.loadtxt(f)
    if E is None:
        E = a[:, 0]
    assert a.shape[0] == E.size and np.allclose(a[:, 0], E), f
    for s, c in (("up", 1), ("dn", 2)):
        cols[f"{el}_{l}_{s}"] = cols.get(f"{el}_{l}_{s}", 0) + a[:, c]
    if el == "Cr" and l == "d":
        # columns after E, ldos_up, ldos_dn: (m=1 up, m=1 dn), ..., (m=5 up, m=5 dn)
        for s, off in (("up", 0), ("dn", 1)):
            pm = [a[:, 3 + 2 * k + off] for k in range(5)]
            cols[f"Cr_t2g_{s}"] = cols.get(f"Cr_t2g_{s}", 0) + pm[1] + pm[2] + pm[4]
            cols[f"Cr_eg_{s}"] = cols.get(f"Cr_eg_{s}", 0) + pm[0] + pm[3]
keep = (E >= vbm - 12) & (E <= cbm + 6)
names = sorted(cols)
with open(out, "w") as fh:
    fh.write(f"# {label} VBM_up {r['up'][0]:.4f} VBM_dn {r['dn'][0]:.4f} CBM_up {r['up'][1]:.4f} CBM_dn {r['dn'][1]:.4f}\n")
    fh.write(",".join(["E"] + names) + "\n")
    for i in np.where(keep)[0]:
        fh.write(",".join([f"{E[i]:.3f}"] + [f"{cols[n][i]:.5g}" for n in names]) + "\n")
print(label, len(files), "files ->", out, f"VBM {vbm:.3f} CBM {cbm:.3f}", f"{keep.sum()} rows")
