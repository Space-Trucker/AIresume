"""Sr2CrRuO6 10-atom cell with an a-a-a- octahedral tilt (R-3) seeded by rotating the O sublattice about [111].
Usage: python3 make_r3.py calc phi_deg U_Cr,U_Ru k [mag=FiM|FM] [hyb=0|1] [cellfile]"""
import sys, numpy as np
calc, phi, U, k = sys.argv[1], float(sys.argv[2]), tuple(map(float, sys.argv[3].split(","))), int(sys.argv[4])
mag = sys.argv[5] if len(sys.argv) > 5 else "FiM"; hyb = int(sys.argv[6]) if len(sys.argv) > 6 else 0
a, x = 7.8524, 0.25103
cell = 0.5 * a * np.array([[-1, 0, 1], [0, 1, 1], [-1, 1, 0]], float)  # fcc primitive vectors (QE ibrav=2)
n = np.ones(3) / np.sqrt(3); t = np.radians(phi)
K = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
R = np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K
cart = [("Cr", np.zeros(3)), ("Ru", a * np.array([.5, .5, .5])), ("Sr", a * np.array([.25, .25, .25])), ("Sr", a * np.array([.75, .75, .75]))]
for s in (1, -1):
    for e in np.eye(3):
        cart.append(("O", R @ (s * x * a * e)))
if len(sys.argv) > 7:  # restart from a relaxed cell/positions file: CELL (Å, 3 rows) then 10 'El x y z' crystal rows
    L = open(sys.argv[7]).read().split("\n"); cell = np.array([list(map(float, l.split())) for l in L[:3]])
    frac = [(l.split()[0], np.array(list(map(float, l.split()[1:4])))) for l in L[3:13]]
else:
    inv = np.linalg.inv(cell.T); frac = [(el, (inv @ p) % 1.0) for el, p in cart]
sm = f"  starting_magnetization(1) = {-0.6 if mag=='FiM' else 0.6}\n  starting_magnetization(2) = 0.4\n"
hy = "  input_dft = 'hse'\n  nqx1 = 2\n  nqx2 = 2\n  nqx3 = 2\n  ecutfock = 120\n  exxdiv_treatment = 'gygi-baldereschi'\n  x_gamma_extrapolation = .true.\n  nbnd = 50\n" if hyb else "  nbnd = 60\n"
ions = "&IONS\n/\n" if "relax" in calc else ""
cdo = "&CELL\n  cell_dofree = 'all'\n  press_conv_thr = 0.2\n/\n" if calc == "vc-relax" else ""
hub = "" if hyb else f"HUBBARD (ortho-atomic)\nU Cr-3d {U[0]}\nU Ru-4d {U[1]}\n"
print(f"""&CONTROL
  calculation = '{calc}'
  prefix = 'r3'
  outdir = './tmp'
  pseudo_dir = './pp_nc'
  verbosity = 'high'
  tprnfor = .true.
  tstress = {'.false.' if hyb else '.true.'}
  etot_conv_thr = 1e-5
  forc_conv_thr = 1e-4
  nstep = 80
/
&SYSTEM
  ibrav = 0
  nat = 10
  ntyp = 4
  ecutwfc = 90
  ecutrho = 360
  occupations = 'smearing'
  smearing = 'gaussian'
  degauss = 0.005
  nspin = 2
{sm}{hy}/
&ELECTRONS
  conv_thr = 1e-9
  mixing_beta = 0.3
/
{ions}{cdo}ATOMIC_SPECIES
Cr 51.996 Cr-sp.upf
Ru 101.07 Ru-sp.upf
Sr 87.62 Sr-sp.upf
O  15.999 O.upf
CELL_PARAMETERS angstrom
""" + "\n".join(" ".join(f"{v:.8f}" for v in r) for r in cell) + "\nATOMIC_POSITIONS crystal\n" +
"\n".join(f"{el} {p[0]:.8f} {p[1]:.8f} {p[2]:.8f}" for el, p in frac) + f"\nK_POINTS automatic\n{k} {k} {k} 0 0 0\n{hub}")
