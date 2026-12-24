#!/bin/sh
# usage: sh hf_batch80.sh SEED OUTFILE EPS U DELTA [PYTHON]   beta = 80, three time steps, one line per run
s=$1; o=$2; p="$3 $4 $5"; py=${6:-python3}; h=$(dirname "$0")/hirsch_fye.py; : > "$o"; i=0
for b in "80 200 4000" "80 320 1500" "80 480 800"; do
 i=$((i+1)); $py -I "$h" $p $b $((1000*s+i)) >> "$o" || exit 1
done
echo done >> "$o"
