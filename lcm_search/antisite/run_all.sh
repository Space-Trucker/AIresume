#!/bin/bash
# Sr2CrRuO6 antisite energy, 40-atom cell, PBE+U (U_Cr=3, U_Ru=1.5), NC PseudoDojo, k=2.
# 1) wait for ordered relax; 2) unrelaxed scf of both spin choices for the swapped cell; 3) relax the lower one.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
PW=/tmp/claude-0/s/913831062499/scratchpad/qe/bin/pw.x
run() { [ -f $1.out ] && grep -q "JOB DONE" $1.out && return; mpirun --allow-run-as-root -np 4 $PW -nk 2 -in $1.in > $1.out 2>&1; }
while pgrep -f "ordered_species_relax.in" > /dev/null; do sleep 30; done
run ordered_species_relax
run swap_site_scf; run swap_species_scf
e() { grep -E "^!" $1.out | tail -1 | awk '{print $5}'; }
best=$(python3 -c "print('site' if float('$(e swap_site_scf)') < float('$(e swap_species_scf)') else 'species')")
echo "lower-energy spin choice: $best"
run swap_${best}_relax
