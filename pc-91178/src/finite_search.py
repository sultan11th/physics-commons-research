"""Numerical search on real generators: minimise 6(1-Q)/s^2 at finite n over the splits, for random and structured orderings.
Usage: python3 -I finite_search.py SEED R N STARTS PATH_TO_OUT. The two-run ordering also starts from the cell of the upper bound. Prints the best cost found per ordering class. A search, not a proof."""
import sys
import numpy as np
from scipy.optimize import minimize
seed, Rr, n, starts = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
sys.path.insert(0, sys.argv[5])
import verify as V
rng = np.random.default_rng(seed)
i = np.arange(n)
sv = 2 * np.pi / n
def cost(x, r):
    x = x - x.mean() + sv                       # log ratios with sum 2 pi
    kp = r / (1 + np.exp(-x)); km = r - kp
    G = np.zeros((n, n)); G[i, (i + 1) % n] = kp; G[i, i - 1] = km; G[i, i] = -r
    w, V = np.linalg.eig(G)
    k = np.argmax(np.where(np.abs(w.imag) > 1e-12, np.abs(w.imag) / np.maximum(-w.real, 1e-300), 0))
    lam, u = w[k], V[:, k]
    if abs(lam.imag) < 1e-12: return 6 / sv**2, np.zeros(n)
    wl, Vl = np.linalg.eig(G.T); v = Vl[:, np.argmin(abs(wl - lam))]
    dl = v * (u[(i + 1) % n] - u[i - 1]) * kp * km / r / (v @ u)      # d lam / d x_i
    Q = abs(lam.imag) / -lam.real
    dQ = np.sign(lam.imag) * dl.imag / -lam.real + Q * dl.real / -lam.real
    g = -6 / sv**2 * dQ
    return 6 * (1 - Q) / sv**2, g - g.mean()
def best(r, m):
    b = 1e9
    for _ in range(m):
        o = minimize(cost, rng.normal(sv, rng.choice([.05, .3, 1.]) * sv * 3, n), args=(r,), jac=True, method='L-BFGS-B', options=dict(maxiter=400))
        b = min(b, o.fun)
    return b
base = np.r_[np.ones(n // 2), np.full(n // 2, Rr)]
bb = Rr**-.5
B = 4 * (1 + bb**3) / (1 + bb)**3 if Rr <= 4 else 16 * (1 - bb**2) / 9
kp, km = V.lift(*V.run_cell(bb, n // 2), 1)[:2]
o = minimize(cost, np.log(kp / km), args=(base,), jac=True, method='L-BFGS-B', options=dict(maxiter=400))
two = min(best(base, starts), o.fun)
alt = best(np.tile([1., Rr], n // 2), starts)
ran = min(best(rng.permutation(base), 2) for _ in range(starts))
print('R=%g n=%d B=%.5f two runs %.5f alternating %.5f best random ordering %.5f' % (Rr, n, B, two, alt, ran), flush=True)
