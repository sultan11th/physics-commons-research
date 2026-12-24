#!/usr/bin/env python3
"""Checks for the proof in proof.md.  Run: python3 -I verify.py   (about 5 minutes, one core)

The theorems are proved in proof.md.  This program tests every claim with code that does not use the proof:
exact symbolic checks of the generator computations, sample checks of the inequalities with explicit constants,
quadrature and linear solves for the random walk, and Monte Carlo tests of the identities and of the limits.
Every Monte Carlo test comes with a wrong formula that must be rejected (negative control).
"""
import sys, time
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.special import erfc
from scipy.stats import norm

T0 = time.time()
rng = np.random.default_rng(20261223)
RES = {}

def report(n, ok, text):
    RES[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)

def info(*a):
    print("   ", *a, flush=True)

# ---------------------------------------------------------------- the constant A
def A_int(d, pref=1 / (2 * np.pi)):
    f = lambda t: 2 * np.log1p(-np.exp(-d / (4 * np.cos(t) ** 2)))
    return np.exp(pref * 2 * quad(f, 0, np.pi / 2, limit=500, epsabs=1e-13, epsrel=1e-13)[0])

def A_series(d):
    n = np.arange(1, int(160 / d) + 50)
    return np.exp(-np.sum(erfc(np.sqrt(n * d) / 2) / n))

def walk_flux(d, sig, L=40.0, n=1600):
    """int_0^inf e^{-x} E_x[sig^{#positive visits}] dx from a Nystrom solve of the one-step equation."""
    s = np.sqrt(2 * d)
    g, w = np.polynomial.legendre.leggauss(n)
    xm, xp, h = -L / 2 + L / 2 * g, L / 2 + L / 2 * g, L / 2 * w
    y = np.r_[xm, xp]
    W = np.r_[h, sig * h]
    K = norm.pdf((y[None, :] - y[:, None] + d) / s) / s * W
    v = np.linalg.solve(np.eye(len(y)) - K, norm.cdf((-L - y + d) / s))
    return float(np.sum(np.exp(-xp) * v[n:] * h))

def claim5():
    worst = 0.0
    for d in (0.1, 0.3, 1.0, 3.0, 10.0):
        a, a2 = A_int(d), A_int(2 * d)
        e = [abs(a - A_series(d)), abs(walk_flux(d, 0.0) - a), abs(walk_flux(d, -1.0) - a * a / a2)]
        worst = max(worst, *e)
        info("delta=%5.2f  A=%.9f  A^2/A(2delta)=%.9f  errors: series %.1e, walk %.1e, signed walk %.1e"
             % (d, a, a * a / a2, *e))
    half = abs(walk_flux(1.0, 0.5) - np.exp(-sum((1 - .5 ** n) / n * erfc(np.sqrt(n) / 2) for n in range(1, 200))))
    wrong = abs(A_int(1.0, 1 / np.pi) - walk_flux(1.0, 0.0))     # the prefactor 1/pi printed in one source
    info("general weight 1/2 at delta=1: error %.1e.  Negative control (prefactor 1/pi): error %.3f" % (half, wrong))
    report(5, worst < 1e-7 and half < 1e-9 and wrong > 0.1, "random walk constants A(delta) and A(delta)^2/A(2 delta)")

