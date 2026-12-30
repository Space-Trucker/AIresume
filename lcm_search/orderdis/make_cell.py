#!/usr/bin/env python3
"""40-atom conventional cell of a rock-salt-ordered A2B1B2O6 (4 B1 + 4 B2), optionally with one nearest-neighbour
B1/B2 antisite pair (25% of B sites on the wrong sublattice). Generalisation of ../antisite/make_cell.py, same settings
(PseudoDojo NC, 90/360 Ry, ortho-atomic PBE+U, gaussian 0.005 Ry, k = 2), so antisite energies are comparable.
usage: make_cell.py SYS {ordered|swap} {species|site} calc a_A x_O [k] > file.in
  SYS: sfmo (Sr2FeMoO6: Fe up, Mo down; U_Fe 3, U_Mo 1.5) | scoo (Sr2CrOsO6: Cr down, Os up; U_Cr 3, U_Os 1.5)
  species: antisite spins follow the element; site: antisite spins follow the sublattice.
  calc: scf | relax | vc-relax (cubic, cell_dofree = 'ibrav')"""
import sys
BOHR = 0.529177210903
SYS = {"sfmo": dict(A="Sr", B1="Fe", B2="Mo", m1=0.8, m2=-0.3, U1=3.0, U2=1.5, d1="3d", d2="4d"),
       "scoo": dict(A="Sr", B1="Cr", B2="Os", m1=-0.6, m2=0.4, U1=3.0, U2=1.5, d1="3d", d2="5d")}
MASS = {"Fe": 55.845, "Mo": 95.95, "Cr": 51.996, "Os": 190.23, "Sr": 87.62, "O": 15.999}
PP = {"Fe": "Fe-sp.upf", "Mo": "Mo-sp.upf", "Cr": "Cr-sp.upf", "Os": "Os-sp.upf", "Sr": "Sr-sp.upf", "O": "O.upf"}
sysn, mode, spin, calc = sys.argv[1:5]
a, x = float(sys.argv[5]), float(sys.argv[6])
k = int(sys.argv[7]) if len(sys.argv) > 7 else 2
p = SYS[sysn]; B1, B2 = p["B1"], p["B2"]
fcc = [(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)]
add = lambda u, v: tuple((ui + vi) % 1.0 for ui, vi in zip(u, v))
atoms = []
for f in fcc:
    atoms.append([B1, f, B1 + "A"]); atoms.append([B2, add(f, (.5, 0, 0)), B2 + "A"])
for f in fcc:
    atoms.append([p["A"], add(f, (.25, .25, .25)), p["A"]]); atoms.append([p["A"], add(f, (.75, .75, .75)), p["A"]])
for f in fcc:  # O octahedron around each B1 site
    for d in [(x, 0, 0), (-x, 0, 0), (0, x, 0), (0, -x, 0), (0, 0, x), (0, 0, -x)]:
        atoms.append(["O", add(f, d), "O"])
if mode == "swap":  # B1 at (0,0,0) <-> B2 at (0.5,0,0)
    atoms[0][0], atoms[1][0] = B2, B1
    atoms[0][2], atoms[1][2] = B2 + "B", B1 + "B"
mag = {B1 + "A": p["m1"], B2 + "A": p["m2"], p["A"]: 0, "O": 0}
if spin == "species":
    mag.update({B1 + "B": p["m1"], B2 + "B": p["m2"]})
else:
    mag.update({B1 + "B": -p["m1"], B2 + "B": -p["m2"]})
labels = [l for l in [B1 + "A", B2 + "A", B1 + "B", B2 + "B", p["A"], "O"] if any(at[2] == l for at in atoms)]
el = lambda l: B1 if l.startswith(B1) else B2 if l.startswith(B2) else l
sm = "\n".join(f"  starting_magnetization({i + 1}) = {mag[l]}" for i, l in enumerate(labels) if mag[l])
hub = "\n".join(f"U {l}-{p['d1'] if el(l) == B1 else p['d2']} {p['U1'] if el(l) == B1 else p['U2']}"
                for l in labels if el(l) in (B1, B2))
extra = {"relax": "&IONS\n/\n", "vc-relax": "&IONS\n/\n&CELL\n  cell_dofree = 'ibrav'\n  press_conv_thr = 0.5\n/\n"}.get(calc, "")
print(f"""&CONTROL
  calculation = '{calc}'
  prefix = '{sysn}_{mode}_{spin}'
  outdir = './tmp'
  pseudo_dir = './pp_nc'
  tprnfor = .true.
  tstress = .true.
  etot_conv_thr = 1e-4
  forc_conv_thr = 1e-3
  nstep = 60
/
&SYSTEM
  ibrav = 1
  celldm(1) = {a / BOHR:.6f}
  nat = {len(atoms)}
  ntyp = {len(labels)}
  ecutwfc = 90
  ecutrho = 360
  occupations = 'smearing'
  smearing = 'gaussian'
  degauss = 0.005
  nspin = 2
{sm}
/
&ELECTRONS
  conv_thr = 1e-7
  mixing_beta = 0.2
  mixing_mode = 'local-TF'
/
{extra}ATOMIC_SPECIES
""" + "\n".join(f"{l} {MASS[el(l)]} {PP[el(l)]}" for l in labels) + """
ATOMIC_POSITIONS crystal
""" + "\n".join(f"{l:4s} {q[0]:.6f} {q[1]:.6f} {q[2]:.6f}" for _, q, l in atoms) + f"""
K_POINTS automatic
{k} {k} {k} 0 0 0
HUBBARD (ortho-atomic)
{hub}
""")
