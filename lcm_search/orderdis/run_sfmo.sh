#!/bin/bash
# Sr2FeMoO6 antisite energy with the Sr2CrRuO6 settings (../antisite/), for calibrating the order-disorder
# temperature against Shimada et al. (Chem. Mater. 15, 4494, 2003): equilibrium S = 0.915 at 1200 C, 0.83 at 1300 C.
# 1) vc-relax of the ordered cell (cubic); 2) ordered fixed-cell relax at the final lattice;
# 3) unrelaxed scf of the swapped cell for both antisite spin choices; 4) relax the lower one. Restartable.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
PW=/tmp/claude-0/s/913831062499/scratchpad/qe/bin/pw.x
run() { grep -q "JOB DONE" $1.out 2>/dev/null && return 0; mpirun --allow-run-as-root -np 4 $PW -nk 2 -in $1.in > $1.out 2>&1; }
X=0.2525
[ -f sfmo_vc.in ] || python3 make_cell.py sfmo ordered species vc-relax 7.95 $X > sfmo_vc.in
run sfmo_vc || exit 1
A=$(python3 -c "
import re; t=open('sfmo_vc.out').read()
alat=float(re.search(r'celldm\(1\)=\s*([\d.]+)',t).group(1))*0.529177210903
i=t.rfind('CELL_PARAMETERS'); h=t[i:].split('\n'); f=float(re.search(r'alat=\s*([\d.]+)',h[0]).group(1))*0.529177210903
print(f'{f*float(h[1].split()[0]):.5f}')")
echo "relaxed a = $A A" > results.log
for c in "ordered species relax" "swap site scf" "swap species scf"; do set -- $c
  f=sfmo_$1_$2_$3; [ -f $f.in ] || python3 make_cell.py sfmo $1 $2 $3 $A $X > $f.in; run $f || exit 1; done
e() { grep -E "^!" $1.out | tail -1 | awk '{print $5}'; }
best=$(python3 -c "print('site' if float('$(e sfmo_swap_site_scf)') < float('$(e sfmo_swap_species_scf)') else 'species')")
echo "lower-energy antisite spin choice: $best" >> results.log
f=sfmo_swap_${best}_relax; [ -f $f.in ] || python3 make_cell.py sfmo swap $best relax $A $X > $f.in; run $f || exit 1
python3 -c "
eo=float('$(e sfmo_ordered_species_relax)'); es=float('$(e $f)')
print(f'E_ordered {eo} Ry, E_swap {es} Ry, dE = {(es-eo)*13.605693123:.3f} eV per antisite pair (25% of B sites)')" >> results.log
echo DONE >> results.log
