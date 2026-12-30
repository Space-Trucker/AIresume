#!/usr/bin/env python3
"""Ordering temperature of a rocksalt-ordered double perovskite from fitted exchange, by classical Monte Carlo.

Couplings in meV as J S^2 per pair (J > 0 AFM), the jfit.py convention:
  j1   Cr-Ru nearest neighbours (shell 1; the bond average (4 J1ab + 2 J1c) / 6)
  j2a  Cr-Cr, j2b Ru-Ru (shell 2, (1,1,0))
  jaa1 Cr-Cr and jbb1 Ru-Ru at shell-1 distance (only present with antisites, x > 0)
T_c from the Binder-cumulant crossing of the staggered magnetization between system sizes, averaged over
disorder seeds. The classical result is converted with T = T_classical (S+1)/S (S = 3/2 -> 5/3), the
rescaling that reproduces the Cr2O3 Neel temperature to ~5% (Alaei et al., Sci. Data 2025).
usage: tc_run.py name j1 j2a j2b jaa1 jbb1 x L1,L2 T1,T2,...(K, quantum-scaled) nseed > out.txt"""
import sys, time
import numpy as np
sys.path.insert(0, ".")
import heis_mc

name, j1, j2a, j2b, jaa1, jbb1, x = sys.argv[1], *map(float, sys.argv[2:8])
Ls = [int(v) for v in sys.argv[8].split(",")]
TK = [float(v) for v in sys.argv[9].split(",")]
nseed = int(sys.argv[10])
KB = 0.08617333  # meV / K
QS = (1.5 + 1) / 1.5
J = {("A", "B", 1): j1, ("A", "A", 2): j2a, ("B", "B", 2): j2b, ("A", "A", 1): jaa1, ("B", "B", 1): jbb1}
print(f"# {name}: j1 {j1} j2a {j2a} j2b {j2b} jaa1 {jaa1} jbb1 {jbb1} meV, x {x}, L {Ls}, seeds {nseed}")
print("# columns: L T_K(quantum-scaled) T_classical(meV) U4 m_st C seeds")
U = {}
for L in Ls:
    for T in TK:
        tc = T * KB / QS
        rs = []
        for s in range(nseed):
            t0 = time.time()
            r, _ = heis_mc.run(L, J, x=x, temps=[tc], nequil=1500, nmeas=3000, seed=1000 * L + s)
            rs.append(r[0])
        u4 = np.mean([r["U4"] for r in rs]); m = np.mean([r["m"] for r in rs]); C = np.mean([r["C"] for r in rs])
        U[(L, T)] = u4
        print(f"{L} {T:.1f} {tc:.4f} {u4:.4f} {m:.4f} {C:.3f} {nseed}", flush=True)
# crossing of U4(T) between consecutive sizes (linear interpolation of the difference)
for a, b in zip(Ls, Ls[1:]):
    d = np.array([U[(b, T)] - U[(a, T)] for T in TK])
    k = np.flatnonzero(np.sign(d[:-1]) != np.sign(d[1:]))
    if k.size:
        i = k[0]; Tx = TK[i] + (TK[i + 1] - TK[i]) * d[i] / (d[i] - d[i + 1])
        print(f"# Binder crossing L={a}/{b}: T_c = {Tx:.0f} K (quantum-scaled), {Tx / QS:.0f} K classical")
    else:
        print(f"# Binder crossing L={a}/{b}: none in range (U4 difference {d.round(3).tolist()})")
