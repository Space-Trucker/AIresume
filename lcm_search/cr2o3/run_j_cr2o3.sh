#!/bin/bash
# Cr2O3 exchange benchmark: 5 collinear configurations at one U (0 = plain PBE). usage: run_j_cr2o3.sh tag U
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
BIN=/tmp/claude-0/s/913831062499/scratchpad/qe/bin; MPI="mpirun --allow-run-as-root -np 4"
tag=$1; U=$2; SCR=/tmp/claude-0/s/913831062499/scratchpad/cj_$tag; mkdir -p $SCR; args=""
for conf in udud uuuu uudd uddu uuud; do
  f=j_${tag}_$conf
  if ! grep -q "JOB DONE" $f.out 2>/dev/null; then
    python3 jgen.py $conf $f 6 $f.in $U $SCR || exit 1
    $MPI $BIN/pw.x -nk 4 -in $f.in > $f.out 2>&1 || exit 1
    rm -rf $SCR/$f.save $SCR/$f.wfc*
  fi
  args="$args $conf:$f.out"
done
python3 jfit_cr2o3.py $args > j_${tag}_fit.txt
