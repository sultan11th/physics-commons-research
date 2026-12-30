#!/bin/sh
# Usage: sh run_second.sh BINARY LOGFILE   (9 processes, about 40 s of processor time). The slices share end points and cover 0<t<=1.
S=$1; O=$2; T=$(mktemp -d)
i=0
for a in "small 0.0625 64" "box 0.0625 0.066 400" "box 0.066 0.07 400" "box 0.07 0.075 400" "box 0.075 0.085 400" "box 0.085 0.1 400" "box 0.1 0.15 400" "box 0.15 0.3 400" "box 0.3 1.0 400"; do
 i=$((i+1)); ( $S $a > $T/$i; echo "  exit code $? of: second $a" >> $T/$i ) &
done
wait; cat $T/* > $O; rm -r $T
n=$(grep -c "exit code 0" $O); if [ "$n" = "$i" ]; then echo "SECOND PROGRAM: PASS ($n of $i slices closed)" >> $O; else echo "SECOND PROGRAM: FAIL" >> $O; exit 1; fi