# ---------------------------------------------------------------- symbolic checks and inequalities
def claim6():
    q, p, gm, e, a, Ac, M2 = sp.symbols('q p gamma epsilon a A M2', positive=True)
    th = sp.symbols('theta')
    U, chi, s0 = sp.Function('U')(q), sp.Function('chi')(q), sp.Function('s0')(q)
    dU = U.diff(q)
    L = lambda f: p * f.diff(q) - dU * f.diff(p) - gm * p * f.diff(p) + gm * e * f.diff(p, 2)
    G = lambda f: L(f) + gm * e * f.diff(p) ** 2             # L e^f = e^f G(f)
    H = p ** 2 / 2 + U
    qb, Eb = sp.symbols('q_b E_b')
    x, xi, g = (H - Eb) / e, q - qb, gm / e
    zero = lambda f: sp.simplify(sp.expand(f)) == 0
    c = {}
    c['L x'] = zero(L(x) - g * (e - p ** 2))
    c['L (chi p)'] = zero(L(chi * p) - (chi.diff(q) * p ** 2 - chi * dU - gm * chi * p))
    c['inner estimate'] = zero(G(x / 2 + a * dU * p) - (gm / 2 - (g / 4 - a * dU.diff(q)) * p ** 2 - a * (1 - a * gm * e) * dU ** 2))
    c['outer estimate'] = zero(G(2 * x - Ac * xi * p) - (2 * gm - (Ac - 2 * g) * p ** 2 + Ac * xi * dU - 3 * Ac * gm * xi * p + gm * e * Ac ** 2 * xi ** 2))
    u = p - s0
    sub = lambda f: sp.expand(f).subs(dU, -s0 * s0.diff(q))
    c['L u at the saddle'] = zero(sub(L(u)) - ((-s0.diff(q) - gm) * u - gm * s0))
    D = M2 * gm * e + u ** 2
    c['L log'] = sp.simplify(L(sp.log(D)) - (2 * u * L(u) / D + 2 * gm * e * (M2 * gm * e - u ** 2) / D ** 2)) == 0
    F = sp.Function('F')
    X = sp.symbols('X')
    Fx = F(x)
    F1 = sp.Subs(F(X).diff(X), X, x)
    c['L F(x)'] = sp.simplify((L(Fx) - (g * (e - p ** 2) * F1 + g * p ** 2 * sp.Subs(F(X).diff(X, 2), X, x))).doit()) == 0
    c['exp martingale'] = zero(G(x) - gm)
    neg = not zero(G(x / 2 + a * dU * p) - (gm / 2 - (g / 2 - a * dU.diff(q)) * p ** 2 - a * dU ** 2))
    for k, v in c.items():
        info("symbolic identity %-20s %s" % (k, "ok" if v else "WRONG"))
    info("symbolic negative control rejected:", neg)
    ok = all(c.values()) and neg
    r1, bad = lyapunov()
    report(6, ok and r1 and bad, "uniform estimates: generator identities (exact) and Lyapunov inequality (samples, two potentials)")

