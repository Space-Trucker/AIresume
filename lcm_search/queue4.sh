#!/bin/bash
# Replaces queue3.sh from the LaCrO3 step on; adds the Sr2FeMoO6 antisite energy (order-disorder calibration).
cd "$(dirname "$0")"
log() { echo "$(date -u '+%F %T') $*" >> queue.log; }
while pgrep -f "run_lacro3.sh" >/dev/null; do sleep 30; done
grep -q "ALL DONE" lacro3/results.log 2>/dev/null && log "lacro3 done" || log "lacro3 FAILED"
orderdis/run_sfmo.sh > orderdis/run_sfmo.stdout 2>&1 && log "sfmo antisite done" || log "sfmo antisite FAILED"
cr2o3/run_cr2o3.sh > cr2o3/run_cr2o3.stdout2 2>&1 && log "cr2o3 BC done" || log "cr2o3 BC FAILED"
ULR=$(grep -oP 'lr it\d+: U_in \S+ -> U_out \K\S+' cr2o3/results.log | tail -1)
[ -n "$ULR" ] && { cr2o3/run_j_cr2o3.sh lr $ULR > cr2o3/run_j_lr.stdout 2>&1 && log "cr2o3 J lr ($ULR) done" || log "cr2o3 J lr FAILED"; }
tc_mc/run_j.sh ca_lr ../ca2crruo6/cell_relaxed.txt Ca 5.1054 3.9921 4 4 3 > tc_mc/run_j_ca_lr.stdout 2>&1 && log "ca_lr done" || log "ca_lr FAILED"
tc_mc/run_j.sh sr_lr sr_cell.txt Sr 5.1054 3.9921 4 4 3 > tc_mc/run_j_sr_lr.stdout 2>&1 && log "sr_lr done" || log "sr_lr FAILED"
log "all done"
