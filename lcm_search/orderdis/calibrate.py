#!/usr/bin/env python3
"""Calibrated Cr/Ru order-disorder prediction for Sr2CrRuO6, using Sr2FeMoO6 as the free experiment.

Model: nearest-neighbour simple-cubic Ising (lattice gas) on the B sites, rock-salt order. In the periodic 40-atom
cell (2x2x2 B sites) one swapped B pair changes the pair sum by 16, so J = dE_swap / 16. The same cell and mapping
are used for both compounds, so mapping errors cancel in the calibration factor.
Measured (Shimada et al., Chem. Mater. 15, 4494 (2003)): equilibrium long-range order S = 0.915 at 1200 C and
0.83 at 1300 C in Sr2FeMoO6 -> J_exp(SFMO) from the Monte Carlo S(t) table (ising_sc.txt, t = k_B T / J).
Calibration: J_exp(SCRO) = J_DFT(SCRO) * J_exp(SFMO) / J_DFT(SFMO), done separately for unrelaxed and relaxed
swap energies. Writes calibrate.txt."""
import re, sys
import numpy as np

KB = 8.617333e-5
RY = 13.605693123
t, S = np.loadtxt("ising_sc.txt", usecols=(0, 1), unpack=True)
TC_T = 4.5115  # simple-cubic Ising critical point, k_B T_c / J


def t_of_S(s):  # S decreases with t
    return float(np.interp(s, S[::-1], t[::-1]))


def S_of_t(x):
    return float(np.interp(x, t, S, right=0.0)) if x < TC_T else 0.0


def e(path):
    v = re.findall(r"^!\s+total energy\s+=\s+(-?[\d.]+)", open(path).read(), re.M)
    return float(v[-1])


def done(path):
    return "End of BFGS" in open(path).read()


meas = [(1200, 0.915), (1300, 0.83)]
J_exp = [KB * (Tc + 273.15) / t_of_S(s) for Tc, s in meas]
E = {
    "SFMO": {"ordered": e("sfmo_ordered_species_relax.out"), "unrelaxed": e("sfmo_swap_site_scf.out"),
             "relaxed": e("sfmo_swap_site_relax.out"), "relax_done": done("sfmo_swap_site_relax.out")},
    "SCRO": {"ordered": e("../antisite/ordered_species_relax.out"), "unrelaxed": e("../antisite/swap_site_scf.out"),
             "relaxed": e("../antisite/swap_site_relax3.out"), "relax_done": done("../antisite/swap_site_relax3.out")},
}
out = []
p = out.append
p("# Cr/Ru order-disorder in Sr2CrRuO6, calibrated on Sr2FeMoO6 (calibrate.py). J = dE_swap / 16 (40-atom cell).")
p(f"# J_exp(Sr2FeMoO6) from Shimada 2003: {J_exp[0]:.4f} eV (S = 0.915 at 1200 C), {J_exp[1]:.4f} eV (S = 0.83 at 1300 C)")
for c in ("SFMO", "SCRO"):
    for k in ("unrelaxed", "relaxed"):
        E[c]["dE_" + k] = (E[c][k] - E[c]["ordered"]) * RY
    p(f"# {c}: dE_swap unrelaxed {E[c]['dE_unrelaxed']:.3f} eV, relaxed {E[c]['dE_relaxed']:.3f} eV"
      + ("" if E[c]["relax_done"] else " (relax NOT finished: last BFGS energy, an upper bound)"))
p("basis | J_DFT SFMO | J_DFT SCRO | factor J_exp/J_DFT | J_exp SCRO (eV) | T_od SCRO (C) | S at 1100 / 1200 / 1300 / 1400 C")
for k in ("unrelaxed", "relaxed"):
    jf, jc = E["SFMO"]["dE_" + k] / 16, E["SCRO"]["dE_" + k] / 16
    fac = [j / jf for j in J_exp]
    jx = sorted(jc * f for f in fac)
    tod = [TC_T * j / KB - 273.15 for j in jx]
    s_rows = []
    for Tc in (1100, 1200, 1300, 1400):
        ss = sorted(S_of_t(KB * (Tc + 273.15) / j) for j in jx)
        s_rows.append(f"{ss[0]:.2f}-{ss[1]:.2f}")
    tag = k + ("" if E["SFMO"]["relax_done"] or k == "unrelaxed" else " (SFMO relax unfinished)")
    p(f"{tag} | {jf:.4f} | {jc:.4f} | {min(fac):.2f}-{max(fac):.2f} | {jx[0]:.4f}-{jx[1]:.4f} | "
      f"{tod[0]:.0f}-{tod[1]:.0f} | " + " / ".join(s_rows))
open("calibrate.txt", "w").write("\n".join(out) + "\n")
print("\n".join(out))