def lyapunov():
    """Sample test of  L Psi_1 <= -gamma eps  outside the bottom sets, with explicit constants, for friction down to
    gamma/eps = 1e-30, in two potentials: the cubic well with exit level y=1.4 and the quartic double well.
    xi is the distance to the barrier and omega_b=1 in both.  E_b-U = xi^2 k^2/2 defines k, and psi_0 = -xi k."""
    cubic = dict(name="cubic", dU=lambda x: -x * (1 + x), d2U=lambda x: -1 - 2 * x,
                 k2=lambda x: 2 * (x + 1.5) / 3, dk2=lambda x: 2 / 3 + 0 * x, a=1 / 16., box=(-4.0, 0.4), bottoms=(-1.0,))
    quartic = dict(name="quartic double well", dU=lambda x: x ** 3 - x, d2U=lambda x: 3 * x * x - 1,
                   k2=lambda x: 1 - x * x / 2, dk2=lambda x: -x, a=1 / 44., box=(-2.0, 2.0), bottoms=(-1.0, 1.0))
    r, k0, M2, C1, C2, c4 = 0.1, 40.0, 4.0, 600.0, 4e5, 1e-9
    Sp = C2 * 2 * c4 * (np.log(1 / c4) + 1)                      # bound for |S'|, must be <= 1/8
    okall, neg = Sp <= 1 / 8, True
    def terms(P, xi, p, u, eps, g, use):
        gam, a = g * eps, P["a"]
        dU = P["dU"](xi)
        near = np.hypot(xi, p) < r
        k = np.sqrt(np.where(near, P["k2"](xi), 1.0))
        s = -xi * k
        ds = -k - xi * P["dk2"](xi) / (2 * k)
        HE = np.where(near, .5 * u * (p + s), .5 * p * p - xi * xi * P["k2"](xi) / 2)
        LV = eps - p * p + a * (P["d2U"](xi) * p * p - dU ** 2 - gam * dU * p)              # divided by gamma
        cut = np.clip(2 - 2 * np.abs(HE) / c4, 0, 1)
        ell = cut * np.log(1 / np.minimum(gam * eps + HE * HE, 1.0))
        LS = np.abs(eps - p * p) * Sp - C2 * eps * p * p * ell                              # upper bound
        D = M2 * gam * eps + u * u
        F = np.log(D)
        Lu = (-ds - gam) * u - gam * s
        LF = 2 * u * Lu / D + 2 * gam * eps * (M2 * gam * eps - u * u) / D / D
        d = np.maximum(np.hypot(xi, p), 1e-300)
        t = np.clip((d - r / 2) / (r / 2), 0, 1)
        th = 1 - (10 * t ** 3 - 15 * t ** 4 + 6 * t ** 5)
        t1 = -(30 * t ** 2 - 60 * t ** 3 + 30 * t ** 4) * 2 / r
        t2 = -(60 * t - 180 * t ** 2 + 120 * t ** 3) * 4 / r ** 2
        tq, tp, tpp = t1 * xi / d, t1 * p / d, t2 * (p / d) ** 2 + t1 * (1 / d - p * p / d ** 3)
        Lth = p * tq - (dU + gam * p) * tp + gam * eps * tpp
        LthF = np.where(near, th * LF + F * Lth + 2 * gam * eps * tp * 2 * u / D, 0)
        return (LV + LS - use * k0 * eps * LthF) / eps, np.where(near, LF, 1)
    n = 300000
    for P in (cubic, quartic):
        negP = False
        for eps in (1e-8, 1e-10):
            for g in (1.0, 1e-3, 1e-30):
                xi, p = rng.uniform(*P["box"], n), rng.uniform(-3, 3, n)
                m = np.hypot(xi, p) > 1.0001 * r
                v = [terms(P, xi[m], p[m], np.ones(m.sum()), eps, g, 1.0)[0].max()]
                ang = rng.uniform(0, 2 * np.pi, n)                 # close to the bottom, just outside B
                R = np.sqrt(2.2 * C1 * eps) * 10 ** rng.uniform(0, 2.5, n)
                for x0 in P["bottoms"]:
                    v.append(terms(P, x0 + R * np.cos(ang), R * np.sin(ang), np.ones(n), eps, g, 1.0)[0].max())
                # saddle ball: xi uniform or on a log scale, u on a log scale of both signs
                xi = np.where(rng.random(n) < .5, rng.uniform(-r, r, n), rng.choice([-1, 1], n) * r * 10 ** rng.uniform(-12, 0, n))
                u = rng.choice([-1, 1], n) * 2 * r * 10 ** rng.uniform(-28, 0, n)
                p = u - xi * np.sqrt(P["k2"](xi))
                m = np.hypot(xi, p) < r
                v3, lf = terms(P, xi[m], p[m], u[m], eps, g, 1.0)
                v.append(v3.max())
                okall &= max(v) <= -1 and lf.min() >= 1 / 8
                negP |= terms(P, xi[m], p[m], u[m], eps, g, 0.0)[0].max() > 0
                info("Lyapunov %s: eps=%.0e gamma/eps=%.0e  max of L Psi/(gamma eps) = %.3g (must be <= -1), min L F = %.3f (>= 0.125)"
                     % (P["name"], eps, g, max(v), lf.min()))
        info("Lyapunov negative control, %s (no saddle corrector) violates the inequality: %s" % (P["name"], bool(negP)))
        neg &= negP
    return bool(okall), bool(neg)

