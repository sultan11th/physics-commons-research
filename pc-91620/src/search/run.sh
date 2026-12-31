# usage: run.sh DIR LIST TL CAP NODES MX MT rings...
D=$1;L=$2;TL=$3;CAP=$4;ND=$5;MX=$6;MT=$7;shift 7;mkdir -p runs/$D
export PARS='[[2,0.3,0.1,0.03,0.05,4,0.1,0,0.1],[2,0.3,0.02,0.01,0.05,4,0.1,0,0.1]]' OPT="${OPT:-[[4,0],[2,0],[3,0],[1,0],[2,1],[3,1]]}" MX MT OMP_NUM_THREADS=1
for r in "$@"; do setsid nohup python3 code/search5.py code $r $ND "runs/$D/$r.txt" @$L $TL $CAP > "runs/$D/log$r" 2>&1 & done
