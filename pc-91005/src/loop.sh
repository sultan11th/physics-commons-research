# loop.sh POOL ROUNDS SECS TAG
export OMP_NUM_THREADS=1
in=$1
for r in $(seq 1 $2); do
 for i in $(seq 1 28); do nm=$((10+(i*7)%36)); src=$in; [ $((i%4)) -eq 0 ] && src=runs/$4.isl$i && touch $src; ./evo3 $3 $((r*1000+i)) $nm .3334 runs/$4.w$i $src > runs/$4.x$i & done; wait
 for i in 4 8 12 16 20 24 28; do cp runs/$4.w$i runs/$4.isl$i; done
 cat $in runs/$4.w* | sort -u > runs/$4.all
 python3 -I filt.py runs/$4.all runs/$4.k 60 9 28 > runs/$4.f
 in=runs/$4.best; cp runs/$4.k $in
 echo "$r $(date -u +%H:%M) $(grep '^ok' runs/$4.f | head -2 | cut -c4-24 | tr '\n' ' ') | islands $(for i in 4 8 12 16 20 24 28; do sort -k2,2gr runs/$4.w$i | head -1 | cut -c1-13; done | tr '\n' ' ')"
done
