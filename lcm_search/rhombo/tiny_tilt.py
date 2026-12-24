#!/usr/bin/env python3
"""Symmetry-setting control: the relaxed cubic structure with every O rotated by phi (deg) about [111] through its
Cr neighbour, so pw.x finds R-3 (6 ops) instead of Fm-3m (48). For small phi the energy must equal the cubic one.
usage: tiny_tilt.py cubic.in cubic_relax.out phi out.in prefix"""
import sys, re, itertools, numpy as np
tin, tout, phi, out, prefix = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4], sys.argv[5]
s = open(tin).read(); t = open(tout).read()
s = s.replace("'relax'", "'scf'"); s = re.sub(r"prefix = '[^']*'", f"prefix = '{prefix}'", s); s = re.sub(r'&IONS\n/\n', '', s)
L = s.split('\n'); k = L.index('CELL_PARAMETERS angstrom'); a = L.index('ATOMIC_POSITIONS crystal')
cell = np.array([[float(x) for x in L[i].split()] for i in range(k + 1, k + 4)])
j = t.rfind('ATOMIC_POSITIONS (crystal)'); rows = [l.split()[:4] for l in t[j:].split('\n')[1:11]]
el = [r[0] for r in rows]; cart = np.array([[float(x) for x in r[1:4]] for r in rows]) @ cell
n = np.ones(3) / np.sqrt(3); th = np.radians(phi)
K = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]]); R = np.eye(3) + np.sin(th) * K + (1 - np.cos(th)) * K @ K
icr = el.index('Cr')
for q, e in enumerate(el):
    if e != 'O': continue
    c = min((cart[icr] + np.array(sh) @ cell for sh in itertools.product((-1, 0, 1), repeat=3)), key=lambda c: np.linalg.norm(cart[q] - c))
    cart[q] = c + R @ (cart[q] - c)
fr = cart @ np.linalg.inv(cell)
L[a + 1:a + 11] = [f'{e} ' + ' '.join(f'{x:.10f}' for x in p) for e, p in zip(el, fr)]
open(out, 'w').write('\n'.join(L)); print(out)
