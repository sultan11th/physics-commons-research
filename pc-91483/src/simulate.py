"""Direct simulation of T_n against runs/tail_1000.txt. usage: python3 -I simulate.py RUNS_DIR SEED"""
import sys, math, numpy as np
rng = np.random.default_rng(int(sys.argv[2])); n = 1000; m = 20000; T = np.zeros(m, int)
for s in range(m):
    U = np.sort(rng.random(n)); C = (np.arange(n, 0, -1)*U).max()*(1 + 1e-13); k = n; t = 0
    while k: k = n - int(np.searchsorted(U, C/k, side='right')); t += 1
    T[s] = t
d = {int(l.split()[0]): float(l.split()[1]) for l in open(sys.argv[1] + '/tail_1000.txt')}
for b in (25, 30, 40, 50, 60):
    p = math.exp(d[b]); q = (T > b).mean(); print(b, 'exact %.5f simulated %.5f z %.2f' % (p, q, (q - p)/math.sqrt(p*(1 - p)/m)))
