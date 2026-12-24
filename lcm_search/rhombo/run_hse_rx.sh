#!/bin/bash
# Resumable fixed-cell HSE06 relaxation of R-3 and cubic Sr2CrRuO6 at the HSE zero-pressure volume estimate
# (V = 823.2 bohr^3, interpolated from the R-3 HSE stresses at two volumes). Restarts from the last positions.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
PW=/tmp/claude-0/s/913831062499/scratchpad/qe/bin/pw.x
for s in r3 cub; do
  for try in 1 2 3 4 5 6; do
    last=$(ls -1 ${s}_hse_rx*.out 2>/dev/null | sort -V | tail -1)
    if [ -n "$last" ]; then
      grep -q "End of BFGS Geometry Optimization" "$last" && grep -q "JOB DONE" "$last" && break
      n=$(( $(ls -1 ${s}_hse_rx*.out | wc -l) + 1 ))
      python3 - "$last" ${s}_hse_rx1.in ${s}_hse_rx$n.in <<'PY'
import sys
t = open(sys.argv[1]).read(); s = open(sys.argv[2]).read()
j = t.rfind('ATOMIC_POSITIONS (crystal)')
if j > 0:
    pos = '\n'.join(' '.join(l.split()[:4]) for l in t[j:].split('\n')[1:11])
    a = s.index('ATOMIC_POSITIONS crystal\n') + len('ATOMIC_POSITIONS crystal\n'); b = s.index('K_POINTS')
    s = s[:a] + pos + '\n' + s[b:]
open(sys.argv[3], 'w').write(s)
PY
      inp=${s}_hse_rx$n
    else
      inp=${s}_hse_rx1
    fi
    rm -f tmp/${s}_hserx.bfgs
    mpirun --allow-run-as-root -np 4 $PW -nbgrp 4 -in $inp.in > $inp.out 2>&1
  done
done
