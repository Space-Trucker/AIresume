#!/usr/bin/env python3
"""pw.x inputs for Pnma LaCrO3 (20 atoms; Cr1 x2 up, Cr2 x2 down, La x4, O x12), G-type AFM.
All runs use PseudoDojo NC pseudopotentials (../rhombo/pp_nc; La-sp regenerated from the PseudoDojo v0.4 input),
100/400 Ry (La-sp low hint 50 Ha), so the plain-PBE, PBE+U and HSE06 band structures share one basis.
usage: gen.py kind cell.txt prefix k1 k2 k3 out.in [U]
  kind: relax (fixed cell, PBE+U) | scf (PBE+U; U = 0 means plain PBE) | hse (HSE06, nq 2 2 1, no U)"""
import sys
kind, cell, prefix, k1, k2, k3, out = sys.argv[1:8]
U = float(sys.argv[8]) if len(sys.argv) > 8 else 3.0
geo = open(cell).read().strip()
ctrl = {"relax": "relax", "scf": "scf", "hse": "scf"}[kind]
sysx = ""
if kind == "hse":
    sysx = ("  input_dft = 'hse'\n  nqx1 = 2\n  nqx2 = 2\n  nqx3 = 1\n  ecutfock = 120\n"
            "  exxdiv_treatment = 'gygi-baldereschi'\n  x_gamma_extrapolation = .true.\n")
hub = f"HUBBARD (ortho-atomic)\nU Cr1-3d {U}\nU Cr2-3d {U}\n" if kind != "hse" and U > 0 else ""
txt = f"""&CONTROL
  calculation = '{ctrl}'
  prefix = '{prefix}'
  outdir = '/tmp/claude-0/s/913831062499/scratchpad/la_tmp'
  pseudo_dir = '/home/user/AIresume/lcm_search/rhombo/pp_nc'
  verbosity = 'high'
  tprnfor = .true.
  etot_conv_thr = 1e-5
  forc_conv_thr = 5e-4
  nstep = 60
/
&SYSTEM
  ibrav = 0
  nat = 20
  ntyp = 4
  ecutwfc = 100
  ecutrho = 400
  nbnd = 120
{sysx}  occupations = 'smearing'
  smearing = 'gaussian'
  degauss = 0.005
  nspin = 2
  starting_magnetization(1) = 0.6
  starting_magnetization(2) = -0.6
/
&ELECTRONS
  conv_thr = {'1e-8' if kind == 'relax' else '1e-9'}
  mixing_beta = 0.3
/
{'&IONS' + chr(10) + '/' + chr(10) if kind == 'relax' else ''}ATOMIC_SPECIES
Cr1 51.996 Cr-sp.upf
Cr2 51.996 Cr-sp.upf
La  138.905 La-sp.upf
O   15.999 O.upf
{geo}
K_POINTS automatic
{k1} {k2} {k3} 0 0 0
{hub}"""
open(out, "w").write(txt)
