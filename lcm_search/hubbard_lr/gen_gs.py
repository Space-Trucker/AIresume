#!/usr/bin/env python3
"""pw.x input for the linear-response U runs, built from runs/Ru_FiM_scf.in (cubic PBE+U geometry, PAW set,
ortho-atomic projectors).
usage: gen_gs.py smear|fixed U_Cr U_Ru k outdir prefix out.in [nbnd tot_mag]
  smear: smearing ground state (as in the Results table); fixed: fixed occupations restarted from the smear run,
  as hp.x example03 does for magnetic insulators."""
import re, sys
mode, ucr, uru, k, outdir, prefix, out = sys.argv[1:8]
src = open("/home/user/AIresume/lcm_search/runs/Ru_FiM_scf.in").read()
src = src.replace("prefix = 'Ru_FiM'", f"prefix = '{prefix}'").replace("outdir = './tmp'", f"outdir = '{outdir}'")
src = src.replace("pseudo_dir = './pp/pbe'", "pseudo_dir = '/home/user/AIresume/lcm_search/runs/pp/pbe'")
src = re.sub(r"\n\s*(tprnfor|tstress|etot_conv_thr|forc_conv_thr)\s*=.*", "", src)
src = re.sub(r"K_POINTS automatic\n.*\n", f"K_POINTS automatic\n{k} {k} {k} 0 0 0\n", src)
src = re.sub(r"U Cr-3d .*", f"U Cr-3d {float(ucr):.4f}", src)
src = re.sub(r"U Ru-4d .*", f"U Ru-4d {float(uru):.4f}", src)
if mode == "smear":
    src = src.replace("conv_thr = 1e-9", "conv_thr = 1e-10")
else:
    nbnd, totmag = sys.argv[8], sys.argv[9]
    src = re.sub(r"\n\s*occupations = 'smearing'\n\s*smearing = 'gaussian'\n\s*degauss = 0.005",
                 f"\n  occupations = 'fixed'\n  nbnd = {nbnd}\n  tot_magnetization = {totmag}", src)
    src = src.replace("conv_thr = 1e-9", "conv_thr = 1e-13\n  startingpot = 'file'\n  startingwfc = 'file'")
assert ("U Cr-3d" in src) and ("U Ru-4d" in src) and (f"{k} {k} {k} 0 0 0" in src)
open(out, "w").write(src)
