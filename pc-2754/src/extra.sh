#!/bin/sh
# additional block sizes for the extrapolation in 1/n (new seeds), 30 processes, results in runs/extra.jsonl
PY=${PY:-python3}; S=out/src/sim.py; O=out/runs/extra.jsonl
r(){ $PY -I $S $O $1 $2 $3 $4 30 $5; }
for Om in 0.05 0.1 0.2 0.6 1.5 2; do r 1 20 $Om 2500 21; r 1 30 $Om 1500 22; r 1 70 $Om 450 23; r 1 140 $Om 120 24; done
for Om in 3 4 6; do r 1 80 $Om 400 25; r 1 150 $Om 100 26; r 1 300 $Om 25 27; done
r 1 400 6 14 28
for Om in 0.1 0.3 1 2 4; do r 2 18 $Om 900 31; r 2 35 $Om 300 32; r 2 70 $Om 70 33; r 2 140 $Om 14 34; done
for Om in 0.3 1 2 4; do r 3 12 $Om 600 41; r 3 20 $Om 300 42; r 3 40 $Om 60 43; r 3 80 $Om 10 44; done
