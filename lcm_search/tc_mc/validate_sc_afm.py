#!/usr/bin/env python3
"""Validation: classical Heisenberg AFM on the simple-cubic lattice (all nearest-neighbour J = 1).
Reference T_N = 1.443 J (Peczak, Ferrenberg & Landau 1991 give 1.4430 for the FM; same for the bipartite AFM).
Binder cumulants for L = 8, 12, 16 must cross near 1.443."""
import heis_mc
J = {("A", "B", 1): 1.0, ("A", "A", 1): 1.0, ("B", "B", 1): 1.0}
for L in (8, 12, 16):
    S = None
    for T in (1.38, 1.41, 1.443, 1.47, 1.50):
        r, S = heis_mc.run(L, J, temps=[T], nequil=600, nmeas=2400, seed=100 + L, S0=S)
        r = r[0]; print(f"L={L:2d} T={T:.3f} U4={r['U4']:.4f} m={r['m']:.4f} C={r['C']:.3f}", flush=True)
