# usage: python3 -I condense_mc.py RUNDIR OUTFILE
# groups the block averages of mc.c into at most 60 consecutive groups per (Q,L) and stores them
import glob, sys, re, json
import numpy as np
D = {}
for f in sorted(glob.glob(sys.argv[1]+'/mc_Q*.txt')):
    Q, L, s = re.search(r'mc_Q([\d.]+)_L(\d+)_s(\d+)', f).groups()
    if int(L) < 1024: continue
    a = np.loadtxt(f, ndmin=2)
    if a.size == 0: continue
    rs = sorted(set(a[:, 0])); n = len(a)//len(rs)
    D.setdefault((Q, int(L)), []).append(a[:n*len(rs)].reshape(n, len(rs), 9))
out = []
for (Q, L), v in sorted(D.items()):
    a = np.concatenate(v); g = np.array_split(a, min(60, len(a)))
    conf = {1024: 20, 2048: 10, 4096: 4}[L]
    out.append({"Q": Q, "L": L, "r": [int(x) for x in a[0, :, 0]], "configurations": len(a)*conf,
                "weights": [len(c) for c in g], "groups": [[[float("%.9g" % x) for x in row[1:]] for row in c.mean(0)] for c in g]})
json.dump(out, open(sys.argv[2], "w")); print([(o["Q"], o["L"], o["configurations"]) for o in out])
