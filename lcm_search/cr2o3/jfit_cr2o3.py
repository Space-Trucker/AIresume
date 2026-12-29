#!/usr/bin/env python3
"""Fit Cr2O3 exchange combinations to spin-configuration energies; compare with neutron spin waves.
E = E0 + sum_s J_s sum_pairs sigma_i sigma_j  (J > 0 AFM, S^2 folded in). In the 10-atom cell shells 1 & 3 and 2 & 5
have proportional coefficients, so the fit gives c1 = J1 + 3 J3, c2 = J2 + J5/3 and J4.
Neutron (Samuelsen et al. 1970, restated in Alaei et al., Sci. Data 2025, J~ = J S^2, sign flipped to J > 0 = AFM):
J1 33.867, J2 15.363, J3 0.351, J4 -0.076, J5 0.855 meV  ->  c1 = 34.92, c2 = 15.65, J4 = -0.08 meV.
usage: jfit_cr2o3.py conf:file.out ..."""
import itertools, re, sys
import numpy as np
t = open("/home/user/AIresume/lcm_search/cr2o3/cell_exp.txt").read().split("\n")
lat = np.array([[float(v) for v in l.split()] for l in t[1:4]])
P = [np.array([float(v) for v in l.split()[1:]]) @ lat for l in t[5:9]]
sh = [(2.6, 2.7), (2.85, 2.95), (3.4, 3.45), (3.6, 3.7), (4.1, 4.2)]
def co(conf):
    s = [1 if c == "u" else -1 for c in conf]; c = np.zeros(5)
    for a, b in itertools.combinations_with_replacement(range(4), 2):
        for n in itertools.product(range(-3, 4), repeat=3):
            r = np.linalg.norm(P[b] + np.array(n) @ lat - P[a])
            for k, (lo, hi) in enumerate(sh):
                if lo < r < hi: c[k] += (0.5 if a == b else 1) * s[a] * s[b]
    return np.array([c[0], c[1], c[3]])  # J1 column (J3 = J1/3 pattern), J2 column (J5 = J2/3 pattern), J4
rows, E, lab = [], [], []
for arg in sys.argv[1:]:
    conf, f = arg.split(":"); txt = open(f).read()
    if "convergence has been achieved" not in txt: print("skip", conf); continue
    E.append(float(re.findall(r"!\s+total energy\s+=\s+(-?\d+\.\d+)", txt)[-1]) * 13.605693123)
    rows.append([1.0, *co(conf)]); lab.append(conf)
    m = re.findall(r"atom\s+(\d+) \(R=[^)]*\)\s+charge=\s*[\d.]+\s+magn=\s*(-?[\d.]+)", txt)
    print(conf, "Cr moments", [float(v) for a, v in m[-10:][:4]], f"E = {E[-1]:.5f} eV")
A, E = np.array(rows), np.array(E)
sol, *_ = np.linalg.lstsq(A, E, rcond=None)
print(f"rank {np.linalg.matrix_rank(A)}, rms residual {1000 * np.sqrt(np.mean((E - A @ sol) ** 2)):.2f} meV")
ref = dict(c1=34.92, c2=15.65, J4=-0.08)
for (n, r), v in zip(ref.items(), sol[1:]):
    print(f"{n:3s} DFT {1000 * v:7.2f} meV   neutron {r:6.2f} meV   ratio {1000 * v / r if abs(r) > 1 else float('nan'):.2f}")
