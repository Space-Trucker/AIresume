#!/bin/bash
# Run after chain_v0.sh: R-3-symmetry control on the relaxed cubic structure (0.5 deg tilt), HSE06 scf.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
PW=/tmp/claude-0/s/913831062499/scratchpad/qe/bin/pw.x
while pgrep -f chain_v0.sh >/dev/null || pgrep -f kchk.sh >/dev/null; do sleep 60; done
[ -f cub_tilt05.out ] && grep -q "JOB DONE" cub_tilt05.out || mpirun --allow-run-as-root -np 4 $PW -nbgrp 4 -in cub_tilt05.in > cub_tilt05.out 2>&1
