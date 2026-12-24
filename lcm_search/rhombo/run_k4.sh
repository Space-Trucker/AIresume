#!/bin/bash
# HSE06 k=4 single points with both structures in the same R-3 (6-op) setting: cubic + 0.5 deg control and relaxed R-3.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
PW=/tmp/claude-0/s/913831062499/scratchpad/qe/bin/pw.x
for f in cub_tilt05_k4 r3_v0_k4; do
  [ -f $f.out ] && grep -q "JOB DONE" $f.out && continue
  mpirun --allow-run-as-root -np 4 $PW -nbgrp 4 -in $f.in > $f.out 2>&1
done
