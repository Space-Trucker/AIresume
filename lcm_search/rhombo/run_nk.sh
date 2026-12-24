#!/bin/bash
# Parallelization control: rerun the cubic (Fm-3m) and cubic+0.5 deg (R-3) HSE06 single points with k-point pools instead of band groups.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
PW=/tmp/claude-0/s/913831062499/scratchpad/qe/bin/pw.x
for f in cub_v0_nk cub_tilt05_nk; do
  [ -f $f.out ] && grep -q "JOB DONE" $f.out && continue
  mpirun --allow-run-as-root -np 4 $PW -nk 2 -in $f.in > $f.out 2>&1
done
