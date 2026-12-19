"""40-atom conventional cell of Sr2CrRuO6 (4 Cr + 4 Ru), with an optional nearest-neighbour Cr/Ru antisite pair.
Usage: python3 make_cell.py {ordered|swap} {species|site} [calc] [U_Cr,U_Ru] [k]
  species: spins follow the element (Cr down, Ru up); site: spins follow the sublattice (antisite atoms flip)."""
import sys
BOHR = 0.529177210903
a, x = 7.8524, 0.25103
mode, spin = sys.argv[1], sys.argv[2]
calc = sys.argv[3] if len(sys.argv) > 3 else "scf"
U = tuple(map(float, (sys.argv[4] if len(sys.argv) > 4 else "3,1.5").split(",")))
k = int(sys.argv[5]) if len(sys.argv) > 5 else 3
fcc = [(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)]
add = lambda p, q: tuple((pi + qi) % 1.0 for pi, qi in zip(p, q))
atoms = []
for f in fcc:
    atoms.append(["Cr", f]); atoms.append(["Ru", add(f, (.5, 0, 0))])
for f in fcc:
    atoms.append(["Sr", add(f, (.25, .25, .25))]); atoms.append(["Sr", add(f, (.75, .75, .75))])
for f in fcc:   # O octahedron around each Cr site
    for d in [(x, 0, 0), (-x, 0, 0), (0, x, 0), (0, -x, 0), (0, 0, x), (0, 0, -x)]:
        atoms.append(["O", add(f, d)])
# labels: CrA/RuA on their own sublattice; antisite atoms get the B label
lab = {"Cr": "CrA", "Ru": "RuA", "Sr": "Sr", "O": "O"}
for at in atoms: at.append(lab[at[0]])
if mode == "swap":   # Cr at (0,0,0) <-> Ru at (0.5,0,0)
    atoms[0][0], atoms[1][0] = "Ru", "Cr"
    atoms[0][2] = "RuB"; atoms[1][2] = "CrB"
mag = {"CrA": -0.6, "RuA": 0.4, "Sr": 0, "O": 0}
if spin == "species": mag.update(CrB=-0.6, RuB=0.4)
else:                 mag.update(CrB=+0.6, RuB=-0.4)
labels = [l for l in ["CrA", "RuA", "CrB", "RuB", "Sr", "O"] if any(at[2] == l for at in atoms)]
pp = {"Cr": "Cr-sp.upf", "Ru": "Ru-sp.upf", "Sr": "Sr-sp.upf", "O": "O.upf"}
ms = {"Cr": 51.996, "Ru": 101.07, "Sr": 87.62, "O": 15.999}
el = lambda l: "Cr" if l.startswith("Cr") else "Ru" if l.startswith("Ru") else l
sm = "\n".join(f"  starting_magnetization({i+1}) = {mag[l]}" for i, l in enumerate(labels) if mag[l])
hub = "\n".join(f"U {l}-{'3d' if el(l)=='Cr' else '4d'} {U[0] if el(l)=='Cr' else U[1]}" for l in labels if el(l) in ("Cr", "Ru"))
ions = "&IONS\n/\n" if calc == "relax" else ""
print(f"""&CONTROL
  calculation = '{calc}'
  prefix = 'as_{mode}_{spin}'
  outdir = './tmp'
  pseudo_dir = './pp_nc'
  tprnfor = .true.
  etot_conv_thr = 1e-4
  forc_conv_thr = 1e-3
  nstep = 60
/
&SYSTEM
  ibrav = 1
  celldm(1) = {a/BOHR:.6f}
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
{ions}ATOMIC_SPECIES
""" + "\n".join(f"{l} {ms[el(l)]} {pp[el(l)]}" for l in labels) + """
ATOMIC_POSITIONS crystal
""" + "\n".join(f"{l:4s} {p[0]:.6f} {p[1]:.6f} {p[2]:.6f}" for _, p, l in atoms) + f"""
K_POINTS automatic
{k} {k} {k} 0 0 0
HUBBARD (ortho-atomic)
{hub}
""")
