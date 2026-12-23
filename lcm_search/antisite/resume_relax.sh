#!/bin/bash
# Resumable relaxation of the swapped cell: each pass restarts from the last ionic positions in the newest output.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
PW=/tmp/claude-0/s/913831062499/scratchpad/qe/bin/pw.x
while true; do
  last=$(ls -1 swap_site_relax*.out | sort -V | tail -1)
  grep -q "bfgs converged\|End final coordinates" "$last" && { echo "converged in $last"; break; }
  n=$(ls -1 swap_site_relax*.out | wc -l); n=$((n+1)); new=swap_site_relax$n
  python3 - "$last" "$new.in" <<'PY'
import sys
t=open(sys.argv[1]).read(); s=open('swap_site_relax.in').read()
i=t.rfind('ATOMIC_POSITIONS (crystal)')
if i>0:
    blk=t[i:].split('\n')[1:41]
    a=s.index('ATOMIC_POSITIONS crystal')+len('ATOMIC_POSITIONS crystal\n'); b=s.index('K_POINTS')
    s=s[:a]+'\n'.join(blk)+'\n'+s[b:]
s=s.replace("  startingpot = 'file'\n  startingwfc = 'file'\n","")
open(sys.argv[2],'w').write(s)
PY
  mpirun --allow-run-as-root -np 4 $PW -nk 2 -in $new.in > $new.out 2>&1
done
