# refine the critical event with Newton (150 digits) and choose the weights of the local theorem; writes ../event.json
import sys, json, numpy as np
sys.path.insert(0, sys.argv[1]); import verify as V
from mpmath import mp, mpf, matrix, lu_solve
from fractions import Fraction as Fr
from scipy.optimize import minimize
mp.dps = 170
b = np.loadtxt(sys.argv[2])   # six canonical momenta, double precision
S = np.array(V.SIGNS) / 2.; b = b / np.linalg.norm(S @ b, axis=1).max(); P = S @ b
act = [int(c) for c in np.nonzero((P**2).sum(1) > 1 - 1e-5)[0]]
l = np.linalg.norm(b, axis=1); u = b / l[:, None]
A = np.array([[float(V.coef(c, a)) * P[c][k] for c in act] for a, (i, k) in enumerate(V.GAUGE)])
g = np.array([u[i][k] - u[5][k] for i, k in V.GAUGE]); lam = np.linalg.lstsq(A, g, rcond=None)[0]
y = matrix([mpf(b[i][k]) for i, k in V.GAUGE] + [mpf(v) for v in lam])
for it in range(9):
    F, J = V.system(list(y), act, mp.sqrt, mpf(0), lambda f: mpf(f.numerator) / f.denominator)
    d = lu_solve(matrix(J), -matrix(F)); y += d; print(it, mp.nstr(mp.norm(d, mp.inf), 5))
p = V.rows(list(y)[:12], mpf(0)); T = 2 / sum(mp.sqrt(V.dotp(q, q)) for q in p); print(mp.nstr(T, 60))
# local theorem weights
pf = np.array([[float(v) for v in q] for q in p]); lam = np.array([float(v) for v in y[12:]]); l = np.linalg.norm(pf, axis=1); u = pf / l[:, None]; P = S @ pf
Z = np.zeros((18, 12))
for n, (i, k) in enumerate(V.GAUGE): Z[3*i+k, n] = 1; Z[15+k, n] = -1
E = [Z[3*i:3*i+3] for i in range(6)]; D = [sum(S[c][i] * E[i] for i in range(6)) for c in act]
r = float(V.R_LOC); sig = l.sum() * (1 - np.cos(r)) / np.cos(r)
Fi = np.linalg.inv(sum(a * d.T @ d for a, d in zip(lam, D)))
rho = [np.ceil(1e4 * 1.001 * np.sqrt(2 * sig * np.linalg.eigvalsh(e @ Fi @ e.T)[-1])) / 1e4 for e in E]
N = sum(e.T @ (np.eye(3) - np.outer(w, w)) @ e / (2 * (q - s)) for e, w, q, s in zip(E, u, l, rho))
def f(z):
    th = 1 / (1 + np.exp(-z)); M = -N
    for a, d, t, c in zip(lam, D, th, act): h = P[c] @ d; M = M + a * (1 - t) / 2 * d.T @ d + t * a * a / sig * np.outer(h, h)
    return -np.linalg.eigvalsh(M)[0]
best = min((minimize(f, np.full(10, s), method='Powell', options=dict(maxiter=60)) for s in (-3., -2., -1.)), key=lambda q: q.fun)
th = [str(round(float(t), 3)) for t in 1 / (1 + np.exp(-best.x))]; print('rho', rho, 'min eig', -best.fun, 'theta', th)
json.dump(dict(comment="canonical frame p1=(0,0,x0), p2=(x1,0,x2), p3..p5 free, p6=-sum; cut c uses signs s1=+1, s(k+2)=+1 if bit k of c else -1",
  active_cuts=act, x=[mp.nstr(v, 130) for v in list(y)[:12]], lam_note="multipliers in the order of active_cuts", **{"lambda": [mp.nstr(v, 130) for v in list(y)[12:]]}, rho=[repr(float(s)) for s in rho], theta=th), open(sys.argv[3], 'w'), indent=1)
