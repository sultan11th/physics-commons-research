"""Evaluate the proposer's submission words with my own exact code (float-free mp check)."""
import json, sys
import mpmath as mp
mp.mp.dps = 150
sys.path.insert(0, sys.argv[3])
import fib
tj = json.load(open(sys.argv[1]))["targets"]
sub = json.load(open(sys.argv[2]))
T = fib.targets()
for n in fib.NAMES:
    m = tj[n]["matrix"]
    V = tuple(mp.mpc(m[i][j][0], m[i][j][1]) for i in range(2) for j in range(2))
    dev = max(abs(V[k] - T[n][k]) for k in range(4))
    w = sub["braids"][n] if isinstance(sub["braids"], dict) else None
    if isinstance(w, dict):
        w = w.get("word", w.get("braid"))
    M, e = fib.eval_word(w)
    print(n, "target dev %.1e" % float(dev), "len", len(w), "reduced", fib.is_reduced(w), "eps %.6e" % float(fib.proj_err(fib.to_su2(M, e), T[n])))
