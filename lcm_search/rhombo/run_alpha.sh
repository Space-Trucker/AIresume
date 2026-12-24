#!/bin/bash
# Exact-exchange-fraction check at the HSE06-relaxed cubic geometry (V0), k=2, nq=2, Fm-3m setting:
# band edges vs alpha. Runs after the current cubic k=4 single point; then the R-3 k=4 single point.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
PW=/tmp/claude-0/s/913831062499/scratchpad/qe/bin/pw.x
while pgrep -f "pw.x -nbgrp 4 -in cub_tilt05_k4.in" >/dev/null; do sleep 60; done
for f in cub_v0_ax0.15 cub_v0_ax0.20 cub_v0_ax0.10 cub_v0_ax0.30 r3_v0_k4; do
  [ -f $f.out ] && grep -q "JOB DONE" $f.out && continue
  mpirun --allow-run-as-root -np 4 $PW -nbgrp 4 -in $f.in > $f.out 2>&1
done
