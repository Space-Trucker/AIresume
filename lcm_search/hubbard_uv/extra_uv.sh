#!/bin/bash
# Sensitivity of the DFT+U+V band edges (k = 8) to the converged parameters (card_it2.txt):
# U_Ru +/- 0.5 eV, and both V +0.2 eV. Results appended to extra.log.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
BIN=/tmp/claude-0/s/913831062499/scratchpad/qe/bin
SCR=/tmp/claude-0/s/913831062499/scratchpad/uv_tmp
MPI="mpirun --allow-run-as-root -np 4"
mk() {  # name awk-program
  awk "$2" card_it2.txt > card_$1.txt
  [ -f uv_$1.out ] && grep -q "JOB DONE" uv_$1.out && return
  python3 gen_uv.py smear card_$1.txt 8 $SCR/$1 $1 uv_$1.in || exit 1
  $MPI $BIN/pw.x -nk 4 -in uv_$1.in > uv_$1.out 2>&1 || exit 1
  rm -rf $SCR/$1
  python3 ../analyze.py uv_$1.out >> extra.log
}
mk Ru-0.5 '$1=="V" && $2=="Ru-4d" && $3=="Ru-4d" {$6=sprintf("%.4f",$6-0.5)} {print}'
mk Ru+0.5 '$1=="V" && $2=="Ru-4d" && $3=="Ru-4d" {$6=sprintf("%.4f",$6+0.5)} {print}'
mk V+0.2 '$1=="V" && $3=="O-2p" {$6=sprintf("%.4f",$6+0.2)} {print}'
