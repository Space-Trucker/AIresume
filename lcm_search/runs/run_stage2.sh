#!/bin/bash
# Stage 2: scf (FiM, FM) + dense nscf on relaxed cells. a in Angstrom, x in units of the relaxed a.
PW=/tmp/claude-0/s/913831062499/scratchpad/qe/bin/pw.x
export OMP_NUM_THREADS=1
run() { mpirun --allow-run-as-root -np 4 $PW -nk 2 -in $1.in > $1.out 2>&1; }
declare -A A=([Os]=7.8829 [Ru]=7.8524); declare -A X=([Os]=0.25076 [Ru]=0.25103)
for B in Os Ru; do
  for M in FiM FM; do
    python3 ../make_inputs.py $B scf $M a_ang=${A[$B]} x=${X[$B]} k=8 > ${B}_${M}_scf.in; run ${B}_${M}_scf
  done
  python3 ../make_inputs.py $B nscf FiM a_ang=${A[$B]} x=${X[$B]} k=12 nbnd=60 > ${B}_FiM_nscf.in; run ${B}_FiM_nscf
done
