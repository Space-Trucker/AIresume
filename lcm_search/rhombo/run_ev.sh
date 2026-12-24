#!/bin/bash
# HSE06 E(V) scan: fixed-cell relaxations, one input per volume, in the order given; skips finished runs.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
PW=/tmp/claude-0/s/913831062499/scratchpad/qe/bin/pw.x
for inp in "$@"; do
  inp=${inp%.in}
  if [ -f $inp.out ] && grep -q "End of BFGS Geometry Optimization" $inp.out && grep -q "JOB DONE" $inp.out; then continue; fi
  mpirun --allow-run-as-root -np 4 $PW -nbgrp 4 -in $inp.in > $inp.out 2>&1
done
