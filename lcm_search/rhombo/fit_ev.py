#!/usr/bin/env python3
"""Fit relaxed HSE06 E(V) points (final energies of fixed-cell relaxations) to a 3rd-order Birch-Murnaghan
equation of state. usage: fit_ev.py out1 out2 ... [--bp B0']  -> prints V0 (bohr^3), E0 (Ry), B0 (GPa)"""
import sys, re, numpy as np
args = [a for a in sys.argv[1:] if not a.startswith('--')]
bp_fixed = float(sys.argv[sys.argv.index('--bp') + 1]) if '--bp' in sys.argv else None
if bp_fixed is not None: args = [a for a in args if a != str(sys.argv[sys.argv.index('--bp') + 1])]
V, E = [], []
for fn in args:
    t = open(fn).read()
    m = re.search(r'Final energy\s*=\s*(-?[\d.]+)', t)
    if not m: continue
    V.append(float(re.search(r'unit-cell volume\s*=\s*([\d.]+)', t).group(1))); E.append(float(m.group(1)))
    print(f'{fn}: V={V[-1]:.2f} bohr^3  E={E[-1]:.8f} Ry')
V, E = np.array(V), np.array(E)
def bm(v, e0, v0, b0, bp):
    x = (v0 / v)**(2 / 3) - 1
    return e0 + 9 * v0 * b0 / 16 * (x**3 * bp + x**2 * (6 - 4 * (v0 / v)**(2 / 3)))
RyB3_GPa = 14710.507848  # 1 Ry/bohr^3 in GPa
p2 = np.polyfit(V, E, 2); v0q = -p2[1] / (2 * p2[0])
print(f'parabola: V0={v0q:.2f} bohr^3  E0={np.polyval(p2, v0q):.8f} Ry  B0={2*p2[0]*v0q*RyB3_GPa:.0f} GPa')
for bp in ([bp_fixed] if bp_fixed else [4.0, 5.0]):
    # for fixed V0 the BM energy is linear in (E0, B0): scan V0, solve the linear least squares, keep the best
    best = None
    for v0 in np.linspace(0.8 * V.min(), 1.2 * V.max(), 40001):
        g = bm(V, 0.0, v0, 1.0, bp)
        A = np.vstack([np.ones_like(V), g]).T
        sol, *_ = np.linalg.lstsq(A, E, rcond=None)
        r = np.sum((A @ sol - E)**2)
        if best is None or r < best[0]: best = (r, sol[0], v0, sol[1])
    _, e0, v0, b0 = best
    a_fcc = (4 * v0)**(1 / 3) * 0.529177210903
    print(f'BM3 (B0\'={bp}): V0={v0:.2f} bohr^3 (a_cubic={a_fcc:.4f} A)  E0={e0:.8f} Ry  B0={b0*RyB3_GPa:.0f} GPa')
