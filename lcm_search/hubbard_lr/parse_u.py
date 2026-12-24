#!/usr/bin/env python3
"""Print 'U_Cr U_Ru' from hp.x's <prefix>.Hubbard_parameters.dat (first 'Hubbard U parameters' table).
Rows look like '1  1  Cr  -1  1  Cr  3d  5.4588' (QE 7.4 has a manifold column), so take the label
from the third token and U from the last one."""
import re, sys
lines = open(sys.argv[1]).read().splitlines()
i = next(k for k, l in enumerate(lines) if "Hubbard U parameters" in l)
U = {}
for l in lines[i + 1:]:
    t = l.split()
    if t and t[0].startswith("="):
        break
    if len(t) >= 7 and t[0].isdigit() and t[1].isdigit():
        U.setdefault(re.match(r"[A-Z][a-z]?", t[2]).group(0), float(t[-1]))
print(f"{U['Cr']:.4f} {U['Ru']:.4f}")
