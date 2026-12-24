#!/bin/sh
# usage: sh hf_batch.sh SEED OUTFILE [PYTHON]   runs all parameter sets for one seed, one line per run
s=$1; o=$2; py=${3:-python3}; h=$(dirname "$0")/hirsch_fye.py; : > "$o"; i=0
for p in "0 3 1" "-0.6 2.5 0.8"; do
 for b in "20 50 6000" "20 80 4000" "20 120 2500" "40 100 5000" "40 160 3000" "40 240 2000"; do
  i=$((i+1)); $py -I "$h" $p $b $((1000*s+i)) >> "$o" || exit 1
 done
done
echo done >> "$o"
