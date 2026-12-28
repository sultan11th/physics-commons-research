# independent random test of T >= T_*: descent on thrust from random starts, code shares nothing with verify.py
import sys, itertools, numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(int(sys.argv[1])); C = np.array([[1 if i in I else 0 for i in range(6)] for k in (1, 2, 3) for I in itertools.combinations(range(6), k) if k < 3 or 0 in I], float)
def T(p): return 2 * np.linalg.norm(C @ p, axis=1).max() / np.linalg.norm(p, axis=1).sum()
def polish(x):   # minimise z with 4|P_c|^2 <= z^2 and sum of lengths = 1, by SLSQP
    unp = lambda x: np.vstack([x[:15].reshape(5, 3), -x[:15].reshape(5, 3).sum(0)])
    p = unp(x); L = np.linalg.norm(p, axis=1).sum(); y = np.append(x / L, T(p)); K = C[:, :5] - C[:, 5:]
    def con(y): return y[15] ** 2 - 4 * ((C @ unp(y)) ** 2).sum(1)
    def dcon(y): Q = C @ unp(y); return np.hstack([(-8 * K[:, :, None] * Q[:, None, :]).reshape(31, 15), np.full((31, 1), 2 * y[15])])
    def eq(y): return np.linalg.norm(unp(y), axis=1).sum() - 1
    def deq(y): p = unp(y); u = p / (np.linalg.norm(p, axis=1)[:, None] + 1e-15); return np.append((u[:5] - u[5]).ravel(), 0)
    e = np.zeros(16); e[15] = 1
    r = minimize(lambda y: y[15], y, jac=lambda y: e, method="SLSQP", constraints=[dict(type="ineq", fun=con, jac=dcon), dict(type="eq", fun=eq, jac=deq)], options=dict(maxiter=300, ftol=1e-15))
    return T(unp(r.x))
best = []
for t in range(int(sys.argv[2])):
    x = (rng.normal(size=(5, 3)) * rng.uniform(.1, 1, (5, 1))).ravel()
    best.append(polish(x))
best = np.array(best); print("starts %d, smallest thrust %.12f, below T_*: %d, within 1e-9: %d, next value %.9f" % (len(best), best.min(), (best < 0.536346557418112 - 1e-13).sum(), (best < .536346558418).sum(), best[best > .53634656].min()))