# ---------------------------------------------------------------- Langevin simulation (own integrator)
def simulate(q, p, dU, gam, eps, dt, event, tmax=1e9):
    """Splitting scheme: kick, drift, kick, exact friction-noise step.  event(i,q,p) returns (done, value) for the active paths i. Returns value and time."""
    n = len(q)
    val, tim = np.zeros(n), np.zeros(n)
    act = np.arange(n)
    q, p = q.copy(), p.copy()
    c = np.exp(-gam * dt)
    s = np.sqrt(eps * (1 - c * c))
    t = 0.0
    while len(act) and t < tmax:
        p -= .5 * dt * dU(q)
        q += dt * p
        p -= .5 * dt * dU(q)
        p = c * p + s * rng.standard_normal(len(q))
        t += dt
        done, v = event(act, q, p)
        if done.any():
            val[act[done]] = v[done]
            tim[act[done]] = t
            k = ~done
            act, q, p = act[k], q[k], p[k]
    return val, tim, act

Uc = lambda q: q * q / 2 - q ** 3 / 3
dUc = lambda q: q - q * q
EB, IC = 1 / 6, 6 / 5

def ms(x):
    return float(np.mean(x)), float(np.std(x) / np.sqrt(len(x)))

def flux_cubic(eps, delta, n, dt, eta=0.4, M=4.0, depth=20.0, correct=True):
    """int e^{-x} P(capture | entry with x) dx by simulation of entries through q = 1+eta."""
    y = 1 + eta
    gam = delta * eps / IC
    x = rng.exponential(size=n) - M
    # The scheme conserves H + dt^2 (p^2 U''/12 - U'^2/24) to higher order.  Give this quantity the value E_b + eps x.
    # At the saddle it equals H, so x is then the energy that decides the crossing.  (Bias found with starts at y=1.4.)
    # The correction is computed from the scheme, not fitted.  With correct=False the start has H = E_b + eps x.
    h2 = dt * dt if correct else 0.0
    k = (EB + eps * x - Uc(y) + h2 * dUc(y) ** 2 / 24) / (.5 + h2 * (1 - 2 * y) / 12)
    assert (k > 0).all()
    def ev(i, q, p):
        out = q >= y
        cap = (q < 1) & (.5 * p * p + Uc(q) < EB - depth * eps)
        return out | cap, np.where(cap, np.exp(M), 0.0)
    v, _, _ = simulate(np.full(n, y - 1e-12), -np.sqrt(k), dUc, gam, eps, dt, ev)
    return ms(v)

def claim1():
    ok = True
    for eps, delta, n, corr in ((4e-4, 1.0, 60000, True), (4e-4, 1.0, 60000, False), (4e-4, 3.0, 60000, False), (1e-3, 0.3, 60000, False)):
        m, s = flux_cubic(eps, delta, n, 0.01, eta=0.1, M=1.0, depth=8.0, correct=corr)
        a = A_int(delta)
        z = (m - a) / s
        zw = (m - A_int(2 * delta)) / s
        info("cubic well eps=%.0e delta=%.1f start correction %s: simulated flux %.4f +- %.4f, A(delta)=%.4f (z=%.1f), wrong action 2I gives %.4f (z=%.1f)"
             % (eps, delta, 'on' if corr else 'off', m, s, a, z, A_int(2 * delta), zw))
        ok &= abs(z) < 4 and abs(zw) > 6
    report(1, ok, "escape-time formula (Theorem A): entry flux tends to A(delta), hence the mean to 2 pi e^{DU/eps}/(omega_0 A(delta))")

