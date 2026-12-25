#!/bin/sh
# full sweep, 30 processes
PY=${PY:-python3}; S=out/src/sim.py; O=out/runs/sweep.jsonl
for Om in 0.05 0.1 0.2 0.3 0.6 1 1.5 2 3 4 6; do
 $PY -I $S $O 1 50 $Om 1500 30 1; $PY -I $S $O 1 100 $Om 700 30 2; $PY -I $S $O 1 200 $Om 150 30 3
done
for Om in 0.1 0.3 1 2 4; do $PY -I $S $O 2 25 $Om 1200 30 4; $PY -I $S $O 2 50 $Om 500 30 5; $PY -I $S $O 2 100 $Om 70 30 6; done
for Om in 0.3 1 2 4; do $PY -I $S $O 3 15 $Om 1200 30 7; $PY -I $S $O 3 30 $Om 300 30 8; $PY -I $S $O 3 60 $Om 60 30 9; done
for Om in 0.3 1; do for n in 5 10 20 40; do $PY -I $S $O 1 $n $Om 8000 30 10; done; $PY -I $S $O 1 80 $Om 2500 30 11; $PY -I $S $O 1 160 $Om 700 30 12; done
touch runs/sweep.done
