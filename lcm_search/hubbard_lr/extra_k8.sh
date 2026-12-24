#!/bin/bash
# Follow-up PBE+U band-edge runs (k = 8, smearing as in the Results table) at the linear-response U:
#  - the same U at the HSE06-relaxed cubic geometry (a = 7.7882 A, Cr-O = 0.25226 a; rhombo/cub_v0_*.in);
#  - U_Cr +/- 0.5 eV and U_Ru +/- 0.5 eV at the PBE+U geometry (sensitivity of the edge ordering).
# usage: extra_k8.sh U_Cr U_Ru   (U values of final_k8.in); restartable.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
BIN=/tmp/claude-0/s/913831062499/scratchpad/qe/bin
SCR=/tmp/claude-0/s/913831062499/scratchpad/lr_tmp
MPI="mpirun --allow-run-as-root -np 4"
UCR=$1; URU=$2
run() {  # name U_Cr U_Ru [hse]
  [ -f $1.out ] && grep -q "JOB DONE" $1.out && return
  python3 gen_gs.py smear $2 $3 8 $SCR/$1 $1 $1.in
  [ "$4" = hse ] && sed -i -e 's/celldm(1) = 14.838885/celldm(1) = 14.717621/' -e 's/0\.25103000/0.25226125/g' $1.in
  $MPI $BIN/pw.x -nk 4 -in $1.in > $1.out 2>&1
  rm -rf $SCR/$1
  python3 ../analyze.py $1.out >> extra.log
}
run lrU_hsegeom $UCR $URU hse
for d in -0.5 0.5; do
  run lrU_Cr${d} $(python3 -c "print($UCR+$d)") $URU
  run lrU_Ru${d} $UCR $(python3 -c "print($URU+$d)")
done
