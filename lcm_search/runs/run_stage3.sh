#!/bin/bash
# Stage 3: U scan on the B site (scf, k=8) and spin-orbit (noncollinear, k=6) for both compounds.
PW=/tmp/claude-0/s/913831062499/scratchpad/qe/bin/pw.x
export OMP_NUM_THREADS=1
run() { mpirun --allow-run-as-root -np 4 $PW -nk 2 -in $1.in > $1.out 2>&1; }
declare -A A=([Os]=7.8829 [Ru]=7.8524); declare -A X=([Os]=0.25076 [Ru]=0.25103)
for B in Os Ru; do
  for UB in 0.5 3.0; do
    n=${B}_FiM_scf_UB${UB}; python3 ../make_inputs.py $B scf FiM a_ang=${A[$B]} x=${X[$B]} k=8 U=3.0,$UB prefix=$n > $n.in; run $n
  done
done
for B in Os Ru; do
  n=${B}_FiM_soc; python3 ../make_inputs.py $B scf FiM a_ang=${A[$B]} x=${X[$B]} k=6 soc=1 prefix=$n > $n.in; run $n
done
