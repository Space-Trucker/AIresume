#!/usr/bin/env python3
"""Depth of the occupied spin-down Cr t2g band below the spin-down valence-band top, from a collinear projwfc.x output.
usage: cr_t2g_depth.py projwfc.out E_VBM_dn [w_min]
Prints the highest occupied spin-down state with Cr t2g weight >= w_min (default 0.25) and the weight-averaged
energy of the occupied Cr t2g band (states within 8 eV below the VBM), both relative to the spin-down VBM."""
import re, sys
txt = open(sys.argv[1]).read(); evbm = float(sys.argv[2]); wmin = float(sys.argv[3]) if len(sys.argv) > 3 else 0.25
t2g = {int(n) for n, l, m in re.findall(r"state #\s*(\d+): atom\s+\d+ \(Cr\s*\), wfc\s+\d+ \(l=(\d) m=\s*(\d)\)", txt)
       if l == "2" and m in ("2", "3", "5")}
blocks = re.split(r"\n k = ", txt)[1:]
dn = blocks[len(blocks) // 2:]
top, sw, swe = None, 0.0, 0.0
for b in dn:
    for e, body in re.findall(r"==== e\(\s*\d+\) =\s*(-?\d+\.\d+) eV ====\s*\n(.*?)\|psi\|\^2", b, re.S):
        e = float(e)
        if e > evbm + 1e-3 or e < evbm - 8:
            continue
        w = sum(float(x) for x, s in re.findall(r"(\d\.\d+)\*\[#\s*(\d+)\]", body) if int(s) in t2g)
        sw += w; swe += w * e
        if w >= wmin and (top is None or e > top[0]):
            top = (e, w)
print(f"top Cr-t2g state (weight >= {wmin}): {top[0] - evbm:+.3f} eV (weight {top[1]:.2f}); "
      f"Cr-t2g band centre: {swe / sw - evbm:+.2f} eV (relative to the spin-down VBM)")
