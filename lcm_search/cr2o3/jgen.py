#!/usr/bin/env python3
"""Cr2O3 spin configuration (10-atom cell, experimental geometry) for the exchange benchmark against neutron data.
Each Cr gets its own species (Cr1..Cr4) so any collinear pattern can be started.
usage: jgen.py conf prefix k out.in U outdir    conf: 4 letters u/d for the Cr atoms in cell_exp.txt order"""
import sys
conf, prefix, k, out, U, outdir = sys.argv[1:7]
L = open("/home/user/AIresume/lcm_search/cr2o3/cell_exp.txt").read().strip().splitlines()
j = next(i for i, l in enumerate(L) if l.startswith("ATOMIC_POSITIONS"))
atoms, n = [], 0
for l in L[j + 1:]:
    t = l.split()
    if t[0].startswith("Cr"):
        n += 1; t[0] = f"Cr{n}"
    atoms.append(" ".join(t))
pp = "Cr.pbe-spn-kjpaw_psl.1.0.0.UPF"
spec = "".join(f"Cr{i} 51.996 {pp}\n" for i in range(1, 5)) + "O 15.999 O.pbe-n-kjpaw_psl.0.1.UPF\n"
smag = "".join(f"  starting_magnetization({i + 1}) = {0.6 if c == 'u' else -0.6}\n" for i, c in enumerate(conf))
hub = ("HUBBARD (ortho-atomic)\n" + "".join(f"U Cr{i}-3d {float(U):.4f}\n" for i in range(1, 5))) if float(U) > 0 else ""
open(out, "w").write(f"""&CONTROL
  calculation = 'scf'
  prefix = '{prefix}'
  outdir = '{outdir}'
  pseudo_dir = '/home/user/AIresume/lcm_search/runs/pp/pbe'
/
&SYSTEM
  ibrav = 0
  nat = 10
  ntyp = 5
  ecutwfc = 60
  ecutrho = 480
  occupations = 'smearing'
  smearing = 'gaussian'
  degauss = 0.005
  nspin = 2
{smag}/
&ELECTRONS
  conv_thr = 1e-9
  mixing_beta = 0.3
/
ATOMIC_SPECIES
{spec}{chr(10).join(L[:j])}
ATOMIC_POSITIONS crystal
{chr(10).join(atoms)}
K_POINTS automatic
{k} {k} {k} 0 0 0
{hub}""")
