#!/bin/bash
# Cr2O3 benchmark of the Cr3+ t2g depth with every method used on Sr2CrRuO6 / Ca2CrRuO6:
#   A: PBE, PBE+U (U = 3), HSE06 (NC, k = 4, nq = 2)          -> band edges + PDOS (projwfc.x)
#   B: self-consistent linear-response U (hp.x, k = 4, q = 2x2x2), then PBE+U_LR at k = 6 -> edges + PDOS
#   C: self-consistent DFT+U+V starting from U_LR, then final k = 6 -> edges + PDOS
# Waits for the Ca2CrRuO6 HSE06 run to free the cores. Restartable: finished steps are skipped.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
BIN=/tmp/claude-0/s/913831062499/scratchpad/qe/bin
SCR=/tmp/claude-0/s/913831062499/scratchpad/cr2o3_tmp
MPI="mpirun --allow-run-as-root -np 4"
while pgrep -f "pw.x -nk 1 -in hse_k2.in" >/dev/null; do sleep 30; done
done_() { grep -q "JOB DONE" "$1" 2>/dev/null; }
pdos() {  # run label prefix outdir pwout
  printf "&projwfc\n  prefix = '%s'\n  outdir = '%s'\n  filpdos = '%s/%s'\n/\n" $2 $3 $3 $2 > proj_$1.in
  $MPI $BIN/projwfc.x -in proj_$1.in > $3/proj_$1.out 2>&1 || return 1
  mkdir -p pdos; python3 ../pes/aggregate_pdos.py $1 $3/$2 $4 pdos/$1.csv >> results.log
}
scf() {  # label occ k hub [nk]
  local o=$1.out; done_ $o && return 0
  mkdir -p $SCR/$1; python3 gen.py $2 c_$1 $3 $1.in $4 $SCR/$1 || return 1
  $MPI $BIN/pw.x ${5:--nk 4} -in $1.in > $o 2>&1 || return 1
  { echo "== $1"; python3 ../analyze.py $o; } >> results.log
  pdos $1 c_$1 $SCR/$1 $o
}
scf pbe smear 6 0 || exit 1
scf u3 smear 6 3.0 || exit 1
scf hse hse 4 0 "-nk 1" || exit 1
[ "$1" = A ] && exit 0
# B: U-only linear response
U=3.0
for it in 0 1 2 3; do
  O=$SCR/lr$it
  if ! done_ hp_lr$it.out; then
    mkdir -p $O
    python3 gen.py smear lr 4 gs1_lr$it.in $U $O && $MPI $BIN/pw.x -nk 4 -in gs1_lr$it.in > gs1_lr$it.out 2>&1 || exit 1
    NB=$(grep 'number of Kohn-Sham states' gs1_lr$it.out | awk '{print $5}')
    python3 gen.py fixed lr 4 gs2_lr$it.in $U $O $NB && $MPI $BIN/pw.x -nk 4 -in gs2_lr$it.in > gs2_lr$it.out 2>&1 || exit 1
    printf "&inputhp\n  prefix = 'lr'\n  outdir = '%s'\n  nq1 = 2, nq2 = 2, nq3 = 2\n  conv_thr_chi = 1.0d-6\n  iverbosity = 2\n/\n" $O > hp_lr$it.in
    rm -f lr.Hubbard_parameters.dat
    $MPI $BIN/hp.x -nk 4 -in hp_lr$it.in > hp_lr$it.out 2>&1 || exit 1
    f=lr.Hubbard_parameters.dat; [ -f $f ] || f=$O/lr.Hubbard_parameters.dat; cp $f hub_lr$it.dat || exit 1
    rm -f HUBBARD.dat; rm -rf $O
  fi
  N=$(python3 parse_hub.py u hub_lr$it.dat) || exit 1
  l="lr it$it: U_in $U -> U_out $N eV"; grep -qF "$l" results.log || echo "$l" >> results.log
  c=$(python3 -c "print(int(abs($N-$U)<0.1))"); U=$N; [ $c = 1 ] && break
done
scf lr smear 6 $U || exit 1
# C: U+V linear response
sed "s/@U@/$U/" card_uv0.txt > card_uv_it0.txt
CARD=card_uv_it0.txt
for it in 0 1 2 3; do
  O=$SCR/uv$it; NEXT=card_uv_it$((it+1)).txt
  if ! { done_ hp_uv$it.out && [ -f $NEXT ]; }; then
    mkdir -p $O
    python3 gen.py smear uv 4 gs1_uv$it.in $CARD $O && $MPI $BIN/pw.x -nk 4 -in gs1_uv$it.in > gs1_uv$it.out 2>&1 || exit 1
    NB=$(grep 'number of Kohn-Sham states' gs1_uv$it.out | awk '{print $5}')
    python3 gen.py fixed uv 4 gs2_uv$it.in $CARD $O $NB && $MPI $BIN/pw.x -nk 4 -in gs2_uv$it.in > gs2_uv$it.out 2>&1 || exit 1
    printf "&inputhp\n  prefix = 'uv'\n  outdir = '%s'\n  nq1 = 2, nq2 = 2, nq3 = 2\n  conv_thr_chi = 1.0d-6\n  num_neigh = 6\n  lmin = 2\n  iverbosity = 2\n/\n" $O > hp_uv$it.in
    rm -f uv.Hubbard_parameters.dat HUBBARD.dat
    $MPI $BIN/hp.x -nk 4 -in hp_uv$it.in > hp_uv$it.out 2>&1 || exit 1
    h=HUBBARD.dat; [ -f $h ] || h=$O/HUBBARD.dat
    { echo "# hp.x HUBBARD.dat from U+V iteration $it"; grep -v '^#' $h; } > $NEXT || exit 1
    rm -f HUBBARD.dat; rm -rf $O
  fi
  read U0 V0 n0 < <(python3 parse_hub.py uv $CARD); read U1 V1 n1 < <(python3 parse_hub.py uv $NEXT)
  l="uv it$it: U $U0 V $V0 -> U $U1 V $V1 ($n1 Cr-O V lines)"; grep -qF "$l" results.log || echo "$l" >> results.log
  CARD=$NEXT
  c=$(python3 -c "print(int(abs($U1-$U0)<0.1 and abs($V1-$V0)<0.02))"); [ $c = 1 ] && break
done
cp $CARD card_uv_final.txt
scf uv smear 6 card_uv_final.txt || exit 1
echo "ALL DONE" >> results.log
