#!/bin/bash
# Start extra_k8.sh with the U of final_k8.in once run_lr.sh has finished.
cd "$(dirname "$0")"
while pgrep -f run_lr.sh >/dev/null; do sleep 30; done
grep -q "JOB DONE" final_k8.out 2>/dev/null || exit 1
./extra_k8.sh $(awk '/U Cr-3d/{c=$3} /U Ru-4d/{r=$3} END{print c, r}' final_k8.in)
