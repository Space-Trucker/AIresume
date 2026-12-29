#!/usr/bin/env python3
"""Fit E(conf) = E0 + sum_shells J_s * sum_{pairs in shell s} sigma_i sigma_j  (sigma = +-1, pairs counted once per
cell including periodic images) to pw.x energies of spin configurations.  J_s > 0 is antiferromagnetic and has
S_i S_j folded in (J_s = J S^2 for a Heisenberg model with spin length S).
Shells are found from the cell: pairs of B sites (Cr, Ru) by species and distance window.
usage: jfit.py cell.txt  conf1:file1.out conf2:file2.out ...   [prints coefficients, J (meV), residuals, moments]"""
import re, sys, itertools
import numpy as np
cell = sys.argv[1]
L = open(cell).read().strip().splitlines()
lat = np.array([[float(v) for v in l.split()] for l in L[1:4]])
j = next(i for i, l in enumerate(L) if l.startswith("ATOMIC_POSITIONS"))
pos = [l.split() for l in L[j + 1:] if l.strip()]
B = [(p[0], np.array([float(v) for v in p[1:4]]) @ lat) for p in pos[:4]]
shells = {"J1ab_CrRu": ("CrRu", 3.0, 4.5, "ab"), "J1c_CrRu": ("CrRu", 3.0, 4.5, "c"),
          "J2_CrCr": ("CrCr", 4.5, 6.3, None), "J2_RuRu": ("RuRu", 4.5, 6.3, None)}
def coeffs(conf):
    sig = [1 if c == "u" else -1 for c in conf]
    c = dict.fromkeys(shells, 0.0)
    for a, b in itertools.combinations_with_replacement(range(4), 2):
        for n in itertools.product(range(-3, 4), repeat=3):
            d = B[b][1] + np.array(n) @ lat - B[a][1]
            r = np.linalg.norm(d)
            if r < 1e-3:
                continue
            w = 0.5 if a == b else 1.0  # self-image pairs are seen twice
            pair = "".join(sorted([B[a][0], B[b][0]]))
            for name, (sp, lo, hi, dirn) in shells.items():
                if pair == sp and lo < r < hi:
                    if dirn is not None:
                        isc = abs(d[2]) > 0.7 * r
                        if (dirn == "c") != isc:
                            continue
                    c[name] += w * sig[a] * sig[b]
    return c
rows, E, names, mom = [], [], list(shells), []
for arg in sys.argv[2:]:
    conf, f = arg.split(":")
    txt = open(f).read()
    if "convergence has been achieved" not in txt:
        print("skip (not converged)", conf, f); continue
    e = float(re.findall(r"!\s+total energy\s+=\s+(-?\d+\.\d+)", txt)[-1]) * 13.605693123  # eV
    mags = re.findall(r"atom\s+(\d+) \(R=[^)]*\)\s+charge=\s*[\d.]+\s+magn=\s*(-?[\d.]+)", txt)
    m = {int(a): float(v) for a, v in mags[-20:]} if mags else {}
    c = coeffs(conf); rows.append([1.0] + [c[n] for n in names]); E.append(e)
    mom.append((conf, [round(m.get(i, float('nan')), 2) for i in (1, 2, 3, 4)]))
A = np.array(rows); E = np.array(E)
print("coefficient table (E0 then", names, ")")
for (conf, mm), r, e in zip(mom, A, E):
    print(conf, r[1:], f"E-Emin = {1000 * (e - E.min()):.1f} meV", "moments", mm)
rank = np.linalg.matrix_rank(A)
sol, *_ = np.linalg.lstsq(A, E, rcond=None)
res = E - A @ sol
print(f"rank {rank} of {A.shape[1]} unknowns, {len(E)} configs; rms residual {1000 * np.sqrt(np.mean(res ** 2)):.2f} meV")
for n, v in zip(names, sol[1:]):
    print(f"{n:10s} {1000 * v:8.2f} meV  (J S^2 per pair, >0 AFM)")
