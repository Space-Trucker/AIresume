#!/bin/bash
# LaCrO3 photoemission benchmark (Zhang et al. PRB 91, 155129; Sarma et al. PRB 54, 1622): Cr t2g feature ~4.5 eV
# above the main O 2p peak. Steps (restartable; finished steps are skipped):
#   relax: fixed measured cell, internal coordinates, PBE+U 3 eV, k 4 4 3
#   scf on the relaxed geometry: PBE, PBE+U 3, PBE+U 5.11 (the Sr2CrRuO6 linear-response U_Cr), HSE06 (k 2 2 2)
#   each followed by projwfc.x and ../pes/aggregate_pdos.py -> pdos/<label>.csv
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
BIN=/tmp/claude-0/s/913831062499/scratchpad/qe/bin
SCR=/tmp/claude-0/s/913831062499/scratchpad/la_tmp
MPI="mpirun --allow-run-as-root -np 4"
done_() { grep -q "JOB DONE" "$1" 2>/dev/null; }
mkdir -p $SCR pdos
if ! done_ relax.out; then
  python3 gen.py relax cell_start.txt la_rx 4 4 3 relax.in 3.0 && $MPI $BIN/pw.x -nk 4 -in relax.in > relax.out 2>&1 || exit 1
fi
python3 - <<'PY' || exit 1
t = open("relax.out").read()
assert "End of BFGS Geometry Optimization" in t, "relax not converged"
i = t.rfind("ATOMIC_POSITIONS (crystal)")
pos = t[i:].split("\n")[1:21]
cell = [l for l in open("cell_start.txt").read().split("\n")][:4]
open("cell_relaxed.txt", "w").write("\n".join(cell) + "\nATOMIC_POSITIONS crystal\n" + "\n".join(pos) + "\n")
PY
pdos() {  # label prefix outdir pwout
  printf "&projwfc\n  prefix = '%s'\n  outdir = '%s'\n  filpdos = '%s/%s'\n/\n" $2 $3 $3 $2 > proj_$1.in
  $MPI $BIN/projwfc.x -in proj_$1.in > $3/proj_$1.out 2>&1 || return 1
  python3 ../pes/aggregate_pdos.py $1 $3/$2 $4 pdos/$1.csv >> results.log
}
run() {  # label kind k1 k2 k3 U pwflags
  local o=$1.out; done_ $o && return 0
  mkdir -p $SCR/$1
  python3 gen.py $2 cell_relaxed.txt c_$1 $3 $4 $5 $1.in $6 || return 1
  sed -i "s#outdir = '.*'#outdir = '$SCR/$1'#" $1.in
  $MPI $BIN/pw.x $7 -in $1.in > $o 2>&1 || return 1
  { echo "== $1"; python3 ../analyze.py $o; } >> results.log
  pdos $1 c_$1 $SCR/$1 $o
}
run pbe scf 4 4 3 0 "-nk 4" || exit 1
run u3 scf 4 4 3 3.0 "-nk 4" || exit 1
run u51 scf 4 4 3 5.1054 "-nk 4" || exit 1
run hse hse 2 2 2 0 "-nk 1" || exit 1
echo "ALL DONE" >> results.log
