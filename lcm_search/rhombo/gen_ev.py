#!/usr/bin/env python3
"""Fixed-cell HSE06 'relax' inputs for an E(V) scan (QE stress is not valid with ecutfock < ecutrho).
usage: gen_ev.py template.in out.in prefix V_bohr3 [f_CrO] [posfile]
  scales the template cell to volume V (shape kept); positions from posfile's last ATOMIC_POSITIONS (crystal)
  if given, else the template's; if f_CrO is given, each O is put on its Cr-Ru line at fraction f from Cr (cubic only)."""
import sys, re, itertools, numpy as np
tpl, out, prefix, V = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
f = float(sys.argv[5]) if len(sys.argv) > 5 and sys.argv[5] != '-' else None
s = open(tpl).read()
s = s.replace("'vc-relax'", "'relax'"); s = re.sub(r"prefix = '[^']*'", f"prefix = '{prefix}'", s)
s = re.sub(r'&CELL\n(.*\n)*?/\n', '', s)
L = s.split('\n'); k = L.index('CELL_PARAMETERS angstrom'); a = L.index('ATOMIC_POSITIONS crystal')
cell = np.array([[float(x) for x in L[i].split()] for i in range(k + 1, k + 4)])
cell *= (V * 0.529177210903**3 / abs(np.linalg.det(cell)))**(1 / 3)
rows = [L[i].split() for i in range(a + 1, a + 11)]
if len(sys.argv) > 6:
    t = open(sys.argv[6]).read(); j = t.rfind('ATOMIC_POSITIONS (crystal)')
    rows = [l.split()[:4] for l in t[j:].split('\n')[1:11]]
el = [r[0] for r in rows]; fr = np.array([[float(x) for x in r[1:4]] for r in rows])
if f is not None:
    cart = fr @ cell; icr, iru = el.index('Cr'), el.index('Ru')
    for j, e in enumerate(el):
        if e != 'O': continue
        best = None
        for sh1 in itertools.product((-1, 0, 1), repeat=3):
            c = cart[icr] + np.array(sh1) @ cell
            for sh2 in itertools.product((-1, 0, 1), repeat=3):
                r = cart[iru] + np.array(sh2) @ cell
                # O sits near the midpoint of its own nearest-neighbour Cr-Ru pair (|r-c| ~ a/2 = 0.71 |a1|);
                # far pairs (|r-c| >= 0.87 a) can share that midpoint, so exclude them
                d = np.linalg.norm(cart[j] - (c + r) / 2)
                if np.linalg.norm(r - c) < 0.8 * np.linalg.norm(cell[0]) and (best is None or d < best[0]): best = (d, c, r)
        _, c, r = best; cart[j] = c + f * (r - c)
    fr = cart @ np.linalg.inv(cell)
L[k + 1:k + 4] = [' '.join(f'{x:.10f}' for x in v) for v in cell]
L[a + 1:a + 11] = [f'{e} ' + ' '.join(f'{x:.10f}' for x in p) for e, p in zip(el, fr)]
open(out, 'w').write('\n'.join(L))
print(out, f'V={abs(np.linalg.det(cell))/0.529177210903**3:.2f} bohr^3')
