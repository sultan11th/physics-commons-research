"""Cross-check cographs.py spectra against brute-force walk counts in the regular representation."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import cographs as C
from math import factorial

def brute_W(n, E, K):
    perms = list(itertools.permutations(range(n)))
    idx = {p: i for i, p in enumerate(perms)}
    tr = []
    for (u, v) in E:
        u, v = u - 1, v - 1
        # right multiplication by transposition: sigma -> sigma o (u v)
        tgt = []
        for p in perms:
            q = list(p); q[u], q[v] = q[v], q[u]
            tgt.append(idx[tuple(q)])
        tr.append(np.array(tgt))
    vec = np.zeros(len(perms), dtype=object); vec[idx[tuple(range(n))]] = 1
    W = [1]
    for k in range(K):
        new = np.zeros(len(perms), dtype=object)
        for t in tr:
            new += vec[t]
        vec = new
        W.append(vec[0])
    return W

N = 6
C.setup(N)
K1 = C.G(1, 0, np.ones((1, 1), dtype=np.int64), (0,), "K1")
g = C.union(C.complement(C.union(K1, C.complement(C.union(K1, K1)))), C.union(K1, K1))  # some cograph on 6
tests = [g, C.complement(g), C.complement(C.union(C.complement(C.union(K1,K1)), C.union(C.complement(C.union(K1,K1)), K1)))]
for g in tests:
    k = g.k
    V, E = C.edges(g.expr, 1)
    spec = sum(C.dimf(l) * g.s[i].astype(object) for i, l in enumerate(C.PARTS[k]))
    Ws = [sum(int(spec[j]) * (j - g.m) ** p for j in range(len(spec))) // factorial(k) for p in range(9)]
    Wb = brute_W(k, E, 8)
    print(k, len(E), Ws == Wb, Ws[:9])
