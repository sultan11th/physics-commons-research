#!/usr/bin/env python3
"""Checks for the lifetime constant of the parabolic magnetic bottle.

Run from this folder: python3 -I verify.py   (numpy, sympy, mpmath, one core, a few minutes)

Every CLAIM line says what the program itself tests. The asymptotic theorems rest on proof.md. The program checks
the exact identities symbolically, the explicit inequalities of the lemmas at many random points, and the constants
against a linear integral equation, random walks and simulations of the bottle. ILLUSTRATION lines are not tests.
"""
import math, os, sys, time
import numpy as np
import sympy as sp
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
EG = 0.57721566490153286
Z2 = math.pi ** 2 / 6
RESULTS = {}
T0 = time.time()


def H(m):
    q = math.log(m)
    return 2 * q - math.log(q) + 2 * EG


def claim(n, ok, text):
    RESULTS[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'} - {text}  [{time.time() - T0:.0f} s]", flush=True)


def info(s):
    print("   " + s, flush=True)


# ---------------------------------------------------------------- claim 1: exact identities
def claim1():
    X, u, y, h = sp.symbols('X mu y h')
    B = 1 + X ** 2
    rel = sp.Poly(y ** 2 * B - 1 + u ** 2, y)          # y^2 B = 1 - mu^2
    k0, k1, k2 = sp.symbols('k0 k1 k2')                # k(y), k'(y), k''(y)

    def dmu(f):   # total derivative in mu at fixed x, with y_mu = -mu/(B y) and the chain rule for k
        dy = sp.diff(f, y) + sp.diff(f, k0) * k1 + sp.diff(f, k1) * k2
        return sp.diff(f, u) - u / (B * y) * dy

    def dX(f):    # y_X = -X y / B
        dy = sp.diff(f, y) + sp.diff(f, k0) * k1 + sp.diff(f, k1) * k2
        return sp.diff(f, X) - X * y / B * dy

    def zero(f):  # exact zero test: reduce the numerator modulo the relation (y^2 = (1-mu^2)/B)
        num = sp.numer(sp.together(f))
        return sp.simplify(sp.rem(sp.Poly(num, y), rel, domain=sp.QQ.frac_field(X, u, h, k0, k1, k2)).as_expr()) == 0

    D = lambda f: (u * dX(f) - (1 - u ** 2) * X / B * dmu(f)) / h
    S1 = lambda fu: (1 - u ** 2) / 2 * dmu(fu) - u * fu   # S f given the first derivative fu = f_mu

    Q = X * u / (1 + y * B)
    at = lambda d: sp.together(d(Q) / (1 + Q ** 2))      # derivative of arctan Q
    Thmu, DTh = -h * at(dmu), -h * at(D)
    STh = S1(Thmu)
    tests = {
        "D y = 0": D(y),
        "1+Q^2": 1 + Q ** 2 - B * (1 + y) ** 2 / (1 + y * B) ** 2,
        "D Theta = y - 1/B": DTh - (y - 1 / B),
        "Theta_mu": Thmu + h * X / (y * B * (1 + y)),
        "S Theta": STh - h * X * u / (2 * B * y * (1 + y) ** 2),
        "L(2 log y) = -1": S1(2 * dmu(y) / y) + 1,
        "L(1/y) = 1/(2By^3)": D(1 / y) + S1(dmu(1 / y)) - 1 / (2 * B * y ** 3),
        "L g(y)": S1(dmu(k0)) - ((1 / B - y ** 2) * k2 / 2 + (1 / (2 * B * y) - y) * k1),
        "cross term of L(Theta k)": k0 * STh + (1 - u ** 2) * Thmu * dmu(k0)
        - h * X * u / B * (k0 / (2 * y * (1 + y) ** 2) + k1 / (1 + y)),
    }
    M = u ** 2 + X ** 2
    psimu = -X / M
    tests["D psi = 1/(hB)"] = (u * D(X) - X * D(u)) / M - 1 / (h * B)
    tests["S psi"] = S1(psimu) - u * X / (B * (1 - y ** 2) ** 2)
    tests["psi bracket"] = (1 - u ** 2) * psimu ** 2 - y ** 2 * X ** 2 / (B * (1 - y ** 2) ** 2)
    # Lemma 1: u = v_perp/sqrt(B) = y (cos a, sin a). Generator with the azimuthal part (1/(2(1-mu^2))) d_a^2.
    tests["drift of u is -u"] = D(y) + S1(dmu(y)) - y / (2 * (1 - u ** 2)) + y
    tests["radial bracket of u"] = (1 - u ** 2) * dmu(y) ** 2 - (1 / B - y ** 2)
    tests["tangential bracket of u"] = y ** 2 / (1 - u ** 2) - 1 / B
    bad = [n for n, e in tests.items() if not zero(e)]
    # negative controls: altered identities must not reduce to zero
    neg = {"wrong S Theta": STh - h * X * u / (2 * B * y * (1 + y)), "wrong D Theta": DTh - (y - 1 / B ** 2),
           "wrong L(1/y)": S1(dmu(1 / y)) - 1 / (B * y ** 3)}
    passed_wrong = [n for n, e in neg.items() if zero(e)]
    info(f"{len(tests)} identities reduced to zero symbolically, failures: {bad}. Altered identities accepted: {passed_wrong}")
    claim(1, not bad and not passed_wrong, "exact identities (2)-(7) and Lemma 3 of proof.md hold symbolically, 3 altered ones are rejected")


# ---------------------------------------------------------------- claim 2: outer function
def nu_of(lam):
    return (mp.sqrt(1 + 8 * mp.mpf(lam)) - 1) / 2


def M_exact(lam):      # intercept of the outer function from the connection formula of the hypergeometric function
    nu = nu_of(lam)
    return 2 / nu + 2 * (2 * mp.euler + mp.digamma(1 + nu) + mp.digamma(1 - nu))


def claim2(rng):
    mp.mp.dps = 120        # f'' + f'/y cancels to relative size y, and y goes down to exp(-75)
    ok, worst, wR = True, 0, 0

    def f(lam, t, d=0):      # d-th derivative of the outer function, exact formula
        nu = nu_of(lam)
        return (-1) ** d * mp.rf(-nu, d) * mp.rf(1 + nu, d) / mp.factorial(d) * mp.hyp2f1(-nu + d, 1 + nu + d, 1 + d, 1 - t)

    for _ in range(150):
        lam = float(np.exp(rng.uniform(math.log(.004), math.log(.2))))
        y = math.exp(-rng.uniform(0, 1) ** 1.5 * .3 / lam)            # 2 lam log(1/y) <= 3/5
        y = min(y, 1 - 1e-6)
        t = mp.mpf(y)
        f0, f1 = f(lam, t), f(lam, t, 1)
        f2, f3, f4 = (f(lam, t, d) for d in (2, 3, 4))
        kb = (f2 + f1 / t) / 2
        kp = (f3 + f2 / t - f1 / t ** 2) / 2
        kpp = (f4 + f3 / t - 2 * f2 / t ** 2 + 2 * f1 / t ** 3) / 2
        ok &= abs(t * (1 - t) * f2 + (1 - 2 * t) * f1 + 2 * lam * f0) < 1e-15 * (1 + abs(f1))      # equation (8)
        tol = 1 + mp.mpf(10) ** -20
        c = [0 < f1 <= 2 * lam / t * tol, 1 - 2 * lam * mp.log(1 / t) <= f0 * tol, f0 <= 1, 0 <= kb <= lam / t * tol,
             abs(kp) <= 2 * lam / t ** 2, abs(kpp) <= 5 * lam / t ** 3]
        ok &= all(c)
        worst = max(worst, float(kb * t / lam), float(abs(kp) * t ** 2 / (2 * lam)), float(abs(kpp) * t ** 3 / (5 * lam)))
        # remainder R of Lemma 5 at random phases, h = 1 (R is linear in h)
        for _ in range(20):
            Bmax = 1 / y ** 2
            B = math.exp(rng.uniform(0, math.log(Bmax)))
            mu = math.sqrt(max(0, 1 - B * y * y)) * rng.choice([-1, 1])
            XX = math.sqrt(B - 1) * rng.choice([-1, 1])
            Th = -math.atan(XX * mu / (1 + y * B))
            Sk = .5 * (1 / B - y * y) * float(kpp) + (1 / (2 * B * y) - y) * float(kp)
            R = Th * Sk + XX * mu / B * (float(kb) / (2 * y * (1 + y) ** 2) + float(kp) / (1 + y))
            q = abs(R) / (8 * lam / (B * y ** 3) + 8 * lam / y)
            wR = max(wR, q)
    ok &= wR <= 1
    info(f"Lemma 4 bounds at 150 random (lambda, y): largest used fraction {worst:.3f}. Lemma 5 remainder: largest fraction {wR:.3f} of its bound")
    mres = 0
    for lam in (.1, .05, .02, .01, .005, .001):
        lam = mp.mpf(lam)
        a = mp.mpf(10) ** -14
        num = 2 * f(lam, a) / (a * f(lam, a, 1)) - 2 * mp.log(a)      # intercept read off from the function itself
        ok &= abs(num - M_exact(lam)) < 1e-9
        mres = max(mres, float(abs(M_exact(lam) - (1 / lam + 2 - 4 * lam)) / lam ** 2))
    ok &= mres <= 4
    lam = mp.mpf('.01')
    neg = abs(M_exact(lam) - 1 / lam) > 1.9 and abs(M_exact(lam) - (1 / lam + 2 + 4 * lam)) > 4 * lam ** 2
    info(f"|M - (1/lambda + 2 - 4 lambda)| <= {mres:.4f} lambda^2 for lambda from 0.001 to 0.1. Intercepts without the 2 or with +4 lambda rejected: {neg}")
    claim(2, ok and neg, "Lemma 4 and the remainder bound of Lemma 5 hold at all sampled points, and M = 1/lambda + 2 - 4 lambda within 4 lambda^2 on the tested values")


# ---------------------------------------------------------------- claim 3: planar problem
def g1(z, N=2000):
    n = np.arange(1, N + 1)
    z = np.asarray(z, float)[..., None]
    tail = N + .5
    return (-np.expm1(-z / n) / n).sum(-1) + z[..., 0] / tail - z[..., 0] ** 2 / (4 * tail ** 2)


def planar_constant(q, n=16):
    """Exact constant c with V(u) = 2 log(|u|/sqrt(2 ell)) + c for the walk killed in the disc rho^2/(2 ell) = 1/q.
    Solves W(u,ell) - s(u) = const on the disc for the density s. No small-parameter expansion is used."""
    e0 = 1 / q
    t, w = np.polynomial.legendre.leggauss(n)
    xi, w = (t + 1) / 2, w / 2
    ang = 2 * np.pi * (np.arange(32) + .5) / 32
    z = e0 * (xi[:, None, None] + xi[None, :, None] - 2 * np.sqrt(xi[:, None, None] * xi[None, :, None]) * np.cos(ang))
    G, K = g1(z).mean(-1), g1(e0 * xi)
    A = np.zeros((n + 1, n + 1))
    A[:n, :n] = np.eye(n) - e0 * (G - K[None, :]) * w[None, :]
    A[:n, n] = -1
    A[n, :n] = w
    rhs = np.zeros(n + 1)
    rhs[n] = 1
    s = np.linalg.solve(A, rhs)
    return s[n] / e0 - (w * s[:n] * K).sum() + 2 * EG


def walk_constant(q, rng, N, a=5., R=15.):
    """Random walk with unit steps N(0, I), killed in the disc of radius sqrt(2/q). Returns estimate and error of c."""
    rad2 = 2 / q
    U = np.zeros((N, 2))
    U[:, 0] = a
    lost, Y = 0, []
    while len(U):
        U = U + rng.standard_normal(U.shape)
        r2 = (U ** 2).sum(1)
        kill, end = r2 < rad2, r2 >= R * R
        lost += kill.sum()
        Y.append(np.log(r2[end] / 2))
        U = U[~(kill | end)]
    return constant_from_cycles(N, lost, sum(y.sum() for y in Y), sum((y ** 2).sum() for y in Y), math.log(a * a / 2))


def constant_from_cycles(n, lost, S, S2, start, SL=0.):
    """start + c = E[t + (2 log + c) 1_survive], the martingale identity for 2 log y + t (t = 0 for the walk).
    S, S2 are the sums of Z and Z^2 with Z = t + 2 log 1_survive, SL the sum of Z over lost paths. Delta-method error."""
    p, b = lost / n, S / n
    c = (b - start) / p
    va, vp, cov = S2 / n - b * b, p * (1 - p), SL / n - b * p
    return c, math.sqrt((va + c * c * vp - 2 * c * cov) / n) / p


def claim3(rng):
    ok, wf = True, 0
    for _ in range(4000):
        z, th = math.exp(rng.uniform(math.log(.3), math.log(3000))), 1 - rng.uniform(0, 1)
        n = np.arange(0, 60000)
        a, b = n + 1., n + th
        s = (1 / a - np.exp(-z / b) / b).sum()
        Nn = 60000.
        s += (th - 1 + z) / Nn - z * z / (4 * Nn ** 2)      # tail of the sum, error below 1e-6
        wf = max(wf, (abs(s - math.log(z) - 2 * EG) + 1e-6) / (4 / (math.e * z)))
    ok &= wf <= 1
    info(f"Lemma 7: |g - log z - 2 gamma| uses at most {wf:.3f} of its bound 4/(e z) at 4000 random (z, theta)")
    zs = np.exp(rng.uniform(-8, 0, 200))
    gg = g1(zs)
    ok &= bool(np.all(gg <= Z2 * zs + 1e-9) and np.all(gg >= Z2 * zs - 1.2020569 / 2 * zs ** 2 - 1e-9))
    res = []
    for q in (10, 20, 50, 100, 200, 400):
        c = planar_constant(q)
        res.append((c - (q + 2 * EG - Z2 / q)) * q * q)
    ok &= max(map(abs, res)) <= 1.05
    info("integral equation: q^2 [c - (q + 2 gamma - pi^2/(6q))] = " + ", ".join(f"{r:.3f}" for r in res))
    q = 20
    c, sd = walk_constant(q, rng, 3000000)
    pred = q + 2 * EG - Z2 / q
    ok &= abs(c - pred) < 4 * sd
    neg = abs(c - q) > 6 * sd and abs(c - pred - 2 * math.log(2)) > 6 * sd
    info(f"random walk at q = 20: c = {c:.3f} +- {sd:.3f}, predicted {pred:.3f}. Without 2 gamma or with an extra 2 log 2 rejected: {neg}")
    claim(3, ok and neg, "Lemma 7 at all sampled points, and the planar constant L + 2 gamma - pi^2/(6L) within 1.05/L^2 for L = 10 to 400")


# ---------------------------------------------------------------- claim 4: full process, inner cycles
def bottle_cycles(m, rng, N, eta=.2, a=5., R=15., half_noise=False):
    """Full bottle in (X, mu): exact orbit flow and isotropic rotations of the direction. Starts at the midplane with
    |u| = a sqrt(ell), stops at loss or at the first midplane crossing with |u| >= R sqrt(ell)."""
    q = math.log(m)
    h, ell, Xb = q / (2 * math.pi * m), q / (2 * m), math.sqrt(m - 1)
    s = np.full(N, a * math.sqrt(ell))
    mu, X = np.sqrt(1 - s * s), np.zeros(N)
    lost, S, S2, SL, minturn = 0, 0., 0., 0., np.inf
    t = np.zeros(N)
    fac = .5 if half_noise else 1.
    while len(X):
        y = s / np.sqrt(1 + X * X)
        dt = eta * h * np.minimum(np.sqrt(1 + X * X), 1 / y)
        alive = np.ones(len(X), bool)
        for half in (0, 1):
            y = s / np.sqrt(1 + X * X)
            f = y * dt / (2 * h)
            cs, sn = np.cos(f), np.sin(f)
            X1, mu1 = X * cs + mu * sn / y, mu * cs - y * X * sn
            turn = (mu * mu1 < 0) & alive
            out = ((np.abs(X1) >= Xb) | (turn & (y * y * m <= 1))) & alive
            end = (X * X1 < 0) & (y * y >= R * R * ell) & alive & ~out
            inside = turn & ~out
            if inside.any():
                minturn = min(minturn, (y[inside] * math.sqrt(m)).min())
            lost += out.sum()
            Y = np.concatenate([2 * np.log(y[end]) + t[end], t[out]])
            S += Y.sum()
            S2 += (Y ** 2).sum()
            SL += t[out].sum()
            t = t + dt / 2
            alive &= ~(out | end)
            X, mu = X1, mu1
            s = np.minimum(1, y * np.sqrt(1 + X * X))
            if half == 0:
                g1_, g2_ = rng.standard_normal((2, len(X))) * np.sqrt(dt * fac)
                rr = np.sqrt(g1_ ** 2 + g2_ ** 2) + 1e-300
                sr, cr = np.sin(rr) / rr, np.cos(rr)
                mu, s = mu * cr + s * g1_ * sr, np.hypot(s * cr - mu * g1_ * sr, g2_ * sr)
        X, mu, s, t = X[alive], mu[alive], s[alive], t[alive]
    c, sd = constant_from_cycles(N, lost, S, S2, 2 * math.log(a * math.sqrt(ell)), SL)
    return c, sd, minturn


def read_rows(prefix):
    rows = []
    d = os.path.join(HERE, "runs")
    for fn in sorted(os.listdir(d)):
        if fn.startswith(prefix):
            for line in open(os.path.join(d, fn)):
                v = [float(t) for t in line.split()]
                if v:
                    rows.append(v)
    return rows


def claim4(rng):
    ok = True
    m = 1e6
    pred = H(m) - Z2 / math.log(m)
    c, sd, mt = bottle_cycles(m, rng, 60000)
    ok &= abs(c - pred) < 4 * sd and mt >= 1
    info(f"fresh simulation, m = 1e6: constant {c:.2f} +- {sd:.2f}, predicted {pred:.2f}. Smallest y sqrt(m) at a turning point inside: {mt:.5f}")
    cn, sn, _ = bottle_cycles(m, rng, 20000, half_noise=True)
    neg = abs(cn - pred) > 4 * sn
    info(f"negative control with halved scattering: {cn:.2f} +- {sn:.2f}, rejected: {neg}")
    groups = {}
    for r in read_rows("inner_"):
        groups.setdefault((r[0], r[1]), []).append(r)
    for (m, eta), rs in sorted(groups.items()):
        n, k, S, S2, SL, ST = (sum(r[i] for r in rs) for i in range(4, 10))
        a = rs[0][2]
        c, sd = constant_from_cycles(n, k, S, S2, 2 * math.log(a * math.sqrt(math.log(m) / (2 * m))), SL)
        pred = H(m) - Z2 / math.log(m)
        good = abs(c - pred) < 4 * sd and abs(c - pred - 2 * math.log(2)) > 6 * sd
        ok &= good
        info(f"stored runs m = {m:g}, step {eta:g}: {int(n)} cycles, constant {c:.3f} +- {sd:.3f}, predicted {pred:.3f}, minus prediction {c - pred:+.3f}. The elapsed time contributes {ST / k:.3f}")
    ok &= len(groups) >= 2
    claim(4, ok and neg, "simulated inner cycles of the full bottle agree with H_m - pi^2/(6 log m) within 4 standard errors and exclude the box constant (sampling test)")


# ---------------------------------------------------------------- claims 5 and 6
def tau_balance(q):
    """1/lambda from M(lambda) = planar constant, both computed without expansion. q = log m."""
    c = planar_constant(float(q)) + float(q) - math.log(q) if q < 2000 else 2 * q - math.log(q) + 2 * EG - Z2 / q
    F = lambda l: M_exact(l) - c
    return float(1 / mp.findroot(F, 1 / (2 * mp.mpf(q) - mp.log(q) - .8))) if q > 3 else None


def claim5():
    ok = True
    rows = []
    for q in (10, 20, 40, 80, 160, 320, 640, 1280):
        Hq = 2 * q - math.log(q) + 2 * EG
        t = tau_balance(q)
        res = (t - Hq + 2 - (2 - Z2) / q) * q * q / math.log(q)
        rows.append(res)
        ok &= abs(res) <= 2.5
    info("balance equation solved without expansion: (log m)^2/loglog m times [tau - (H - 2 + (2 - pi^2/6)/log m)] = "
         + ", ".join(f"{r:.3f}" for r in rows))
    neg = min(abs(tau_balance(q) - (2 * q - math.log(q) + 2 * EG + w)) for q in (40, 1280) for w in (0, 2 * math.log(2) - 2)) > 1
    info(f"the constants H_m and H_m - 2 + 2 log 2 are off by more than 1 and rejected: {neg}")
    claim(5, ok and neg, "deterministic test: the balance of the outer and planar constants gives H_m - 2 + (2 - pi^2/6)/log m with error at most "
          "2.5 loglog m/(log m)^2 for eight values of log m from 10 to 1280. That this balance gives the lifetime of the full bottle is proved in proof.md, not tested here")


def passage_mean(m, X0, a, rng, N, eta=.1):
    """Full bottle from (X0, mu = 0) until y <= a, with a > 1/sqrt(m), so no loss can occur before.
    Returns the mean and standard error of t + 2 log(y_end/a). This removes the overshoot, by L(2 log y) = -1."""
    h = math.log(m) / (2 * math.pi * m)
    X, mu, t = np.full(N, float(X0)), np.zeros(N), np.zeros(N)
    s, out = np.ones(N), []
    while len(X):
        rB = np.sqrt(1 + X * X)
        y = s / rB
        dt = eta * h * np.minimum(rB, 1 / y)
        for half in (0, 1):
            y = s / np.sqrt(1 + X * X)
            f = y * dt / (2 * h)
            cs, sn = np.cos(f), np.sin(f)
            X, mu = X * cs + mu * sn / y, mu * cs - y * X * sn
            s = np.minimum(1, y * np.sqrt(1 + X * X))
            if half == 0:
                g1_, g2_ = rng.standard_normal((2, len(X))) * np.sqrt(dt)
                rr = np.sqrt(g1_ ** 2 + g2_ ** 2) + 1e-300
                sr, cr = np.sin(rr) / rr, np.cos(rr)
                mu, s = mu * cr + s * g1_ * sr, np.hypot(s * cr - mu * g1_ * sr, g2_ * sr)
        t = t + dt
        y = s / np.sqrt(1 + X * X)
        e = y <= a
        if e.any():
            out.append(t[e] + 2 * np.log(y[e] / a))
            X, mu, s, t = X[~e], mu[~e], s[~e], t[~e]
    z = np.concatenate(out)
    return z.mean(), z.std() / math.sqrt(N)


def claim6(rng):
    ok, neg = True, True
    for m, X0, a, N in ((100., 0., .2, 20000), (100., math.sqrt(3), .15, 20000), (1000., 0., .2, 4000)):
        y0 = 1 / math.sqrt(1 + X0 * X0)
        mean, sd = passage_mean(m, X0, a, rng, N)
        exact = 2 * math.log(y0 / a)
        ok &= abs(mean - exact) < 4 * sd
        neg &= abs(mean - exact / 2) > 6 * sd and abs(mean - exact - 2 * EG) > 6 * sd
        info(f"full bottle, m = {m:g}, from y = {y0:.2f} (mu = 0) to y = {a}: simulated mean {mean:.3f} +- {sd:.3f}, exact {exact:.3f}")
    res = []
    for L in (50., 100., 200., 400.):
        y2, y3 = .5 * math.log(L / 2) - L / 2 + 2 * math.log(L), .5 * math.log(L / 2) - L / 2 + 3 * math.log(L)      # log y2, log y3
        D = 2 * (y3 - y2)
        pr = D / (2 * y3 + planar_constant(L) + L - math.log(L))      # loss probability per cycle
        thm = 2 * L - math.log(L) + 2 * EG + 2 * y2 - Z2 / L
        res.append(((1 - pr) * D / pr - thm) * L * L)
    ok &= max(map(abs, res)) <= 1.1
    info("renewal sum (1-p) D/p minus Theorem 2 at y = y2, times (log m)^2, for log m = 50, 100, 200, 400: " + ", ".join(f"{r:.3f}" for r in res))
    info(f"half the exact passage mean, and a shift by 2 gamma, rejected: {neg}")
    claim(6, ok and neg, "the two ingredients of Theorem 2: simulated passage means of the full bottle agree with 2 log(y0/a) within 4 standard errors, "
          "with no finite-m allowance, and the renewal sum matches the formula within 1.1/(log m)^2. Theorem 2 itself is proved in proof.md")


def illustrations():
    """Not a test. Lifetimes and means of the full bottle at m far below the range of the proof, next to the asymptotic formulas."""
    print("ILLUSTRATION (no claim depends on these lines, m is far below the range covered by the proof)")
    for m in (1e3, 1e4):
        rs = [r for r in read_rows("mc_") if r[0] == m]
        n, k, A, S, S2 = (sum(r[i] for r in rs) for i in (2, 3, 4, 5, 6))
        t, mean = S / k, A / n
        sd = math.sqrt((S2 / k - t * t) / k)
        ET2 = 36 * (1 - k / n) + (S2 + 12 * S + 36 * k) / n      # upper bound for E T^2
        sdm = math.sqrt((ET2 - mean ** 2) / n)
        pred, pm = tau_balance(math.log(m)), H(m) - 2 - Z2 / math.log(m)
        info(f"m = {m:g}: simulated lifetime {t:.3f} +- {sd:.3f}, balance {pred:.3f}, difference {t - pred:+.3f} ({(t - pred) / sd:+.1f} standard errors). "
             f"H - 2 = {H(m) - 2:.3f}, H = {H(m):.3f}, box {H(m) - 2 + 2 * math.log(2):.3f}")
        info(f"m = {m:g}: simulated mean from y uniform on (0,1) {mean:.3f} +- {sdm:.3f}, formula averaged over y {pm:.3f}, difference {mean - pm:+.3f}. "
             f"Here y2 = {math.sqrt(math.log(m) ** 5 / (2 * m)):.1f} > 1, so Theorem 2 does not apply")


if __name__ == "__main__":
    rng = np.random.default_rng(20261230)
    print("numpy", np.__version__, "sympy", sp.__version__, "mpmath", mp.__version__)
    claim1()
    claim2(rng)
    claim3(rng)
    claim4(rng)
    claim5()
    claim6(rng)
    illustrations()
    good = len(RESULTS) == 6 and all(RESULTS.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
    sys.exit(0 if good else 1)
