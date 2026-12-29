#!/bin/bash
# P21/n Ca2CrRuO6: PBE+U (U 3/1.5) vc-relax -> band edges with PBE+U (3/1.5), PBE+U (linear-response U of Sr2CrRuO6,
# 5.11/3.99) and HSE06 at the relaxed geometry. Restartable (finished steps are skipped).
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
BIN=/tmp/claude-0/s/913831062499/scratchpad/qe/bin; MPI="mpirun --allow-run-as-root -np 4"
done_() { grep -q "JOB DONE" $1 2>/dev/null; }
done_ vcrelax.out || { $MPI $BIN/pw.x -nk 4 -in vcrelax.in > vcrelax.out 2>&1 || exit 1; }
grep -q "End final coordinates" vcrelax.out || { echo "vc-relax not converged" >> results.log; exit 1; }
python3 - <<'PY'
t = open("vcrelax.out").read()
b = t[t.rfind("Begin final coordinates"):t.rfind("End final coordinates")]
L = b.splitlines()
i = next(k for k, l in enumerate(L) if l.startswith("CELL_PARAMETERS"))
j = next(k for k, l in enumerate(L) if l.startswith("ATOMIC_POSITIONS"))
assert "angstrom" in L[i] and "crystal" in L[j], (L[i], L[j])
out = ["CELL_PARAMETERS angstrom"] + L[i + 1:i + 4] + ["ATOMIC_POSITIONS crystal"] + [l for l in L[j + 1:] if l.strip()][:20]
open("cell_relaxed.txt", "w").write("\n".join(out) + "\n")
PY
for spec in "scf ca_u3 6 6 4 scf_U3.in 3.0 1.5" "scf ca_lr 6 6 4 scf_LR.in 5.1054 3.9921" "hse ca_hse 2 2 2 hse_k2.in"; do
  set -- $spec; out=${6%.in}.out
  done_ $out && continue
  python3 gen.py $1 cell_relaxed.txt $2 $3 $4 $5 $6 $7 $8 || exit 1
  if [ $1 = hse ]; then $MPI $BIN/pw.x -nk 1 -nbgrp 4 -in $6 > $out 2>&1 || exit 1
  else $MPI $BIN/pw.x -nk 4 -in $6 > $out 2>&1 || exit 1; fi
  python3 ../analyze.py $out >> results.log
done
