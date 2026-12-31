"""Floating-point test of P < L_2 < L_3 < L_4 < U_14 < U_12 < U_10 < U_410 at random and extreme ratios.
usage: python3 random_check.py DIR_OF_VERIFY"""
import sys, random
import numpy as np
sys.path.insert(0, sys.argv[1]); import verify as V
random.seed(7)
rs = [1e-3, 1e-2, .999, 1.0, 50.0, 1e3] + [random.random() for _ in range(12)] + [random.uniform(1, 5) for _ in range(3)]
four, G, _ = V.alm410(); au = {k: V.automaton(k) for k in (10, 12, 14)}
strips = {S: V.strip(S) for S in range(1, 6)}
def C(S, z, r):                       # dense linear solve, independent of the certificate code
    tr, fin, n = strips[S]; off = np.r_[0, np.cumsum(n)]; N = off[-1]; T = np.zeros((N, N)); f = np.zeros(N)
    W = [1, z, r * z, r * z * z]
    for i, (F, To, E) in enumerate(tr):
        for a, b, e in zip(F, To, E): T[off[i] + a, off[(i + 1) % S] + b] += W[e]
        for a in fin[i]: f[off[i] + a] += 1
    if max(abs(np.linalg.eigvals(T))) >= 1: return np.inf
    return np.linalg.solve(np.eye(N) - T, f)[0]
def mass(S, z, r):
    B, A = [1.0], [0.0]
    for s in range(1, S + 1):
        c = C(s, z, r)
        if not np.isfinite(c): return np.inf
        B.append(r * z * c); A.append(B[s] - sum(A[i] * B[s - i] for i in range(1, s)))
    return sum(A)
def L(S, r):
    lo, hi = 0.0, 1.0
    for _ in range(36):
        m = (lo + hi) / 2
        if mass(S, m, r) < 1: lo = m
        else: hi = m
    return 1 / hi
bad = 0
for r in rs:
    P = (1 + r + (1 + 6 * r + r * r)**.5) / 2
    U4 = max(abs(np.linalg.eigvals(sum(G[:, :, v] * float(r)**v for v in range(7)))))**(1 / 6)
    seq = [P, V.root2(r)] + [L(S, r) for S in (3, 4)] + [V.upper_vector(au[k], r)[1] for k in (14, 12, 10)] + [U4]
    ok = all(a < b for a, b in zip(seq, seq[1:])) and abs(L(2, r) - seq[1]) < 1e-6 * seq[1]; bad += not ok
    print('%10.5f ' % r, ' '.join('%.6f' % x for x in seq), ok, flush=True)
print('failures:', bad)