def claims23():
    """The exact identity (1.3) and the energy balance (6.1) at finite eps, with a fixed set B."""
    eps, gam, y, Hb, dt = 1 / 15., 0.12, 1.4, 0.03, 0.01
    inB = lambda q, p: (q < 1) & (.5 * p * p + Uc(q) <= Hb)
    varpi = lambda x: np.where(x <= 1, 1.0, np.where(x >= 2, 0.0, 1 - (3 * (x - 1) ** 2 - 2 * (x - 1) ** 3)))
    dvar = lambda x: np.where((x > 1) & (x < 2), -(6 * (x - 1) - 6 * (x - 1) ** 2), 0.0)
    xs = np.linspace(1, 2, 20001)
    cum = np.r_[0, np.cumsum((np.exp(xs) * varpi(xs))[1:] + (np.exp(xs) * varpi(xs))[:-1]) * (xs[1] - xs[0]) / 2]
    FF = lambda x: np.where(x <= 1, np.exp(np.minimum(x, 1)), np.e + np.interp(x, xs, cum))
    X = lambda q, p: (.5 * p * p + Uc(q) - EB) / eps
    # left side: entries through q=y with density p e^{-H/eps}, captured ones are followed to their exit
    n = 40000
    x0 = -(EB - Uc(y)) / eps
    x = x0 + rng.exponential(size=n)
    pref = eps * np.exp(-EB / eps) * np.exp(-x0)                 # int over entries of p e^{-H/eps} dp
    hit = np.zeros(n, bool); xb = np.zeros(n); tb = np.zeros(n); clock = [0.0]
    def ev(i, q, p):
        clock[0] += dt
        b = inB(q, p) & ~hit[i]
        hit[i[b]] = True
        tb[i[b]] = clock[0]
        xb[i[b]] = X(q[b], p[b])
        return q >= y, X(q, p)
    xo, te, _ = simulate(np.full(n, y - 1e-12), -np.sqrt(2 * eps * (x - x0)), dUc, gam, eps, dt, ev)
    lhsT = pref * np.where(hit, te - tb, 0.0)
    lhsF = pref * np.where(hit, FF(xo) - FF(xb), 0.0)
    J = pref * hit.mean()
    # right side: h(z) sampled in D
    m = 150000
    qq = np.linspace(-1.6, y, 200001)
    cdf = np.cumsum(np.exp(-Uc(qq) / eps)); Zq = cdf[-1] * (qq[1] - qq[0]); cdf /= cdf[-1]
    q = np.interp(rng.random(m), cdf, qq); p = rng.standard_normal(m) * np.sqrt(eps)
    def evh(i, q, p):
        b = inB(q, p)
        return b | (q >= y), b.astype(float)
    start = inB(q, p)
    h = np.ones(m)
    h[~start] = simulate(q[~start], p[~start], dUc, gam, eps, dt, evh)[0]
    rhsT = Zq * np.sqrt(2 * np.pi * eps) * h
    # Lebesgue sample of {x<=2}, q<y
    qlo, ph = -1.0, np.sqrt(2 * (EB + 2 * eps))
    q = rng.uniform(qlo, y, m); p = rng.uniform(-ph, ph, m)
    assert Uc(qlo) > EB + 2 * eps
    keep = X(q, p) <= 2
    h2 = np.zeros(m); st = inB(q, p) & keep; h2[st] = 1
    sel = keep & ~st
    h2[sel] = simulate(q[sel], p[sel], dUc, gam, eps, dt, evh)[0]
    xx = X(q, p)
    rhsF = gam * np.exp(-EB / eps) * (y - qlo) * 2 * ph * np.where(keep, h2 * (varpi(xx) + p * p / eps * dvar(xx)), 0)
    a, sa = ms(lhsT); b, sb = ms(rhsT)
    z = (a - b) / np.hypot(sa, sb)
    full = pref * lhsT.sum() / (pref * hit.sum())                # identity with h replaced by 1 at the entry (no recrossing)
    zw = (full - b) / np.hypot(sa / hit.mean(), sb)
    info("identity (1.3), eps=1/15 gamma=0.12: J E_nu[w] = %.5f +- %.5f, int h dmu = %.5f +- %.5f (z=%.1f)" % (a, sa, b, sb, z))
    info("negative control (every entry counted as captured): %.5f (z=%.1f)" % (full, zw))
    ok2 = abs(z) < 4 and abs(a / b - 1) < 0.04 and abs(zw) > 6
    report(2, ok2, "exact trapping identity (Proposition 2) at finite temperature")
    c, sc = ms(lhsF); d, sd = ms(rhsF)
    z = (c - d) / np.hypot(sc, sd)
    zw = (c - 2 * d) / np.hypot(sc, 2 * sd)
    info("energy balance (6.1), same parameters: %.6f +- %.6f against %.6f +- %.6f (z=%.1f), doubled friction z=%.1f" % (c, sc, d, sd, z, zw))
    ok3 = abs(z) < 4 and abs(c / d - 1) < 0.08 and abs(zw) > 5
    r = []
    for delta, eps3, nn in ((0.1, 1e-3, 60000), (0.02, 1e-3, 100000)):
        f, sf = flux_cubic(eps3, delta, nn, 0.02, eta=0.1, M=0.7, depth=8.0)
        r.append((f / delta, sf / delta))
        info("low friction, delta=%.2f: flux/(gamma I/eps) = %.3f +- %.3f, A(delta)/delta = %.3f" % (delta, f / delta, sf / delta, A_int(delta) / delta))
        ok3 &= abs(f / delta - A_int(delta) / delta) < 4 * sf / delta
    lim = [A_series(d) / d for d in (1e-1, 1e-2, 1e-3, 1e-4)]
    info("A(delta)/delta at 1e-1..1e-4: " + ", ".join("%.4f" % v for v in lim))
    ok3 &= all(u < v < 1 for u, v in zip(lim, lim[1:])) and lim[-1] > 0.98
    report(3, ok3, "low-friction law (Theorem B): energy balance and the limit flux gamma I e^{-E_b/eps}")

