#!/bin/bash
# Spin-configuration energies for the exchange fit (jfit.py): 7 collinear configurations of the 20-atom cell.
# usage: run_j.sh tag cell A U_Cr U_Ru k1 k2 k3   (restartable)
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
BIN=/tmp/claude-0/s/913831062499/scratchpad/qe/bin; MPI="mpirun --allow-run-as-root -np 4"
tag=$1; cell=$2; A=$3; ucr=$4; uru=$5
SCR=/tmp/claude-0/s/913831062499/scratchpad/j_$tag; mkdir -p $SCR
args=""
for conf in dduu dddd duuu ddud dddu duud dudu; do
  f=${tag}_$conf
  if ! grep -q "JOB DONE" $f.out 2>/dev/null; then
    python3 jgen.py $cell $A $conf $f $6 $7 $8 $f.in $ucr $uru $SCR || exit 1
    $MPI $BIN/pw.x -nk 4 -in $f.in > $f.out 2>&1 || exit 1
    rm -rf $SCR/$f.save $SCR/$f.wfc*
  fi
  args="$args $conf:$f.out"
done
python3 jfit.py $cell $args > ${tag}_fit.txt
