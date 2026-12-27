"""Independent random test of the statement: for random d, N above the scale and random threshold h, collect equilibria by
Newton iteration from random starts, test the eigenvalues of the full linearization in 2N+3 variables, count the stable ones.
Usage: python3 -I random_test.py SEED CASES"""
import sys, math, numpy as np
from numpy.polynomial import legendre as Lg
rng = np.random.default_rng(int(sys.argv[1])); worst = 0; tot = 0; hist = {}
for case in range(int(sys.argv[2])):
    d = rng.uniform(.06, .13); sc = 1 / (3 * math.pi * d ** 3 * math.log(1 / d) ** 2); N = math.ceil(rng.uniform(1.6, 5) * sc); n = 2 * N
    j = np.arange(n + 1.0); l = 1 + d * d * j * (j + 1); g, wg = Lg.leggauss(n + 6); S = lambda x: 1 - x * x / 2
    full = (2 * j + 1) / 4 * (Lg.legvander(g, n).T @ (wg * S(g)))
    def eq(v, h):
        a, b = v; y = (a - b) / 2 + (a + b) / 2 * g; A = full + (2 * j + 1) / 4 * (Lg.legvander(y, n).T @ ((a + b) / 2 * wg * S(y)))
        t = A / l; V = Lg.legvander(np.array([a, -b]), n); dt = Lg.legval(np.array([a, -b]), Lg.legder(t)); c = (2 * j + 1) / 4
        r = V @ t - h; B = np.diag([dt[0], -dt[1]]) + (V * (c / l)) @ V.T * np.array([S(a), S(b)])
        return r, B, V, dt, c
    # threshold: temperature at a random equal margin, so that equilibria exist
    a0 = rng.uniform(.02, .99); h = eq((a0, a0), 0)[0][0]; found = []
    for st in range(60):
        v = rng.uniform(.005, .995, 2) if st % 2 else np.repeat(rng.uniform(.005, .995), 2) + rng.normal(0, .01, 2)
        for it in range(40):
            if not (0 < v[0] < 1 and 0 < v[1] < 1): break
            r, B, *_ = eq(v, h)
            if abs(r).max() < 1e-13: break
            step = np.linalg.solve(B, -r); v = v + step * min(1, .1 / abs(step).max())
        else: continue
        if 0 < v[0] < 1 and 0 < v[1] < 1 and abs(eq(v, h)[0]).max() < 1e-12 and all(abs(v - q).max() > 1e-7 for q in found): found.append(v)
    ns = 0
    for v in found:
        r, B, V, dt, c = eq(v, h); J = np.zeros((n + 3, n + 3)); J[:n + 1, :n + 1] = -np.diag(l)
        J[:n + 1, n + 1] = c * S(v[0]) * V[0]; J[:n + 1, n + 2] = c * S(v[1]) * V[1]
        J[n + 1, :n + 1] = V[0]; J[n + 2, :n + 1] = V[1]; J[n + 1, n + 1] = dt[0]; J[n + 2, n + 2] = -dt[1]
        e = np.linalg.eigvals(J).real.max(); st = np.linalg.eigvalsh(np.diag([S(v[0]), S(v[1])]) @ B).max() < 0
        assert (e < 0) == st, (e, st); ns += e < 0
    tot += len(found); hist[ns] = hist.get(ns, 0) + 1
print('seed', sys.argv[1], 'cases', sys.argv[2], 'equilibria', tot, 'cases by number of stable equilibria', dict(sorted((int(k), v) for k, v in hist.items())))
