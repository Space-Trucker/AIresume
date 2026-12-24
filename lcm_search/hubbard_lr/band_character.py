#!/usr/bin/env python3
"""Atomic character of the band-edge states from a collinear projwfc.x output.
usage: band_character.py projwfc.out E_VBM_up E_VBM_dn E_CBM_up E_CBM_dn   (eV, from ../analyze.py)
Sums Loewdin weights by element and shell (Cr/Ru d split into t2g = m 2,3,5 and eg = m 1,4)
over all states within 5 meV of each edge, averaged over the degenerate set."""
import re, sys
txt = open(sys.argv[1]).read()
E = dict(zip(["VBM up", "VBM dn", "CBM up", "CBM dn"], map(float, sys.argv[2:6])))
lab = {}
for n, el, l, m in re.findall(r"state #\s*(\d+): atom\s+\d+ \((\w+)\s*\), wfc\s+\d+ \(l=(\d) m=\s*(\d)\)", txt):
    l, m = int(l), int(m)
    lab[int(n)] = el + ("-s" if l == 0 else "-p" if l == 1 else ("-t2g" if m in (2, 3, 5) else "-eg") if l == 2 else "-f")
blocks = re.split(r"\n k = ", txt)[1:]
half = len(blocks) // 2  # LSDA: spin-up k-points first, then spin-down
for key, e0 in E.items():
    spin_blocks = blocks[:half] if key.endswith("up") else blocks[half:]
    acc, cnt, where = {}, 0, set()
    for ik, b in enumerate(spin_blocks):
        for e, body in re.findall(r"==== e\(\s*\d+\) =\s*(-?\d+\.\d+) eV ====\s*\n(.*?)\|psi\|\^2", b, re.S):
            if abs(float(e) - e0) < 0.005:
                cnt += 1; where.add(" ".join(b.split("\n", 1)[0].split()[:3]))
                for w, s in re.findall(r"(\d\.\d+)\*\[#\s*(\d+)\]", body):
                    acc[lab[int(s)]] = acc.get(lab[int(s)], 0) + float(w)
    top = sorted(((v / cnt, k) for k, v in acc.items()), reverse=True)[:6] if cnt else []
    print(f"{key} ({e0:.3f} eV; {cnt} states at k = {', '.join(sorted(where))}): " + ", ".join(f"{k} {v:.2f}" for v, k in top))
