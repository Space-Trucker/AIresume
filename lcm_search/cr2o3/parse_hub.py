#!/usr/bin/env python3
"""Cr2O3 Hubbard parameters.
  parse_hub.py u  hp_parameters.dat      -> mean on-site U of Cr1, Cr2 from hp.x's 'Hubbard U parameters' table
  parse_hub.py uv card                   -> 'U_Cr V_CrO_mean nV' from a HUBBARD card (V lines between Cr and O)"""
import re, sys
mode, f = sys.argv[1:3]
if mode == "u":
    L = open(f).read().splitlines()
    i = next(k for k, l in enumerate(L) if "Hubbard U parameters" in l)
    U = {}
    for l in L[i + 1:]:
        t = l.split()
        if t and t[0].startswith("="):
            break
        if len(t) >= 7 and t[0].isdigit() and t[1].isdigit() and t[2].startswith("Cr"):
            U.setdefault(t[2], float(t[-1]))
    assert set(U) == {"Cr1", "Cr2"}, U
    print(f"{sum(U.values()) / 2:.4f}")
else:
    U, V = [], []
    for l in open(f):
        t = l.split()
        if len(t) == 6 and t[0] == "V":
            a, b = t[1].split("-")[0], t[2].split("-")[0]
            if a == b and t[3] == t[4]:
                U.append(float(t[5]))
            elif a.startswith("Cr") and b == "O":
                V.append(float(t[5]))
    print(f"{sum(U) / len(U):.4f} {(sum(V) / len(V) if V else 0):.4f} {len(V)}")
