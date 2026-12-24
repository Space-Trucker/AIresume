#!/usr/bin/env python3
"""pw.x input for the DFT+U+V runs, built like ../hubbard_lr/gen_gs.py from runs/Ru_FiM_scf.in (cubic PBE+U geometry,
PAW set, ortho-atomic projectors), with the HUBBARD card read from a file (card_it*.txt = hp.x's HUBBARD.dat).
usage: gen_uv.py smear|fixed card k outdir prefix out.in [nbnd tot_mag]
  smear: smearing ground state (as in the Results table); fixed: fixed occupations restarted from the smear run."""
import re, sys
mode, card, k, outdir, prefix, out = sys.argv[1:7]
src = open("/home/user/AIresume/lcm_search/runs/Ru_FiM_scf.in").read()
src = src.replace("prefix = 'Ru_FiM'", f"prefix = '{prefix}'").replace("outdir = './tmp'", f"outdir = '{outdir}'")
src = src.replace("pseudo_dir = './pp/pbe'", "pseudo_dir = '/home/user/AIresume/lcm_search/runs/pp/pbe'")
src = re.sub(r"\n\s*(tprnfor|tstress|etot_conv_thr|forc_conv_thr)\s*=.*", "", src)
src = re.sub(r"K_POINTS automatic\n.*\n", f"K_POINTS automatic\n{k} {k} {k} 0 0 0\n", src)
hub = [l.strip() for l in open(card).read().splitlines() if l.strip() and not l.lstrip().startswith("#")]
assert hub[0].upper().startswith("HUBBARD") and len(hub) > 1 and all(l.split()[0] in ("U", "V") for l in hub[1:]), card
src = src[: src.index("HUBBARD")] + "\n".join(hub) + "\n"
# hp.x needs every Hubbard atom (here Cr, Ru and the six O) before the others: move the two Sr to the end.
# Atom indices are then Cr 1, Ru 2, O 3-8, Sr 9-10 (used by the V lines of the cards).
head, rest = src.split("ATOMIC_POSITIONS alat\n")
pos, tail = rest.split("K_POINTS")
order = {"Cr": 0, "Ru": 1, "O": 2, "Sr": 3}
pos = "".join(sorted(pos.splitlines(True), key=lambda l: order[l.split()[0]]))
# Ru at the equivalent site (-1/2, 1/2, 1/2) a: at (1/2, 1/2, 1/2) a three of its six O neighbours lie outside the
# 3x3x3 block of cells in which pw.x and hp.x look for V partners, so hp.x wrote only three Ru-O lines (iteration 0).
ru_old = "Ru    0.50000000   0.50000000   0.50000000"
assert pos.count(ru_old) == 1
pos = pos.replace(ru_old, "Ru   -0.50000000   0.50000000   0.50000000")
src = head + "ATOMIC_POSITIONS alat\n" + pos + "K_POINTS" + tail
if mode == "smear":
    src = src.replace("conv_thr = 1e-9", "conv_thr = 1e-10")
else:
    nbnd, totmag = sys.argv[7], sys.argv[8]
    src = re.sub(r"\n\s*occupations = 'smearing'\n\s*smearing = 'gaussian'\n\s*degauss = 0.005",
                 f"\n  occupations = 'fixed'\n  nbnd = {nbnd}\n  tot_magnetization = {totmag}", src)
    src = src.replace("conv_thr = 1e-9", "conv_thr = 1e-13\n  startingpot = 'file'\n  startingwfc = 'file'")
assert f"{k} {k} {k} 0 0 0" in src and "occupations" in src
open(out, "w").write(src)
