#!/usr/bin/env python3
"""Print 'U_Cr U_Ru' from hp.x's <prefix>.Hubbard_parameters.dat (first 'Hubbard U parameters' table)."""
import re, sys
t = open(sys.argv[1]).read()
t = t[t.find("Hubbard U parameters"):]
U = {}
for m in re.finditer(r"^\s*\d+\s+\d+\s+([A-Z][a-z]?)\S*\s+\d+\s+\d+\s+\S+\s+(-?\d+\.\d+)\s*$", t, re.M):
    U.setdefault(m.group(1), float(m.group(2)))
print(f"{U['Cr']:.4f} {U['Ru']:.4f}")
