#!/usr/bin/env python3
"""Experimental corundum Cr2O3 (R-3c) in the 10-atom rhombohedral primitive cell, Cr spins +-+- along c.
Hexagonal a = 4.9588 A, c = 13.5942 A; Cr 12c z = 0.34750; O 18e x = 0.30560 (room-temperature X-ray values,
standard literature structure; Finger & Hazen 1980 give a = 4.9607, c = 13.599, z = 0.3475, x = 0.3058).
usage: build.py [a c z x] > cell_exp.txt"""
import sys, numpy as np
a, c, z, x = (map(float, sys.argv[1:5]) if len(sys.argv) > 4 else (4.9588, 13.5942, 0.34750, 0.30560))
H = np.array([[a, 0, 0], [-a / 2, a * np.sqrt(3) / 2, 0], [0, 0, c]])
cen = [(0, 0, 0), (2 / 3, 1 / 3, 1 / 3), (1 / 3, 2 / 3, 2 / 3)]
cr = [(0, 0, z), (0, 0, -z + .5), (0, 0, -z), (0, 0, z + .5)]
ox = [(x, 0, .25), (0, x, .25), (-x, -x, .25), (-x, 0, .75), (0, -x, .75), (x, x, .75)]
P = np.array([[2 / 3, 1 / 3, 1 / 3], [-1 / 3, 1 / 3, 1 / 3], [-1 / 3, -2 / 3, 1 / 3]]) @ H  # rhombohedral vectors
Pinv = np.linalg.inv(P)
def reduce(lst):
    out = []
    for f in lst:
        for t in cen:
            r = ((np.array(f) + t) @ H) @ Pinv % 1.0
            r[np.abs(r - 1) < 1e-6] = 0
            if not any(np.linalg.norm((r - q + .5) % 1 - .5) < 1e-5 for q in out):
                out.append(r)
    return out
C, O = reduce(cr), reduce(ox)
assert len(C) == 4 and len(O) == 6, (len(C), len(O))
# order Cr along the trigonal axis and alternate spins (+ - + -): the measured Cr2O3 ground state
C.sort(key=lambda r: ((r @ P)[2]) % (P.sum(0)[2]))
print("CELL_PARAMETERS angstrom")
for v in P: print("  %.9f %.9f %.9f" % tuple(v))
print("ATOMIC_POSITIONS crystal")
for i, r in enumerate(C): print("Cr%d %.10f %.10f %.10f" % ((1 if i % 2 == 0 else 2,) + tuple(r)))
for r in O: print("O   %.10f %.10f %.10f" % tuple(r))
