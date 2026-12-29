#!/usr/bin/env python3
"""pw.x inputs for AFM Cr2O3 (10 atoms: Cr1 up, Cr2 down x2 each, O x6), experimental geometry.
Benchmark for the Cr3+ t2g depth below the VBM (photoemission is measured for Cr2O3).
usage: gen.py occ prefix k out.in hub [outdir] [nbnd]
  occ: smear | fixed (hp.x recipe: fixed occupations restarted from the smear run, needs nbnd) | hse (NC, HSE06)
  hub: 0 (plain PBE) | a number (ortho-atomic U on Cr 3d) | a HUBBARD card file (U+V)"""
import os, sys
occ, prefix, k, out, hub = sys.argv[1:6]
outdir = sys.argv[6] if len(sys.argv) > 6 else "/tmp/claude-0/s/913831062499/scratchpad/cr2o3_tmp"
geo = open("/home/user/AIresume/lcm_search/cr2o3/cell_exp.txt").read().strip()
if occ == "hse":
    pp = "/home/user/AIresume/lcm_search/rhombo/pp_nc"
    species = "Cr1 51.996 Cr-sp.upf\nCr2 51.996 Cr-sp.upf\nO   15.999 O.upf\n"
    sysx = ("  ecutwfc = 90\n  ecutrho = 360\n  input_dft = 'hse'\n  nqx1 = 2\n  nqx2 = 2\n  nqx3 = 2\n  ecutfock = 120\n"
            "  exxdiv_treatment = 'gygi-baldereschi'\n  x_gamma_extrapolation = .true.\n  nbnd = 56\n")
    card = ""
else:
    pp = "/home/user/AIresume/lcm_search/runs/pp/pbe"
    species = "Cr1 51.996 Cr.pbe-spn-kjpaw_psl.1.0.0.UPF\nCr2 51.996 Cr.pbe-spn-kjpaw_psl.1.0.0.UPF\nO   15.999 O.pbe-n-kjpaw_psl.0.1.UPF\n"
    sysx = "  ecutwfc = 60\n  ecutrho = 480\n"
    if os.path.isfile(hub):
        card = "".join(l for l in open(hub) if not l.startswith("#"))
    elif float(hub) > 0:
        card = f"HUBBARD (ortho-atomic)\nU Cr1-3d {float(hub):.4f}\nU Cr2-3d {float(hub):.4f}\n"
    else:
        card = ""
oc = "  occupations = 'smearing'\n  smearing = 'gaussian'\n  degauss = 0.005\n"
el = "  conv_thr = 1e-10\n  mixing_beta = 0.3\n"
if occ == "fixed":
    oc = f"  occupations = 'fixed'\n  nbnd = {sys.argv[7]}\n  tot_magnetization = 0\n"
    el = "  conv_thr = 1e-13\n  mixing_beta = 0.3\n  startingpot = 'file'\n  startingwfc = 'file'\n"
open(out, "w").write(f"""&CONTROL
  calculation = 'scf'
  prefix = '{prefix}'
  outdir = '{outdir}'
  pseudo_dir = '{pp}'
  verbosity = 'high'
/
&SYSTEM
  ibrav = 0
  nat = 10
  ntyp = 3
{sysx}{oc}  nspin = 2
  starting_magnetization(1) = 0.6
  starting_magnetization(2) = -0.6
/
&ELECTRONS
{el}/
ATOMIC_SPECIES
{species}{geo}
K_POINTS automatic
{k} {k} {k} 0 0 0
{card}""")
