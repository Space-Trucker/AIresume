#!/bin/bash
# Self-consistent linear-response Hubbard U (DFPT, hp.x) for ordered cubic Sr2CrRuO6.
# Cubic PBE+U geometry and PAW set of the Results table (runs/Ru_FiM_scf.in), ortho-atomic projectors, k = 4, q = 2x2x2.
# Each iteration: smearing scf -> fixed-occupation scf (hp.x example03 recipe) -> hp.x; then U_in = U_out,
# until both change by < 0.1 eV (at most 4 iterations). Finally: PBE+U at k = 8 with the last U_out, band edges.
# usage: run_lr.sh [U_Cr_start U_Ru_start]   (restartable: finished iterations are re-read, not re-run)
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
BIN=/tmp/claude-0/s/913831062499/scratchpad/qe/bin
SCR=/tmp/claude-0/s/913831062499/scratchpad/lr_tmp
MPI="mpirun --allow-run-as-root -np 4"
UCR=${1:-3.0}; URU=${2:-1.5}
for it in 0 1 2 3; do
  OUT=$SCR/it$it
  if ! grep -q "JOB DONE" hp_it$it.out 2>/dev/null; then
    if ! { grep -q "JOB DONE" gs2_it$it.out 2>/dev/null && [ -d $OUT/lr.save ]; }; then
      mkdir -p $OUT
      python3 gen_gs.py smear $UCR $URU 4 $OUT lr gs1_it$it.in
      $MPI $BIN/pw.x -nk 4 -in gs1_it$it.in > gs1_it$it.out 2>&1 || exit 1
      NB=$(grep 'number of Kohn-Sham states' gs1_it$it.out | awk '{print $5}')
      TM=$(grep 'total magnetization' gs1_it$it.out | tail -1 | awk '{printf "%d", ($4<0?$4-0.5:$4+0.5)}')
      python3 gen_gs.py fixed $UCR $URU 4 $OUT lr gs2_it$it.in $NB $TM
      $MPI $BIN/pw.x -nk 4 -in gs2_it$it.in > gs2_it$it.out 2>&1 || exit 1
    fi
    rm -rf $OUT/HP
    sed "s#@OUT@#$OUT#" hp_template.in > hp_it$it.in
    rm -f lr.Hubbard_parameters.dat
    $MPI $BIN/hp.x -nk 4 -in hp_it$it.in > hp_it$it.out 2>&1 || exit 1
    f=lr.Hubbard_parameters.dat; [ -f $f ] || f=$OUT/lr.Hubbard_parameters.dat
    cp $f hub_it$it.dat || exit 1
    [ -f HUBBARD.dat ] && mv HUBBARD.dat HUBBARD_it$it.dat
    [ $it -gt 0 ] && rm -rf $SCR/it$((it-1))
  fi
  read NCR NRU < <(python3 parse_u.py hub_it$it.dat) || exit 1
  line="it$it: U_in Cr $UCR Ru $URU -> U_out Cr $NCR Ru $NRU (eV)"
  grep -qF "$line" lr.log 2>/dev/null || echo "$line" >> lr.log
  conv=$(python3 -c "print(int(abs($NCR-$UCR)<0.1 and abs($NRU-$URU)<0.1))")
  UCR=$NCR; URU=$NRU
  [ "$conv" = 1 ] && { grep -q converged lr.log || echo "converged" >> lr.log; break; }
done
if ! grep -q "JOB DONE" final_k8.out 2>/dev/null; then
  python3 gen_gs.py smear $UCR $URU 8 $SCR/final lrfin final_k8.in
  $MPI $BIN/pw.x -nk 4 -in final_k8.in > final_k8.out 2>&1 || exit 1
  python3 ../analyze.py final_k8.out >> lr.log
fi
