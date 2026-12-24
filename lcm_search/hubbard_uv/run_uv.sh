#!/bin/bash
# Self-consistent DFT+U+V (DFPT linear response, hp.x) for ordered cubic Sr2CrRuO6: on-site U on Cr 3d and Ru 4d,
# intersite V between each of them and its six O 2p neighbours (hp.x example10 recipe; no on-site U on O 2p).
# Geometry, PAW set, ortho-atomic projectors, k = 4 and q = 2x2x2 as in ../hubbard_lr; starts from the U-only result.
# Each iteration: smearing scf -> fixed-occupation scf -> hp.x (perturbs Cr, Ru and O); hp.x's HUBBARD.dat is the next
# card, until on-site U changes by < 0.1 eV and V by < 0.02 eV (at most 4 iterations).
# Finally: k = 8 band edges with the last card, and Loewdin character of the band edges (projwfc.x).
# usage: run_uv.sh   (restartable: finished iterations are re-read, not re-run)
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
BIN=/tmp/claude-0/s/913831062499/scratchpad/qe/bin
SCR=/tmp/claude-0/s/913831062499/scratchpad/uv_tmp
MPI="mpirun --allow-run-as-root -np 4"
CARD=card_it0.txt
for it in 0 1 2 3; do
  OUT=$SCR/it$it; NEXT=card_it$((it+1)).txt
  if ! { grep -q "JOB DONE" hp_it$it.out 2>/dev/null && [ -f $NEXT ]; }; then
    if ! { grep -q "JOB DONE" gs2_it$it.out 2>/dev/null && [ -d $OUT/uv.save ]; }; then
      mkdir -p $OUT
      python3 gen_uv.py smear $CARD 4 $OUT uv gs1_it$it.in || exit 1
      $MPI $BIN/pw.x -nk 4 -in gs1_it$it.in > gs1_it$it.out 2>&1 || exit 1
      NB=$(grep 'number of Kohn-Sham states' gs1_it$it.out | awk '{print $5}')
      TM=$(grep 'total magnetization' gs1_it$it.out | tail -1 | awk '{printf "%d", ($4<0?$4-0.5:$4+0.5)}')
      python3 gen_uv.py fixed $CARD 4 $OUT uv gs2_it$it.in $NB $TM || exit 1
      $MPI $BIN/pw.x -nk 4 -in gs2_it$it.in > gs2_it$it.out 2>&1 || exit 1
    fi
    rm -rf $OUT/HP
    sed "s#@OUT@#$OUT#" hp_template.in > hp_it$it.in
    rm -f uv.Hubbard_parameters.dat HUBBARD.dat
    $MPI $BIN/hp.x -nk 4 -in hp_it$it.in > hp_it$it.out 2>&1 || exit 1
    f=uv.Hubbard_parameters.dat; [ -f $f ] || f=$OUT/uv.Hubbard_parameters.dat
    cp $f hub_it$it.dat || exit 1
    h=HUBBARD.dat; [ -f $h ] || h=$OUT/HUBBARD.dat
    { echo "# hp.x HUBBARD.dat from iteration $it"; grep -v '^#' $h; } > $NEXT || exit 1
    rm -f HUBBARD.dat
    [ $it -gt 0 ] && rm -rf $SCR/it$((it-1))
  fi
  read NCR NRU VCR VRU CONV < <(python3 parse_uv.py cmp $CARD $NEXT) || exit 1
  line="it$it: $(python3 parse_uv.py show $CARD | awk '{printf "in U_Cr %s U_Ru %s V_CrO %s V_RuO %s", $1, $2, $3, $4}') -> out U_Cr $NCR U_Ru $NRU V_CrO $VCR V_RuO $VRU (eV)"
  grep -qF "$line" uv.log 2>/dev/null || echo "$line" >> uv.log
  CARD=$NEXT
  [ "$CONV" = 1 ] && { grep -q converged uv.log || echo "converged" >> uv.log; break; }
done
if ! grep -q "JOB DONE" final_k8.out 2>/dev/null; then
  python3 gen_uv.py smear $CARD 8 $SCR/final uvfin final_k8.in || exit 1
  $MPI $BIN/pw.x -nk 4 -in final_k8.in > final_k8.out 2>&1 || exit 1
  python3 ../analyze.py final_k8.out >> uv.log
  printf "&projwfc\n  prefix = 'uvfin'\n  outdir = '%s'\n  filpdos = '%s/uvfin'\n/\n" $SCR/final $SCR/final > proj_final.in
  $MPI $BIN/projwfc.x -in proj_final.in > $SCR/final/proj.out 2>&1 || exit 1
  python3 ../hubbard_lr/band_character.py $SCR/final/proj.out $(python3 edges4.py final_k8.out) >> uv.log
fi
