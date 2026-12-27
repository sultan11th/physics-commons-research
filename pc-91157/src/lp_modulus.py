# Linearised worst case, independent of the proof. A kernel change h = sum w_k exp(-lam_k t), sum |w_k| <= 1, lam_k >= 2, changes the
# fast part of C by about -sum w_k lam_k^-2 exp(-lam_k t). Require this and its derivative to vanish at 0 and the change to vanish
# at lags 1..m. Maximise sqrt(2X) hhat(X), a lower bound of the L2 norm of h, over X. If the rate is right, value * sqrt(log m + const) is flat.
import numpy as np
from scipy.optimize import linprog
lam = np.unique(np.concatenate([np.linspace(2, 30, 1200), np.geomspace(30, 3000, 300)]))
u = np.exp(-(lam - 2)); res = []
for m in (1, 2, 4, 8, 16, 32, 64):
    T = [np.cos(k * np.arccos(np.clip(2 * u - 1, -1, 1))) / lam**2 for k in range(m + 1)] + [1 / lam]
    A = np.array(T); A /= np.abs(A).max(axis=1, keepdims=True); best = (0, 0)
    for X in np.geomspace(3, 600, 24):
        c = np.sqrt(2 * X) / (X + lam)
        r = linprog(np.concatenate([-c, c]), A_ub=np.ones((1, 2 * lam.size)), b_ub=[1], A_eq=np.hstack([A, -A]), b_eq=np.zeros(m + 2), method='highs')
        if r.status == 0: best = max(best, (-r.fun, X))
    res.append((m, best)); print(f"m = {m:3d}  value {best[0]:.5f} at X = {best[1]:.1f}  1/value^2 = {best[0]**-2:.1f}", flush=True)
