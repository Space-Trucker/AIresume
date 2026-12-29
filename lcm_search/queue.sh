#!/bin/bash
# Master compute queue (one 4-core machine): waits for the Ca2CrRuO6 HSE06 run, then
#  1. Cr2O3 stage A (PBE, PBE+U 3 eV, HSE06)          -> photoemission benchmark, fast methods
#  2. Ca2CrRuO6 exchange constants, PBE+U 3/1.5        -> T_C Monte Carlo, calibrated against measured ~195 K
#  3. Sr2CrRuO6 exchange constants, PBE+U 3/1.5        -> T_C prediction
#  4. Cr2O3 stages B, C (linear-response U, U+V)       -> photoemission benchmark, Hubbard camp
#  5. Ca2CrRuO6 and Sr2CrRuO6 exchange with the linear-response U (5.11 / 3.99)
cd "$(dirname "$0")"
while pgrep -f "pw.x -nk 1 -in hse_k2.in" >/dev/null; do sleep 30; done
echo "$(date -u) start" >> queue.log
cr2o3/run_cr2o3.sh A > cr2o3/run_cr2o3.stdout 2>&1 || echo "$(date -u) cr2o3 A failed" >> queue.log
echo "$(date -u) cr2o3 A done" >> queue.log
tc_mc/run_j.sh ca_u3 ../ca2crruo6/cell_relaxed.txt Ca 3.0 1.5 4 4 3 > tc_mc/run_j_ca_u3.stdout 2>&1 || echo "$(date -u) ca_u3 failed" >> queue.log
echo "$(date -u) ca_u3 done" >> queue.log
tc_mc/run_j.sh sr_u3 sr_cell.txt Sr 3.0 1.5 4 4 3 > tc_mc/run_j_sr_u3.stdout 2>&1 || echo "$(date -u) sr_u3 failed" >> queue.log
echo "$(date -u) sr_u3 done" >> queue.log
cr2o3/run_cr2o3.sh > cr2o3/run_cr2o3.stdout2 2>&1 || echo "$(date -u) cr2o3 BC failed" >> queue.log
echo "$(date -u) cr2o3 BC done" >> queue.log
tc_mc/run_j.sh ca_lr ../ca2crruo6/cell_relaxed.txt Ca 5.1054 3.9921 4 4 3 > tc_mc/run_j_ca_lr.stdout 2>&1 || echo "$(date -u) ca_lr failed" >> queue.log
tc_mc/run_j.sh sr_lr sr_cell.txt Sr 5.1054 3.9921 4 4 3 > tc_mc/run_j_sr_lr.stdout 2>&1 || echo "$(date -u) sr_lr failed" >> queue.log
echo "$(date -u) all done" >> queue.log
