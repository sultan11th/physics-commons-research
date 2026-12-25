#!/bin/sh
# follow-up runs, started after sweep.sh has finished. At most 30 processes.
PY=python3
# phase independence against block size (single process each, run side by side)
for a in "10 40000" "20 20000" "40 8000" "80 2500"; do set -- $a
 for Om in 0.3 1; do $PY -I out/src/phase_test.py $1 $Om $2 1 > out/runs/phase_n$1_O$Om.txt & done; done
wait
# strong coupling, larger blocks, for the relative variance of p
for Om in 2 3 4; do $PY -I out/src/sim.py out/runs/strong.jsonl 1 60 $Om 700 30 21; $PY -I out/src/sim.py out/runs/strong.jsonl 1 120 $Om 200 30 22; $PY -I out/src/sim.py out/runs/strong.jsonl 1 240 $Om 40 30 23; done
touch runs/tests2.done
