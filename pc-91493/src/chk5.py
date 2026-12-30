"""Floating point cross-checks of section 8: criterion (14) against the Hessian, and three solutions just above the threshold."""
import importlib.util, os, sys
import numpy as np
sp = importlib.util.spec_from_file_location("v", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verify.py"))
v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
def crit(q, s):
    r = lambda i, j: np.linalg.norm(q[i] - q[j])
    x, y, l, d = r(0, 1), r(2, 3), r(1, 2), r(0, 2)
    k2, rho2 = 4*l*l/(x-y)**2 - 1, ((x+y)/(x-y))**2
    return d**-s + s/2*x*y*k2/(d**(s+2) + rho2*l**(s+2))
bad = 0
for M in (2, 10, 300, 7922, 1e5):
    for a in (1, 5, 12, 17, 18.7, 18.76, 18.768, 18.77, 19, 22, 26, 30, 40, 50):
        q, s = v.trapezoid(M, a+2), a+2
        m = np.array([M, M, 1, 1.0])/M
        Q, K = v.hessian_forms(q, m, s)
        ev = np.linalg.eigvalsh(Q/np.sqrt(np.outer(np.repeat(m, 2), np.repeat(m, 2))))
        neg = int((ev < -1e-9*abs(ev).max()).sum()); c = crit(q, s); lam = np.linalg.eigvalsh(v.matrix_G(q, s))[1]
        bad += (neg > 0) != (lam > 1) or (c < 1) != (lam > 1)
        if a in (18.76, 18.768, 30): print("M=%g a=%g  (14) left side %.6f  lambda_max %.6f  negative directions %d" % (M, a, c, lam, neg))
print("disagreements:", bad)
def run(M, a, n, seed):
    rng = np.random.default_rng(seed); s = a+2; m = [1, 1, 1/M, 1/M]; q = v.trapezoid(M, s); sols = []
    for _ in range(n):
        p = q + rng.normal(size=(4, 2))*rng.choice([0.003, 0.03, 0.1]); p = p - p[0]; c, sn = p[1]/np.linalg.norm(p[1]); p = p @ np.array([[c, -sn], [sn, c]])
        u = np.array([p[1, 0], p[2, 0], p[2, 1], p[3, 0], p[3, 1]])
        for _ in range(200):
            f, D = v.field(list(u), m, s, 1.0); h = -np.linalg.solve(np.array(D), np.array(f))
            u = u + h*min(1, 0.02/np.abs(h).max())
            if np.abs(h).max() < 1e-12: break
        else: continue
        z = np.array([[0, 0], [u[0], 0], [u[1], u[2]], [u[3], u[4]]]); A = v.areas(z)
        if min(A[0], -A[1], A[2], -A[3]) > 1e-9 and not any(np.abs(z-o).max() < 1e-6 for o in sols): sols.append(z)
    print("M=%g a=%g: %d solutions, (r13,r24) =" % (M, a, len(sols)), sorted((round(float(np.linalg.norm(z[0]-z[2])), 5), round(float(np.linalg.norm(z[1]-z[3])), 5)) for z in sols))
for a in (12, 18.7, 18.76, 18.77, 18.8, 19, 20): run(7922.0, a, 150, 1)
