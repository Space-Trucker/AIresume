#!/bin/bash
# Master compute queue (one 4-core machine): waits for the Ca2CrRuO6 HSE06 run, then
#  1. Cr2O3 stage A (PBE, PBE+U 3 eV, HSE06)                 -> photoemission benchmark, fast methods
#  2. Cr2O3 exchange vs neutron spin waves, PBE and PBE+U 3  -> exchange benchmark
#  3. Ca2CrRuO6 exchange, PBE+U 3/1.5                         -> T_C Monte Carlo vs measured ~195 K
#  4. Sr2CrRuO6 exchange, PBE+U 3/1.5                         -> T_C prediction
#  5. Cr2O3 stages B, C (linear-response U, U+V)              -> photoemission benchmark, Hubbard camp
#  6. Cr2O3 exchange at the linear-response U
#  7. Ca2CrRuO6 and Sr2CrRuO6 exchange at the Sr2CrRuO6 linear-response U (5.11 / 3.99)
cd "$(dirname "$0")"
log() { echo "$(date -u '+%F %T') $*" >> queue.log; }
while pgrep -f "pw.x -nk 1 -in hse_k2.in" >/dev/null; do sleep 30; done
log start
cr2o3/run_cr2o3.sh A > cr2o3/run_cr2o3.stdout 2>&1 && log "cr2o3 A done" || log "cr2o3 A FAILED"
for t in "pbe 0" "u3 3.0"; do set -- $t
  cr2o3/run_j_cr2o3.sh $1 $2 > cr2o3/run_j_$1.stdout 2>&1 && log "cr2o3 J $1 done" || log "cr2o3 J $1 FAILED"; done
tc_mc/run_j.sh ca_u3 ../ca2crruo6/cell_relaxed.txt Ca 3.0 1.5 4 4 3 > tc_mc/run_j_ca_u3.stdout 2>&1 && log "ca_u3 done" || log "ca_u3 FAILED"
tc_mc/run_j.sh sr_u3 sr_cell.txt Sr 3.0 1.5 4 4 3 > tc_mc/run_j_sr_u3.stdout 2>&1 && log "sr_u3 done" || log "sr_u3 FAILED"
cr2o3/run_cr2o3.sh > cr2o3/run_cr2o3.stdout2 2>&1 && log "cr2o3 BC done" || log "cr2o3 BC FAILED"
ULR=$(grep -oP 'lr it\d+: U_in \S+ -> U_out \K\S+' cr2o3/results.log | tail -1)
[ -n "$ULR" ] && { cr2o3/run_j_cr2o3.sh lr $ULR > cr2o3/run_j_lr.stdout 2>&1 && log "cr2o3 J lr ($ULR) done" || log "cr2o3 J lr FAILED"; }
tc_mc/run_j.sh ca_lr ../ca2crruo6/cell_relaxed.txt Ca 5.1054 3.9921 4 4 3 > tc_mc/run_j_ca_lr.stdout 2>&1 && log "ca_lr done" || log "ca_lr FAILED"
tc_mc/run_j.sh sr_lr sr_cell.txt Sr 5.1054 3.9921 4 4 3 > tc_mc/run_j_sr_lr.stdout 2>&1 && log "sr_lr done" || log "sr_lr FAILED"
log "all done"
