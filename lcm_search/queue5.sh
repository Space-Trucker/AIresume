#!/bin/bash
# Replaces queue4.sh: LaCrO3 spectra (relax stopped early), then the rest of queue4 unchanged.
cd "$(dirname "$0")"
log() { echo "$(date -u '+%F %T') $*" >> queue.log; }
while pgrep -f "pw.x -nk 4 -in relax.in" >/dev/null; do sleep 15; done
lacro3/run_lacro3_cont.sh > lacro3/run_lacro3.stdout 2>&1
grep -q "ALL DONE" lacro3/results.log 2>/dev/null && log "lacro3 done" || log "lacro3 FAILED"
orderdis/run_sfmo.sh > orderdis/run_sfmo.stdout 2>&1 && log "sfmo antisite done" || log "sfmo antisite FAILED"
cr2o3/run_cr2o3.sh > cr2o3/run_cr2o3.stdout2 2>&1 && log "cr2o3 BC done" || log "cr2o3 BC FAILED"
ULR=$(grep -oP 'lr it\d+: U_in \S+ -> U_out \K\S+' cr2o3/results.log | tail -1)
[ -n "$ULR" ] && { cr2o3/run_j_cr2o3.sh lr $ULR > cr2o3/run_j_lr.stdout 2>&1 && log "cr2o3 J lr ($ULR) done" || log "cr2o3 J lr FAILED"; }
tc_mc/run_j.sh ca_lr ../ca2crruo6/cell_relaxed.txt Ca 5.1054 3.9921 4 4 3 > tc_mc/run_j_ca_lr.stdout 2>&1 && log "ca_lr done" || log "ca_lr FAILED"
tc_mc/run_j.sh sr_lr sr_cell.txt Sr 5.1054 3.9921 4 4 3 > tc_mc/run_j_sr_lr.stdout 2>&1 && log "sr_lr done" || log "sr_lr FAILED"
log "all done"
