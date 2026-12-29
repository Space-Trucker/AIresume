#!/usr/bin/env python3
"""Starting P21/n (a-a-b+) cell of rock-salt-ordered Ca2CrRuO6, 20 atoms, for a PBE+U vc-relax.
Cell: a = a_p(1,1,0), b = a_p(-1,1,0), c = 2 a_p(0,0,1) in pseudocubic axes. B(i,j,k) at integer pseudocubic sites,
Cr if i+j+k even, Ru if odd. Octahedral rotation at B(i,j,k): w = (t s3, t s3, f s2) with s3 = (-1)^(i+j+k),
s2 = (-1)^(i+j): antiphase about x and y (a-a-), in phase about z (b+). These signs keep every shared O consistent.
O between B and B + e_m is displaced by w(B) x (a_p/2) e_m; Ca at the body centres.
usage: build.py a_p tilt_deg rot_deg > cell.txt  (CELL_PARAMETERS + ATOMIC_POSITIONS crystal, Cr Cr Ru Ru Ca x4 O x12)"""
import sys
import numpy as np
ap, t, f = float(sys.argv[1]), np.radians(float(sys.argv[2])), np.radians(float(sys.argv[3]))
A = ap * np.array([[1, 1, 0], [-1, 1, 0], [0, 0, 2]], float)
inv = np.linalg.inv(A)
def frac(r): return np.mod(r @ inv + 1e-9, 1.0) - 1e-9
sites = {}
for i in range(-2, 3):
    for j in range(-2, 3):
        for k in range(0, 2):
            r = np.array([i, j, k], float) * ap
            sites[tuple(np.round(frac(r), 6))] = (i, j, k)
B = {}
for fr, (i, j, k) in sites.items():
    B.setdefault(fr, (i, j, k))
assert len(B) == 4, len(B)
atoms = []
for fr, (i, j, k) in sorted(B.items(), key=lambda x: (x[1][0] + x[1][1] + x[1][2]) % 2):
    atoms.append(("Cr" if (i + j + k) % 2 == 0 else "Ru", np.array(fr)))
O = {}
for fr, (i, j, k) in B.items():
    s3, s2 = (-1) ** (i + j + k), (-1) ** (i + j)
    w = np.array([t * s3, t * s3, f * s2])
    for m in range(3):
        e = np.zeros(3); e[m] = 1
        r = np.array([i, j, k], float) * ap + 0.5 * ap * e + np.cross(w, 0.5 * ap * e)
        key = tuple(np.round(frac(np.array([i, j, k], float) * ap + 0.5 * ap * e), 5))
        if key not in O:
            O[key] = frac(r)
assert len(O) == 12, len(O)
ca = []
for fr, (i, j, k) in B.items():
    r = (np.array([i, j, k], float) + 0.5) * ap
    s = (-1) ** k
    # no A shift: P21/n already allows Ca to move during the relaxation
    key = tuple(np.round(frac((np.array([i, j, k], float) + 0.5) * ap), 5))
    ca.append((key, frac(r)))
ca = {k: v for k, v in ca}
assert len(ca) == 4, len(ca)
atoms += [("Ca", v) for v in ca.values()] + [("O", v) for v in O.values()]
print("CELL_PARAMETERS angstrom")
for v in A: print(f"  {v[0]:.8f} {v[1]:.8f} {v[2]:.8f}")
print("ATOMIC_POSITIONS crystal")
for e, p in atoms: print(f"{e:2s} {p[0]:.8f} {p[1]:.8f} {p[2]:.8f}")
