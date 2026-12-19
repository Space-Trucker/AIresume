#!/bin/bash
# HSE06 check of Sr2CrRuO6 band edges (no +U). Band-group parallelism keeps EXX memory per rank low.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
PW=/tmp/claude-0/s/913831062499/scratchpad/qe/bin/pw.x
mpirun --allow-run-as-root -np 4 $PW -nbgrp 4 -in ${1:-Ru_FiM_hse.in} > $(basename ${1:-Ru_FiM_hse.in} .in).out 2>&1
