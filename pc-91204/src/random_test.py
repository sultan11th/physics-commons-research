"""Independent float tests of the final statement and of the enclosures. Not part of the proof.
Run from out/:  python3 -I src/random_test.py starts SEED   |  jacobian SEED  |  root SEED"""
import sys, os, importlib.util
import numpy as np
LAM = 2 / (3 * 15 ** .5)
C = np.array([.26693926, .34958235, .37270626])
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def checker():
    sp = importlib.util.spec_from_file_location("verify", os.path.join(OUT, "verify.py"))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def rk4(p, n=1000):
    """Residuals and profile for many parameter triples p (3,N), written without using the checker."""
    z0, q, b = p
    y = np.array([z0, 0 * z0, q * z0, 0 * z0, 0 * z0, 0 * z0, 0 * z0])

    def fr(t, z, P):
        lo, hi = np.zeros_like(z), np.ones_like(z)
        P = np.maximum(P, 0)
        a = b * b * t * t + z * z
        for _ in range(45):
            m = .5 * (lo + hi)
            c = 2 * a * m ** 3 - LAM * b * m * m - 2 * P > 0
            hi, lo = np.where(c, m, hi), np.where(c, lo, m)
        return hi

    def F(t, y):
        f = fr(t, y[0], y[2])
        return np.array([y[1], -1 / f, y[3], -f * f * y[0], t * t * f * f, y[0] ** 2 * f * f, f])
    h = 1 / n
    prof = []
    for i in range(n):
        t = i * h
        k1 = F(t, y); prof.append(k1[6])
        k2 = F(t + h / 2, y + h / 2 * k1); k3 = F(t + h / 2, y + h / 2 * k2); k4 = F(t + h, y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return np.array([y[2], b * y[4] - LAM / 2 * y[6], y[5] / b - LAM / 2 * y[6]]), np.array(prof), y


mode, seed = sys.argv[1], int(sys.argv[2])
rng = np.random.default_rng(seed)
if mode == "starts":
    # minimise log(135 A B(d)/D^2) at d = 0.249145 over 200 bins, no order imposed. The minimum should be 0 at f_*.
    from scipy.optimize import minimize
    _, pr, _ = rk4(C[:, None], 2000)
    n, d = 200, .249145
    fs = pr[:, 0].reshape(n, -1).mean(1)
    t = (np.arange(n) + .5) / n
    K = (1 - np.maximum.outer(t, t)) / n

    def fun(x):
        f = np.exp(x)
        z = K @ (1 / f) - d
        A, B, D = np.mean(t * t * f * f), np.mean(f * f * z * z), f.mean()
        g = 2 * t * t * f * f / A / n + (2 * f * f * z * z / n - 2 * (K @ (f * f * z)) / n / f) / B - 2 * f / D / n
        return np.log(135 * A * B / D ** 2), g
    v, r = [], []
    for s in range(60):
        kind = s % 3
        x = [np.log(rng.uniform(.05, 1, n)), np.repeat(np.log(rng.uniform(.05, 1, 10)), n // 10),
             np.log(np.clip(.05 + rng.uniform(0, 1) * t ** rng.uniform(.2, 3), .02, 1))][kind]
        s = minimize(fun, x, jac=True, method="L-BFGS-B", bounds=[(-6, 0)] * n, options=dict(maxiter=5000, maxfun=20000, ftol=1e-15, gtol=1e-9))
        v.append(s.fun); r.append(np.sqrt(np.mean((np.exp(s.x) - fs) ** 2)))
    print("starts, seed %d: 60 random starts, final log ratio in [%.2e, %.2e], L2 distance to f_* at most %.2e" % (seed, min(v), max(v), max(r)))
elif mode == "jacobian":
    v = checker()
    J, _ = v.variational(*v.cube_grid(10), 1024)
    H = v.dominated(J)
    p, q = [C[:, None] + .005 * rng.uniform(-1, 1, (3, 2000)) for _ in range(2)]
    dr = rk4(p)[0] - rk4(q)[0]
    e = np.abs(np.array(v.JINV0) @ dr - (p - q))
    print("jacobian, seed %d: 2000 random pairs in the cube, max of |J0inv dr - dp|/(H|dp|) = %.4f (must be below 1)" % (seed, np.max(e / (H @ np.abs(p - q)))))
else:
    import mpmath as mp
    mp.mp.dps = 50
    v = checker()
    lam = 2 / (3 * mp.sqrt(15))
    assert mp.mpf(float(v.LAM.l)) < lam < mp.mpf(float(v.LAM.h)) and mp.mpf(float(v.PI.l)) < mp.pi < mp.mpf(float(v.PI.h))
    bad = 0; wid = 0; N = 3000
    bl = rng.uniform(.14, 3.1, N); bh = bl + rng.uniform(0, .5, N) * rng.integers(0, 2, N)
    t = rng.integers(0, 64, N) / 64.; w = np.where(rng.integers(0, 2, N) > 0, 1 / 64, 0)
    zl = np.where(rng.uniform(size=N) < .2, 1e-9, 1) * rng.uniform(-.25, 1.05, N); zh = zl + rng.uniform(0, .05, N) * rng.integers(0, 2, N)
    zl[:30] = zh[:30] = 0
    Pl = 10. ** rng.uniform(-18, -.3, N) * rng.integers(0, 2, N); Ph = Pl * (1 + rng.uniform(0, 1, N) * rng.integers(0, 2, N))
    e = v.frange(t, t + w, v.I(zl, zh).sq(), v.I(Pl, Ph), v.I(bl, bh))
    for i in range(N):
        for _ in range(6):
            s, z, P, b = [mp.mpf(a) + (mp.mpf(c) - mp.mpf(a)) * mp.mpf(k) for (a, c), k in zip(
                [(t[i], t[i] + w[i]), (zl[i], zh[i]), (Pl[i], Ph[i]), (bl[i], bh[i])], np.clip(rng.uniform(-.5, 1.5, 4), 0, 1).tolist())]
            a, lb = b * b * s * s + z * z, lam * b
            G = lambda f: 2 * a * f ** 3 - lb * f * f - 2 * P
            if G(mp.mpf(1)) <= 0:
                ok = e.h[i] == 1 and e.l[i] <= 1
            else:                                   # lower end below the root, upper end above it
                ok = G(mp.mpf(e.l[i])) <= 0 and (e.h[i] == 1 or G(mp.mpf(e.h[i])) >= 0)
            bad += not ok
    print("root, seed %d: %d random root enclosures tested at 6 points with 50 digits, %d violations" % (seed, N, bad))
    assert bad == 0
