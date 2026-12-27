"""Search for V = L(G1+G2), degrees l, l+1, mean |V|^2 = 1, with |V|^2 as constant as possible (Theorem 3, Step 1).
Minimizes the variance of |V|^2 with L-BFGS from random starts. Best found in a search, evidence only.  Usage: pairs.py L STARTS"""
import sys, os, importlib.util
import numpy as np
from scipy.optimize import minimize
sp = importlib.util.spec_from_file_location("v", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verify.py"))
v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
l0, starts = int(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(l0)
nt = 2 * l0 + 6; nph = 4 * l0 + 10; z, w = np.polynomial.legendre.leggauss(nt); s = np.sqrt(1 - z * z); ph = 2 * np.pi * np.arange(nph) / nph
W = (.5 * w[:, None] / nph * np.ones(nph)).ravel(); P = v.legendre_window(l0, l0 + 1, z); T = []; F = []
for l in (l0, l0 + 1):
    dP = v.d_theta(l, P[l]); n = np.sqrt(l * (l + 1))
    for m in range(-l, l + 1):
        e = np.exp(1j * m * ph); T.append((dP[abs(m)][:, None] * e / n).ravel()); F.append((1j * m * P[l][abs(m)][:, None] / s[:, None] * e / n).ravel())
T = np.array(T).T; F = np.array(F).T; n = T.shape[1]
def fun(x):
    c = x[:n] + 1j * x[n:]; q = np.sum(abs(c) ** 2); a, b = T @ c, F @ c; I = abs(a) ** 2 + abs(b) ** 2
    J = np.sum(W * I * I) / q ** 2                        # = 1 + variance for normalized c
    g = 4 * (T.conj().T @ (W * I * a) + F.conj().T @ (W * I * b)) / q ** 2 - 4 * J * c / q
    return J - 1, np.concatenate([g.real, g.imag])
best = None
for _ in range(starts):
    r = minimize(fun, rng.normal(size=2 * n), jac=True, method="L-BFGS-B", options=dict(maxiter=1500))
    c = r.x[:n] + 1j * r.x[n:]; c /= np.sqrt(np.sum(abs(c) ** 2)); I = abs(T @ c) ** 2 + abs(F @ c) ** 2
    row = (r.fun, np.sum(W * abs(I - 1)), I.min())
    if best is None or row[0] < best[0]: best = row
print(f"l={l0},{l0+1} starts={starts}: smallest variance found {best[0]:.4f}, its L1 distance of |V|^2 from 1: {best[1]:.4f}, its min |V|^2: {best[2]:.4f}", flush=True)
