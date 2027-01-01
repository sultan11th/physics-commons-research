"""Independent attack at extreme parameters: matrix exponentials by scipy, separate optimiser, N=2..4.
usage: python3 -I attack.py SEED SECONDS"""
import sys, time, numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize
rng = np.random.default_rng(int(sys.argv[1])); end = time.time() + float(sys.argv[2])
worst = -9.0; n = 0; runs = 0
while time.time() < end:
    v = 10 ** rng.uniform(-1.5, 1.5); eta = [rng.uniform(.01, .99), 1 - 10 ** rng.uniform(-3, 0), 10 ** rng.uniform(-3, 0)][rng.integers(3)]
    eta = min(max(eta, 1e-3), .999); s = (1 - eta * eta) ** .5
    A = np.array([[eta + 1j * v, s], [s, -eta - 1j * v]]); al = max(np.linalg.eigvals(A).real)
    fr = [rng.uniform(.01, .99, 2), 10 ** rng.uniform(-2, 0, 2) * .99, 1 - .99 * 10 ** rng.uniform(-2, 0, 2)][rng.integers(3)]
    p, q = al + (1 - al) * fr
    def val(t):
        t = np.exp(np.clip(t, -14, 4)); U = np.eye(2)
        for a, b in zip(t[::2], t[1::2]): U = expm(b * A).conj().T @ expm(a * A) @ U
        r = max(abs(np.linalg.eigvals(U)))
        return (np.log(r) - p * t[::2].sum() - q * t[1::2].sum()) / (len(t) // 2) if np.isfinite(r) else -9e9
    o = dict(method='Nelder-Mead', options=dict(xatol=1e-8, fatol=1e-13, maxiter=500))
    L = np.linspace(-8, 3, 24); g = [(val(np.array([i, j])), i, j) for i in L for j in L]; g.sort(reverse=True)
    b = max((minimize(lambda t: -val(t), x[1:], **o) for x in g[:2]), key=lambda r: -r.fun); G = -b.fun
    for N in (2, 3, 4):
        r = minimize(lambda t: -val(t), np.tile(b.x, N) + rng.normal(0, rng.choice([.2, 1, 2]), 2 * N), method='BFGS', options=dict(maxiter=25))
        worst = max(worst, (-r.fun - G) / G); runs += 1
    n += 1
print("parameter points %d, starts %d, largest relative excess over the best pair found %.2e" % (n, runs, worst))
