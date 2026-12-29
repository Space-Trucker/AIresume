#!/usr/bin/env python3
"""pw.x inputs for P21/n Ca2CrRuO6 (20 atoms; Cr, Cr, Ru, Ru, Ca x4, O x12), ferrimagnetic (Cr down, Ru up).
usage: gen.py kind cell.txt prefix k1 k2 k3 out.in [U_Cr U_Ru]
  kind: vcrelax | scf  (PAW pslibrary, 60/480 Ry, ortho-atomic PBE+U)  |  hse  (PseudoDojo NC, 90/360 Ry, HSE06)"""
import sys
kind, cell, prefix, k1, k2, k3, out = sys.argv[1:8]
U = sys.argv[8:10] if len(sys.argv) > 9 else ("3.0", "1.5")
geo = open(cell).read().strip()
ctrl = {"vcrelax": "vc-relax", "scf": "scf", "hse": "scf"}[kind]
pp = "'/home/user/AIresume/lcm_search/rhombo/pp_nc'" if kind == "hse" else "'/home/user/AIresume/lcm_search/runs/pp/pbe'"
if kind == "hse":
    species = "Cr 51.996 Cr-sp.upf\nRu 101.07 Ru-sp.upf\nCa 40.078 Ca-sp.upf\nO  15.999 O.upf\n"
    sysx = ("  ecutwfc = 90\n  ecutrho = 360\n  input_dft = 'hse'\n  nqx1 = 2\n  nqx2 = 2\n  nqx3 = 1\n  ecutfock = 120\n"
            "  exxdiv_treatment = 'gygi-baldereschi'\n  x_gamma_extrapolation = .true.\n  nbnd = 100\n")
    hub = ""
else:
    species = ("Cr 51.996 Cr.pbe-spn-kjpaw_psl.1.0.0.UPF\nRu 101.07 Ru.pbe-spn-kjpaw_psl.1.0.0.UPF\n"
               "Ca 40.078 Ca.pbe-spn-kjpaw_psl.1.0.0.UPF\nO  15.999 O.pbe-n-kjpaw_psl.0.1.UPF\n")
    sysx = "  ecutwfc = 60\n  ecutrho = 480\n"
    hub = f"HUBBARD (ortho-atomic)\nU Cr-3d {U[0]}\nU Ru-4d {U[1]}\n"
relax = "&IONS\n/\n&CELL\n  cell_dofree = 'all'\n  press_conv_thr = 0.5\n/\n" if kind == "vcrelax" else ""
txt = f"""&CONTROL
  calculation = '{ctrl}'
  prefix = '{prefix}'
  outdir = '/tmp/claude-0/s/913831062499/scratchpad/ca_tmp'
  pseudo_dir = {pp}
  verbosity = 'high'
  tprnfor = .true.
  tstress = .true.
  etot_conv_thr = 1e-5
  forc_conv_thr = 5e-4
  nstep = 80
/
&SYSTEM
  ibrav = 0
  nat = 20
  ntyp = 4
{sysx}  occupations = 'smearing'
  smearing = 'gaussian'
  degauss = 0.005
  nspin = 2
  starting_magnetization(1) = -0.6
  starting_magnetization(2) = 0.4
/
&ELECTRONS
  conv_thr = {'1e-8' if kind == 'vcrelax' else '1e-9'}
  mixing_beta = 0.3
/
{relax}ATOMIC_SPECIES
{species}{geo}
K_POINTS automatic
{k1} {k2} {k3} 0 0 0
{hub}"""
open(out, "w").write(txt)
