#!/bin/bash
# After the symmetry control: HSE06 k=4 single points at the relaxed cubic and R-3 geometries (V0), to test k=2 errors.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
PW=/tmp/claude-0/s/913831062499/scratchpad/qe/bin/pw.x
while pgrep -f chain_ctrl.sh >/dev/null; do sleep 60; done
for f in cub_v0_k4 r3_v0_k4; do
  [ -f $f.out ] && grep -q "JOB DONE" $f.out && continue
  mpirun --allow-run-as-root -np 4 $PW -nbgrp 4 -in $f.in > $f.out 2>&1
done
