#!/usr/bin/env python3
"""Deviation of the edge density of X from the exact Gaussian density at the same N, for several N.
Run: python3 -I edge_decay.py VERIFY_PY OUTFILE [WORKERS]. Bins of sqrt(N)(|lambda|-1) from -1.5 to 1.5."""
import os, sys, importlib.util, time
os.environ["OMP_NUM_THREADS"] = "1"; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from multiprocessing import Pool
from scipy.integrate import quad
src = open(sys.argv[1]).read().split("# ================================================================ CLAIM 1")[0]
exec(src)                                          # entry laws and the exact Gaussian density only
E = np.arange(-1.5, 1.51, .5)
def work(a):
    law, N, n, seed = a; rng = np.random.default_rng([seed, N, len(law), ord(law[-1])])
    H = np.array([np.histogram(np.sqrt(N)*(abs(np.linalg.eigvals(sample(law, N, rng)))-1), E)[0] for _ in range(n)])/np.sqrt(N)
    return law, N, n, H.sum(0), (H**2).sum(0)
def exact(N):
    return np.array([quad(lambda x: 2*rho_over_r(N, N*(1+x/np.sqrt(N))**2)*(1+x/np.sqrt(N)), a, a+.5)[0] for a in E[:-1]])
if __name__ == "__main__":
    sizes = {25: 60000, 50: 40000, 100: 24000, 200: 9000, 400: 3000}; W = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    jobs = [(law, N, n//60, s) for law in ["gauss"]+LAWS for N, n in sizes.items() for s in range(60)]
    jobs.sort(key=lambda j: -j[1]**3*j[2]); acc = {}
    with Pool(W) as p:
        for law, N, n, a, b in p.imap_unordered(work, jobs):
            c = acc.setdefault((law, N), [0, 0, 0]); c[0] += n; c[1] = c[1]+a; c[2] = c[2]+b
    with open(sys.argv[2], "w") as f:
        for law in ["gauss"]+LAWS:
            for N in sizes:
                n, a, b = acc[law, N]; m = a/n; se = np.sqrt((b/n-m*m)/n); d = m-exact(N); k = np.argmax(abs(d))
                f.write(f"{law:6s} N={N:4d} n={n:6d} dev={np.round(d,4)} se_max={se.max():.4f} maxdev={abs(d[k]):.4f} sqrt(N)*maxdev={np.sqrt(N)*abs(d[k]):.3f}\n")
