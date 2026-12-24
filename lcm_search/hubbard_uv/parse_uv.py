#!/usr/bin/env python3
"""Read HUBBARD cards (card_it*.txt).
  parse_uv.py show card       -> 'U_Cr U_Ru V_CrO V_RuO' (V_XO = mean over the X-d / O-2p lines; 0 if none)
  parse_uv.py cmp old new     -> 'U_Cr U_Ru V_CrO V_RuO conv' of the new card, which must have six equal
                                 Cr-O and six equal Ru-O lines; conv = 1 if |dU| < 0.1 eV and |dV| < 0.02 eV."""
import sys
def read(f):
    U, V = {"Cr": 0.0, "Ru": 0.0}, {"Cr": [], "Ru": []}
    for l in open(f):
        t = l.split()
        if len(t) == 6 and t[0] == "V":
            a, b, val = t[1].split("-")[0], t[2].split("-")[0], float(t[5])
            if a == b and t[3] == t[4]:
                U[a] = val
            elif b == "O" and a in V:
                V[a].append(val)
        elif len(t) == 3 and t[0] == "U":
            U[t[1].split("-")[0]] = float(t[2])
    return U, V
fmt = lambda U, v: f"{U['Cr']:.4f} {U['Ru']:.4f} {v['Cr']:.4f} {v['Ru']:.4f}"
mean = lambda V: {a: (sum(x) / len(x) if x else 0.0) for a, x in V.items()}
if sys.argv[1] == "show":
    U, V = read(sys.argv[2]); print(fmt(U, mean(V)))
else:
    U0, V0 = read(sys.argv[2]); U1, V1 = read(sys.argv[3]); v0, v1 = mean(V0), mean(V1)
    assert all(len(V1[a]) == 6 and max(V1[a]) - min(V1[a]) < 1e-3 for a in V1), V1
    conv = all(abs(U1[a] - U0[a]) < 0.1 and abs(v1[a] - v0[a]) < 0.02 for a in ("Cr", "Ru"))
    print(fmt(U1, v1), int(conv))
