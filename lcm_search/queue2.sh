#!/bin/bash
# Replaces queue.sh from step 2 on, with the LaCrO3 photoemission benchmark inserted before the slow Cr2O3
# linear-response stages. Waits for the Cr2O3 PBE exchange set (started by queue.sh) to finish.
cd "$(dirname "$0")"
log() { echo "$(date -u '+%F %T') $*" >> queue.log; }
while pgrep -f "run_j_cr2o3.sh pbe" >/dev/null; do sleep 30; done
[ -s cr2o3/j_pbe_fit.txt ] && log "cr2o3 J pbe done" || log "cr2o3 J pbe FAILED"
cr2o3/run_j_cr2o3.sh u3 3.0 > cr2o3/run_j_u3.stdout 2>&1 && log "cr2o3 J u3 done" || log "cr2o3 J u3 FAILED"
tc_mc/run_j.sh ca_u3 ../ca2crruo6/cell_relaxed.txt Ca 3.0 1.5 4 4 3 > tc_mc/run_j_ca_u3.stdout 2>&1 && log "ca_u3 done" || log "ca_u3 FAILED"
tc_mc/run_j.sh sr_u3 sr_cell.txt Sr 3.0 1.5 4 4 3 > tc_mc/run_j_sr_u3.stdout 2>&1 && log "sr_u3 done" || log "sr_u3 FAILED"
lacro3/run_lacro3.sh > lacro3/run_lacro3.stdout 2>&1 && log "lacro3 done" || log "lacro3 FAILED"
cr2o3/run_cr2o3.sh > cr2o3/run_cr2o3.stdout2 2>&1 && log "cr2o3 BC done" || log "cr2o3 BC FAILED"
ULR=$(grep -oP 'lr it\d+: U_in \S+ -> U_out \K\S+' cr2o3/results.log | tail -1)
[ -n "$ULR" ] && { cr2o3/run_j_cr2o3.sh lr $ULR > cr2o3/run_j_lr.stdout 2>&1 && log "cr2o3 J lr ($ULR) done" || log "cr2o3 J lr FAILED"; }
tc_mc/run_j.sh ca_lr ../ca2crruo6/cell_relaxed.txt Ca 5.1054 3.9921 4 4 3 > tc_mc/run_j_ca_lr.stdout 2>&1 && log "ca_lr done" || log "ca_lr FAILED"
tc_mc/run_j.sh sr_lr sr_cell.txt Sr 5.1054 3.9921 4 4 3 > tc_mc/run_j_sr_lr.stdout 2>&1 && log "sr_lr done" || log "sr_lr FAILED"
log "all done"
