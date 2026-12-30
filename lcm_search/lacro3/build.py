#!/usr/bin/env python3
"""Starting Pnma (a-a-c+) cell of LaCrO3, 20 atoms, for a fixed-cell relaxation of the internal coordinates.
Octahedral pattern from ../ca2crruo6/build.py (same tilt construction, all B = Cr, A = La); the cell is then set to
the measured orthorhombic lattice, a = 5.4813, b = 5.5181 (short axes), c = 7.7611 A (long, in-phase rotation axis)
(Gupta et al., Table I, experimental values; Pnma setting a, b, c = 5.4813, 7.7611, 5.5181 A).
G-type AFM: B sites with even i+j+k -> Cr1 (spin up), odd -> Cr2 (spin down).
usage: build.py tilt_deg rot_deg > cell.txt"""
import subprocess, sys
t, f = sys.argv[1:3]
out = subprocess.run([sys.executable, "-I", "../ca2crruo6/build.py", "3.88", t, f], capture_output=True, text=True,
                     check=True).stdout.splitlines()
i = out.index("ATOMIC_POSITIONS crystal")
print("CELL_PARAMETERS angstrom\n  5.48130000 0.00000000 0.00000000\n  0.00000000 5.51810000 0.00000000\n"
      "  0.00000000 0.00000000 7.76110000\nATOMIC_POSITIONS crystal")
rows = out[i + 1:]
ren = {"Cr": "Cr1", "Ru": "Cr2", "Ca": "La", "O": "O"}
for r in rows:
    e, *x = r.split()
    print(f"{ren[e]:3s} " + " ".join(x))
