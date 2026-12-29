#!/usr/bin/env python3
"""pw.x input for one collinear spin configuration of a 20-atom A2CrRuO6 cell (Cr, Cr, Ru, Ru, A x4, O x12).
usage: jgen.py cell.txt A conf prefix k1 k2 k3 out.in U_Cr U_Ru outdir
  conf: 4 letters u/d for Cr1 Cr2 Ru1 Ru2 in cell order (e.g. 'dduu' = ground-state ferrimagnet)
PAW pslibrary 60/480 Ry, ortho-atomic PBE+U, as ../ca2crruo6/gen.py; species split by spin."""
import sys
cell, A, conf, prefix, k1, k2, k3, out, ucr, uru, outdir = sys.argv[1:12]
assert len(conf) == 4 and set(conf) <= set("ud")
L = open(cell).read().strip().splitlines()
j = next(i for i, l in enumerate(L) if l.startswith("ATOMIC_POSITIONS"))
pos = [l.split() for l in L[j + 1:] if l.strip()]
assert [p[0] for p in pos[:4]] == ["Cr", "Cr", "Ru", "Ru"] and len(pos) == 20, [p[0] for p in pos]
lab = []
for n, p in enumerate(pos):
    lab.append(f"{p[0]}{conf[n]}" if n < 4 else p[0])
species = sorted(set(lab[:4]), key=lambda s: ("CrRu".index(s[:2]), s[2]))
mass = {"Cr": 51.996, "Ru": 101.07, "Ca": 40.078, "Sr": 87.62, "O": 15.999}
ppf = {"Cr": "Cr.pbe-spn-kjpaw_psl.1.0.0.UPF", "Ru": "Ru.pbe-spn-kjpaw_psl.1.0.0.UPF",
       "Ca": "Ca.pbe-spn-kjpaw_psl.1.0.0.UPF", "Sr": "Sr.pbe-spn-kjpaw_psl.0.2.3.UPF", "O": "O.pbe-n-kjpaw_psl.0.1.UPF"}
allsp = species + [A, "O"]
spec_txt = "".join(f"{s} {mass[s[:2] if s[:2] in mass else s]} {ppf[s[:2] if s[:2] in ppf else s]}\n" for s in allsp)
smag = "".join(f"  starting_magnetization({i + 1}) = {(0.6 if s[2] == 'u' else -0.6) if s.startswith('Cr') else (0.4 if s[2] == 'u' else -0.4)}\n"
               for i, s in enumerate(species))
hub = "HUBBARD (ortho-atomic)\n" + "".join(f"U {s}-{'3d' if s.startswith('Cr') else '4d'} {float(ucr if s.startswith('Cr') else uru):.4f}\n" for s in species)
atoms = "".join(f"{lab[n]} {p[1]} {p[2]} {p[3]}\n" for n, p in enumerate(pos))
cellp = "\n".join(L[:j]) + "\n"
open(out, "w").write(f"""&CONTROL
  calculation = 'scf'
  prefix = '{prefix}'
  outdir = '{outdir}'
  pseudo_dir = '/home/user/AIresume/lcm_search/runs/pp/pbe'
/
&SYSTEM
  ibrav = 0
  nat = 20
  ntyp = {len(allsp)}
  ecutwfc = 60
  ecutrho = 480
  occupations = 'smearing'
  smearing = 'gaussian'
  degauss = 0.005
  nspin = 2
{smag}/
&ELECTRONS
  conv_thr = 1e-8
  mixing_beta = 0.3
/
ATOMIC_SPECIES
{spec_txt}{cellp}ATOMIC_POSITIONS crystal
{atoms}K_POINTS automatic
{k1} {k2} {k3} 0 0 0
{hub}""")
