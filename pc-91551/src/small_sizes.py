"""Independent small-size test: exact diagonalization of H in the k sector against A_{N,k} (float).
Usage: python3 -I small_sizes.py N k samples seed"""
import sys, itertools, numpy as np
N, k, T, seed = map(int, sys.argv[1:]); rng = np.random.default_rng(seed)
S = np.array(list(itertools.combinations(range(N), k))); M = np.zeros((len(S), N)); M[np.arange(len(S))[:, None], S] = 1
ov = M@M.T; C = (ov == k-1)*(-1j/N); q = []           # one-site exchange when two configurations share k-1 sites
for _ in range(T):
    w = np.sort(rng.random(N)); ev = np.linalg.eigvals(np.diag(M@w - 1j*k/N) + C)
    d = np.sort(np.diff(w)); q.append(-ev.imag.max()/(N/8*(d[:k]**2).sum()))
print(N, k, T, "Gamma/A min, median, max: %.4f %.4f %.4f" % (min(q), np.median(q), max(q)))
