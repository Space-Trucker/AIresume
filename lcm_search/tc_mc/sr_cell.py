#!/usr/bin/env python3
"""20-atom sqrt2 x sqrt2 x 2 cell of cubic (Fm-3m) Sr2CrRuO6 at the PBE+U geometry of runs/Ru_FiM_scf.in
(celldm(1) = 14.838885 bohr, a_p = 3.92622 A, O at x = 0.25103 of the conventional cell: Cr-O 1.9713 A).
Built from ../ca2crruo6/build.py with zero tilts, then each O moved along its Cr-Ru bond.
usage: sr_cell.py untilted_cell.txt > sr_cell.txt"""
import sys, numpy as np
L = open(sys.argv[1]).read().strip().splitlines()
lat = np.array([[float(v) for v in l.split()] for l in L[1:4]])
pos = [(l.split()[0], np.array([float(v) for v in l.split()[1:]])) for l in L[5:]]
ap = 3.92622; dcro = 0.25103 * 14.838885 * 0.529177210903
cr = [p @ lat for e, p in pos if e == "Cr"]
out = []
for e, p in pos:
    if e == "O":
        r = p @ lat
        best = None
        for c in cr:
            for n in np.ndindex(3, 3, 3):
                cc = c + (np.array(n) - 1) @ lat
                d = r - cc
                if abs(np.linalg.norm(d) - ap / 2) < 1e-3:
                    best = cc + d / np.linalg.norm(d) * dcro
        assert best is not None
        p = np.mod(best @ np.linalg.inv(lat), 1.0)
    out.append(("Sr" if e == "Ca" else e, p))
print(L[0]); [print(l) for l in L[1:4]]; print(L[4])
for e, p in out: print(f"{e:2s} {p[0]:.8f} {p[1]:.8f} {p[2]:.8f}")