def claim4():
    """Quartic double well U=q^4/4-q^2/2.  E_b=0, one-lobe action 4/3.  Signed flux at q=0."""
    dU = lambda q: q ** 3 - q
    U = lambda q: q ** 4 / 4 - q * q / 2
    I = 2 * quad(lambda q: np.sqrt(max(-2 * U(q), 0)), 0, np.sqrt(2))[0]
    ok = abs(I - 4 / 3) < 1e-7
    for delta, n in ((1.0, 25000), (0.4, 12000)):
        eps = 4e-4
        gam = delta * eps / I
        x = rng.exponential(size=n)
        def ev(i, q, p):
            return .5 * p * p + U(q) < -8 * eps, np.sign(q)
        v, _, _ = simulate(np.full(n, 1e-9), np.sqrt(2 * eps * x), dU, gam, eps, 0.01, ev)
        m, s = ms(v)
        a = A_int(delta) ** 2 / A_int(2 * delta)
        zw = (m - A_int(delta)) / s
        info("quartic double well eps=4e-4 delta=%.1f: signed flux %.4f +- %.4f, A(d)^2/A(2d)=%.4f (z=%.1f), single-well A(d)=%.4f (z=%.1f)"
             % (delta, m, s, a, (m - a) / s, A_int(delta), zw))
        ok &= abs(m - a) < 4 * s and abs(zw) > 6
    report(4, ok, "double well (Theorem C): signed flux tends to A(delta)^2/A(2 delta)")

if __name__ == "__main__":
    which = [a for a in sys.argv[1:]]
    for name, f in (("5", claim5), ("6", claim6), ("1", claim1), ("23", claims23), ("4", claim4)):
        if not which or name in which:
            f()
            info("elapsed %.0f s" % (time.time() - T0))
    allok = all(RES.values()) and (bool(which) or len(RES) == 6)
    print("ALL CLAIMS PASS" if allok else "SOME CLAIM FAILED")
    sys.exit(0 if allok else 1)
