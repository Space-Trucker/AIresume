#!/bin/bash
# Resumable HSE06 vc-relax of R-3 and cubic Sr2CrRuO6: each pass restarts from the last cell and positions printed.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
PW=/tmp/claude-0/s/913831062499/scratchpad/qe/bin/pw.x
for s in r3 cub; do
  while true; do
    last=$(ls -1 ${s}_hse_vc*.out 2>/dev/null | sort -V | tail -1)
    if [ -n "$last" ]; then
      grep -q "Final enthalpy" "$last" && grep -q "JOB DONE" "$last" && break
      n=$(( $(ls -1 ${s}_hse_vc*.out | wc -l) + 1 ))
      python3 - "$last" ${s}_hse_vc1.in ${s}_hse_vc$n.in <<'PY'
import sys, re
t = open(sys.argv[1]).read(); s = open(sys.argv[2]).read()
i = t.rfind('CELL_PARAMETERS (angstrom)'); j = t.rfind('ATOMIC_POSITIONS (crystal)')
if i > 0 and j > 0:
    cell = '\n'.join(t[i:].split('\n')[1:4]); pos = '\n'.join(' '.join(l.split()[:4]) for l in t[j:].split('\n')[1:11])
    s = re.sub(r'CELL_PARAMETERS angstrom\n(.*\n){3}', 'CELL_PARAMETERS angstrom\n' + cell + '\n', s)
    a = s.index('ATOMIC_POSITIONS crystal\n') + len('ATOMIC_POSITIONS crystal\n'); b = s.index('K_POINTS')
    s = s[:a] + pos + '\n' + s[b:]
open(sys.argv[3], 'w').write(s)
PY
      inp=${s}_hse_vc$n
    else
      inp=${s}_hse_vc1
    fi
    mpirun --allow-run-as-root -np 4 $PW -nbgrp 4 -in $inp.in > $inp.out 2>&1
  done
done
