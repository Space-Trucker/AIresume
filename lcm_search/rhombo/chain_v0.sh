#!/bin/bash
# After the cubic E(V) scan: fit V0, then relax cubic and R-3 with HSE06 at that common volume.
cd "$(dirname "$0")"
while pgrep -f run_ev.sh >/dev/null; do sleep 60; done
python3 fit_ev.py cub_ev_0.98.out cub_ev_0.99.out cub_ev_1.00.out --bp 4.5 > fit_cub.txt 2>&1
V0=$(grep "^BM3" fit_cub.txt | sed -E 's/.*V0=([0-9.]+).*/\1/')
ok=$(python3 -c "print(int(770 <= float('$V0') <= 815))")
echo "V0=$V0 ok=$ok" >> fit_cub.txt
[ "$ok" = 1 ] || exit 1
python3 gen_ev.py cub_hse_vc1.in cub_ev_v0.in cub_ev_v0 $V0 0.5066
python3 gen_ev.py r3_hse_vc1.in r3_ev_v0.in r3_ev_v0 $V0 - r3_hse_rx1.out
./run_ev.sh cub_ev_v0 r3_ev_v0
