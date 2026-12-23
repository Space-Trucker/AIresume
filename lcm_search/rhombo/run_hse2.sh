#!/bin/bash
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
for s in r3 cub; do grep -q "JOB DONE" ${s}_hse.out 2>/dev/null || mpirun --allow-run-as-root -np 4 /tmp/claude-0/s/913831062499/scratchpad/qe/bin/pw.x -nbgrp 4 -in ${s}_hse.in > ${s}_hse.out 2>&1; done
