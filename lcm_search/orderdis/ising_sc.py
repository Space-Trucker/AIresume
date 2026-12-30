#!/usr/bin/env python3
"""B-site order parameter S(T) of a rock-salt double perovskite in the nearest-neighbour lattice-gas (Ising) model.

B sites form a simple-cubic lattice; occupation sigma = +1 (B1), -1 (B2); E = J sum_<ij> sigma_i sigma_j, J > 0
favours unlike neighbours (rock-salt order). S = |staggered magnetisation| = 1 - 2 x_antisite, as in Rietveld work.
J from a DFT antisite energy: in the 40-atom cell (2x2x2 B sites, periodic) one nearest-neighbour swap changes
sum sigma_i sigma_j by +16, so J = dE_pair / 16 (an isolated pair would be +20).
Monte Carlo: Metropolis, two-sublattice checkerboard updates, zero field (composition 1/2 on average), L = 24.
Exact reference: T_c = 4.5115 J / k_B (simple-cubic Ising).
usage: ising_sc.py  -> table of S vs t = k_B T / J, written to ising_sc.txt"""
import numpy as np
L = 24
rng = np.random.default_rng(7)
i, j, k = np.indices((L, L, L)); par = (i + j + k) % 2
eps = np.where(par == 0, 1, -1)
s = eps.copy()  # start ordered
rows = []
for t in np.round(np.concatenate([np.arange(2.0, 4.0, 0.25), np.arange(4.0, 4.6, 0.05)]), 3):
    ms = []
    for sweep in range(3000):
        for p in (0, 1):
            h = sum(np.roll(s, d, ax) for ax in range(3) for d in (1, -1))
            dE = 2 * s * h  # J = 1: flipping s_i changes E by -2 s_i h_i J ... sign: E = J s_i h_i -> dE = -2 J s_i h_i
            dE = -dE
            acc = (par == p) & (rng.random(s.shape) < np.exp(-np.clip(dE, 0, None) / t))
            s = np.where(acc, -s, s)
        if sweep >= 1000 and sweep % 5 == 0:
            ms.append(abs(np.mean(s * eps)))
    rows.append((t, np.mean(ms), np.std(ms)))
    print(f"{t:.3f} {np.mean(ms):.4f}", flush=True)
with open("ising_sc.txt", "w") as fh:
    fh.write("# simple-cubic NN Ising (rock-salt order), L = 24, Metropolis; t = k_B T / J; S = <|m_st|>\n# t S sd\n")
    for r in rows:
        fh.write(f"{r[0]:.3f} {r[1]:.4f} {r[2]:.4f}\n")
