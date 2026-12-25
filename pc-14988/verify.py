#!/usr/bin/env python3
"""Checks for: slow escape in every direct tract.  Run: python3 -I verify.py
The theorems are proved in proof.md. This program tests the statements and the explicit inequalities of the
proof on concrete and random data (floating point or high precision, no search). It also runs negative controls."""
import sys, math, random
import numpy as np
import mpmath as mp

random.seed(14988)
rng = np.random.default_rng(14988)
OK = {}
def report(n, ok, text):
    OK[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)
def info(s): print("   " + s, flush=True)

KS = math.gamma(.25)**4 / (4 * math.pi**2)   # K = 4.37687..., sharp constant of Hempel and Jenkins (Lemma 1)

# ---------- hyperbolic densities (curvature -1), from the elliptic modular function ----------
def agm(a, b):
    a = np.asarray(a, complex); b = np.asarray(b, complex)
    for _ in range(300):
        a1 = (a + b) / 2; g = np.sqrt(a * b)
        g = np.where(np.abs(a1 - g) > np.abs(a1 + g), -g, g)
        a, b = a1, g
    return a
def ellK(m):                       # parameter m, principal branch
    return np.pi / (2 * agm(np.ones_like(np.asarray(m, complex)), np.sqrt(1 - np.asarray(m, complex))))
def ellKc(m):                      # K(1-m) without cancellation for small m
    return np.pi / (2 * agm(np.ones_like(np.asarray(m, complex)), np.sqrt(np.asarray(m, complex))))
def rho01(w):                      # density of C minus {0,1}
    w = np.asarray(w, complex)
    return np.pi / (4 * np.abs(w * (1 - w)) * np.real(ellKc(w) * np.conj(ellK(w))))
def sigma(w, lam):                 # density of C minus {1,lam}
    return rho01((np.asarray(w, complex) - 1) / (lam - 1)) / abs(lam - 1)
def lam_mod(tau):                  # elliptic modular function, upper half plane, omits 0 and 1
    q = np.exp(1j * np.pi * np.asarray(tau, complex))
    top = min(float(np.abs(q).max()), 0.999)
    terms = int(40 / (-2 * math.log(top))) + 2 if top > 0 else 2     # |q|^(2n) < 1e-17 beyond this
    p = np.ones_like(q); odd = q.copy(); q2 = q * q
    for n in range(terms):
        even = odd * q
        p *= (1 + even) / (1 + odd)
        odd *= q2
    return 16 * q * p**8

# ---------- CLAIM 5: Lemma 1 (density bounds) ----------
def check_density():
    mp.mp.dps = 50
    def rho_mp(w):
        K = mp.ellipk(w); Kc = mp.ellipk(1 - w)
        return mp.pi / (4 * abs(w * (1 - w)) * mp.re(Kc * mp.conj(K)))
    worst = 0
    for _ in range(300):
        w = 10**random.uniform(-6, 6) * complex(math.cos(t := random.uniform(-3.1, 3.1)), math.sin(t))
        worst = max(worst, abs(float(rho_mp(mp.mpc(w))) / float(rho01(w)) - 1))
    info("density formula against 50 digit values, largest relative error %.1e" % worst)
    ok = worst < 1e-6
    n = 200000
    w = 10**rng.uniform(-60, 60, n) * np.exp(1j * rng.uniform(-np.pi, np.pi, n))
    v = rho01(w) * np.abs(w) * (1 + np.abs(np.log(np.abs(w))))
    info("inf of |w| rho(w) (1+|log|w||) on the sample %.6f, 1/K = %.6f, K rho(-1) - 1 = %.1e" % (v.min(), 1 / KS, KS * float(rho01(-1.0)) - 1))
    ok &= v.min() >= 1 / KS * (1 - 1e-12) and abs(KS * float(rho01(-1.0)) - 1) < 1e-12
    m1 = m2 = m3 = m4 = 0.0
    for _ in range(400):
        lam = 1.5 * 10**rng.uniform(0, 60) * np.exp(1j * rng.uniform(-np.pi, np.pi))
        L = 1 + math.log(abs(lam)); th = np.exp(1j * rng.uniform(-np.pi, np.pi, 400))
        w = rng.uniform(0, .25, 400) * th;                     m1 = max(m1, (sigma(w, lam) * L / 6).max())
        w = 10**(-30 * rng.uniform(0, 1, 400)**4) * th;                  m2 = max(m2, (1 / (sigma(w, lam) * 5 * KS * L)).max())
        w = np.exp(rng.uniform(0, L, 400)) * th;               m3 = max(m3, (1 / (sigma(w, lam) * 8 * KS * L * abs(w))).max())
        w = abs(lam) * np.exp(rng.uniform(0, 1, 400)) * th;    m4 = max(m4, (1 / (sigma(w, lam) * 8 * KS * abs(w))).max())
    info("ratios to the four bounds of Lemma 1 (all must be <= 1): %.3f %.3f %.3f %.3f" % (m1, m2, m3, m4))
    ok &= max(m1, m2, m3, m4) <= 1
    bad = (rho01(-1.0) >= 1 / 4.0)      # control: the constant 4.0 is too small at w = -1
    info("control: the bound with K = 4.0 fails at w = -1: %s" % (not bad))
    return ok and not bad

# ---------- CLAIM 2: area-length inequality and Schottky theorem for tracts ----------
def make_f(lam, coeffs, tau0):
    """f = 1+(lam-1)*modular(Cayley(p(z))), p polynomial self-map of the disc. f omits 1 and lam."""
    def p(z): return np.polyval(coeffs, z)
    dc = np.polyder(coeffs)
    def f(z):
        u = p(z); tau = tau0.real + tau0.imag * 1j * (1 + u) / (1 - u)
        return 1 + (lam - 1) * lam_mod(tau)
    def dens(z):                         # pull-back of sigma = pull-back of the disc metric by p
        u = p(z); return 2 * np.abs(np.polyval(dc, z)) / (1 - np.abs(u)**2)
    return f, dens
def area_length(f, dens, r, Rp, nr=240, nt=720):
    rr = (np.arange(nr) + .5) / nr * r; th = (np.arange(nt) + .5) / nt * 2 * np.pi
    z = rr[:, None] * np.exp(1j * th)[None, :]
    A = (dens(z)**2 * (np.abs(f(z)) > Rp) * rr[:, None]).sum() * (r / nr) * (2 * np.pi / nt)
    N = 20000; th = np.arange(N + 1) / N * 2 * np.pi; z = r * np.exp(1j * th); fz = f(z)
    ins = np.abs(fz) > Rp; both = ins[1:] & ins[:-1]
    L = (dens(z[:-1]) * ins[:-1]).sum() * r * 2 * np.pi / N
    m = (np.angle(fz[1:] / fz[:-1]) * both).sum() / (2 * np.pi)    # total winding of the level curves in the disc
    return A, L, m, not ins.all()
def zero_tau(lam):                       # tau with 1+(lam-1)*modular(tau)=0
    w = -1 / (lam - 1)
    return complex(1j * ellKc(w) / ellK(w))
def check_schottky():
    ok = True; worst1 = worst2 = worst3 = worst4 = 0; holes = cross = empty = 0
    for case in range(300):
        lam = 1.5 * 10**rng.uniform(0, 4) * np.exp(1j * rng.uniform(-3, 3))
        d = rng.integers(1, 5); c = rng.normal(size=d) + 1j * rng.normal(size=d)
        c = np.append(c / np.abs(c).sum() * rng.uniform(.5, .93), 0)     # p(0)=0, so f(0)=0: a hole at the centre
        f, dens = make_f(lam, c, zero_tau(lam))
        Rp = 10**rng.uniform(-3, -.2); r = rng.uniform(.3, .95)
        A, L, m, cr = area_length(f, dens, r, Rp)
        if L == 0: ok &= A == 0; empty += 1; continue      # |f| <= R' on the whole disc: nothing to test
        ring = Rp * np.exp(1j * np.linspace(0, 2 * np.pi, 200))
        ell = 2 * np.pi * Rp * sigma(ring, lam).max()
        Lam = 1 + math.log(abs(lam)); holes += m > .5; cross += cr
        worst1 = max(worst1, A / (L + ell * m))
        worst2 = max(worst2, m / (11 * KS**2 * A + 2 * KS * Lam / Rp * L))
        worst3 = max(worst3, A / (154 * KS * L))
        z = .25 * np.sqrt(rng.uniform(0, 1, 4000)) * np.exp(1j * rng.uniform(0, 2 * np.pi, 4000))
        worst4 = max(worst4, np.abs(f(z)).max() / abs(lam))
        ok &= m > -1e-3
    info("300 random tracts omitting 1 and lam, %d with winding at least 1/2, %d with level curves crossing the circle, %d empty" % (holes, cross, empty))
    info("max A/(L+l*m) = %.3f, max m/(bound of Lemma 3) = %.2e, max A/(C2 L) = %.2e" % (worst1, worst2, worst3))
    info("max |f|/|lam| on the disc of radius 1/4: %.3f" % worst4)
    ok &= worst1 <= 1.001 and worst2 <= 1 and worst3 <= 1
    # control 1: a metric of positive curvature (spherical) violates the area-length inequality
    g = lambda z: 50 * z**5; ds = lambda z: 2 * 250 * np.abs(z)**4 / (1 + np.abs(g(z))**2)
    A, L, m, cr = area_length(g, ds, .95, 1e-3)
    info("control: spherical metric, z -> 50 z^5: A = %.2f, L + l*m = %.2f, inequality fails: %s" % (A, L + .0126 * m, A > L + .0126 * m))
    # control 2: with one omitted value only the ratio |f|/|lam| is unbounded
    big = [float(np.abs(1 - np.exp(k * .25))) / 2 for k in (10, 40, 160)]
    info("control: 1-exp(kz) omits only 1, max|f|/2 on the small disc for k=10,40,160: %.1e %.1e %.1e" % tuple(big))
    return ok and A > L + .0126 * m and big[2] > 1e15 and worst4 < 1e3

# ---------- CLAIM 3: covering through a circle inside the tract ----------
def check_circle():
    ok = True; tests = 0
    zeros = [2, -9, 11j, 700, -720 - 30j, 3e6, 2.5e6j]
    P = lambda z: np.prod([1 - z / a for a in zeros], axis=0)
    coef = np.array([1.0 + 0j])
    for a in zeros: coef = np.convolve(coef, [-1 / a, 1])
    circ = np.exp(1j * np.linspace(0, 2 * np.pi, 20001))
    R = 3.0
    for a_, s_ in ((3., 90.), (30., 90.), (90., 3e4), (300., 3e4), (2e3, 3e4)):
        n = sum(abs(a) < s_ for a in zeros)
        lo = max(np.abs(P(a_ * circ)).max(), R); hi = np.abs(P(s_ * circ)).min()
        ok &= hi > R
        if lo >= hi: ok = False; continue
        for _ in range(200):
            w = math.exp(rng.uniform(math.log(lo), math.log(hi))) * np.exp(1j * rng.uniform(0, 2 * np.pi))
            c = coef.copy(); c[-1] -= w
            rt = np.roots(c); cnt = np.sum((np.abs(rt) > a_) & (np.abs(rt) < s_))
            ok &= cnt == n; tests += 1
    info("%d values w with M(a)<|w|<m(s): each has exactly n preimages in the annulus, n = zeros inside" % tests)
    # control: outside the range M(a)<|w|<m(s) the count n is wrong
    bad = 0
    for _ in range(100):
        for lev in (10 * np.abs(P(90. * circ)).max(), np.abs(P(30. * circ)).min() / 10):
            c = coef.copy(); c[-1] -= lev * np.exp(1j * rng.uniform(0, 2 * np.pi)); rt = np.roots(c)
            bad += np.sum((np.abs(rt) > 30.) & (np.abs(rt) < 90.)) != 3
    info("control: for |w| above M(s) or below m(a) the count n = 3 fails in %d of 200 cases" % bad)
    return ok and bad == 200

# ---------- CLAIM 4: the recursion in the case without a way forward ----------
def run_chain(Phi, x0, steps, loss=True):
    q = mp.mpf
    x = q(x0); b = 8 * x; a = 8 * b; y = 8 * a
    def low(u, d): return (mp.exp(-2 * mp.pi / d) if loss else mp.mpf('0.3')) * Phi(u)
    worst = mp.inf
    for k in range(steps):
        s = y - mp.sqrt(y)
        nb = low(b, b / 2)
        worst = min(worst, b / x, a / b, y / a, nb / a)
        if not (x < b < a < y and a < nb): return mp.mpf(0)
        x, y, b, a = Phi(x) + 1, low(s, mp.sqrt(y)) - 1, nb, Phi(a)
    return worst
def check_chain():
    mp.mp.dps = 60; ok = True
    fams = [("200 t", lambda t: 200 * t, 60), ("t^2", lambda t: t**2, 12), ("40 t^1.3", lambda t: 40 * t**mp.mpf('1.3'), 30),
            ("30 t log t", lambda t: 30 * t * mp.log(t), 60),
            ("max of lines", lambda t: max(mp.mpf(200) * t, *[2**j * (t - 4**j) * 200 for j in range(1, 40)]), 25)]
    for name, Phi, st in fams:
        w = min(run_chain(Phi, x0, st) for x0 in (2500, 10**4, 10**7))
        info("Phi = %-13s smallest ratio %.3f (the proof needs 4)" % (name, float(w))); ok &= w >= 4
    bad = run_chain(lambda t: 200 * t, 2500, 60, loss=False)
    info("control: a fixed Harnack loss 0.3 per step destroys the ordering: %s" % (bad < 4))
    return ok and bad < 4

# ---------- CLAIM 1: a finite piece of a slow orbit in two explicit tracts ----------
def slow_orbit(kind, N):
    mp.mp.dps = 60 + 4 * N
    lev = lambda n: 30 + 6 * mp.log(1 + n)
    f = (lambda z: 20 + mp.exp(z)) if kind == 0 else (lambda z: z * mp.exp(z))
    z = mp.mpc(0, lev(N))
    for n in range(N - 1, -1, -1):
        L = lev(n)
        if kind == 0:
            b = mp.log(z - 20); k = mp.floor(mp.sqrt(max(L**2 - b.real**2, 0)) / (2 * mp.pi)); z = b + 2j * mp.pi * k
        else:
            k0 = int(L / (2 * mp.pi)); with_low = mp.workdps(20)
            with with_low: k = min(range(max(1, k0 - 2), k0 + 3), key=lambda k: abs(abs(mp.lambertw(z, k)) - L))
            z = mp.lambertw(z, k)
    R = 5; ok = True; u = z
    for n in range(N + 1):
        ok &= abs(u) <= lev(n) + 8 and abs(u) >= lev(n) - 8
        if n < N: ok &= abs(f(u)) > R; u = f(u)
    return ok, abs(z), abs(u)
def two_tract_orbit(N, leave=None):
    """f = exp(2z)+20exp(z)+exp(-z). On the imaginary axis |f| <= 22, so {|f|>25} has a tract on each side. In x = exp z each
    component of {|x^2+20x+1/x|>25} contains one of the poles 0, infinity, so there are exactly two tracts, D = {Re z>0, |f|>25} is one.
    D holds the critical point with x near -10 and |f| near 100, so D is not logarithmic. Returns (growth bound holds, orbit stays in D)."""
    mp.mp.dps = 60 + 4 * N
    lev = lambda n: 30 + 6 * mp.log(1 + n)
    f = lambda z: mp.exp(2 * z) + 20 * mp.exp(z) + mp.exp(-z)
    z = mp.mpc(3, lev(N))
    for n in range(N - 1, -1, -1):
        roots = sorted(mp.polyroots([1, 20, -z, 1], maxsteps=200, extraprec=200), key=abs)
        big = [x for x in roots if abs(x) > 1]
        x = roots[0] if n == leave else big[n % len(big)]          # use both sheets of the right tract in turn
        b = mp.log(x); k = mp.nint((mp.sqrt(max(lev(n)**2 - b.real**2, 0)) - b.imag) / (2 * mp.pi)); z = b + 2j * mp.pi * k
    bound = inside = True; dev = 0; u = z
    for n in range(N):
        dev = max(dev, abs(abs(u) - lev(n))); bound &= dev <= 8; inside &= u.real > 0 and abs(f(u)) > 25; u = f(u)
    return bool(bound), bool(inside), float(dev)
def check_orbit():
    ok = True
    for kind, name in ((0, "20+exp z"), (1, "z exp z")):
        o, s, e = slow_orbit(kind, 120); ok &= o
        info("%s: 120 steps in {|f|>5} with | |f^n(z)| - 30 - 6 log(1+n) | <= 8: %s, start %.3f, end %.3f" % (name, o, float(s), float(e)))
    b, i, d = two_tract_orbit(60); ok &= b and i
    info("exp(2z)+20exp(z)+exp(-z), two tracts, critical point in the right one: 60 slow steps: %s (largest deviation %.2f), all in the right tract: %s" % (b, d, i))
    b, i, _ = two_tract_orbit(60, leave=30); ok &= b and not i
    info("control: an orbit that visits the left tract once is as slow: %s, and is recognised as leaving the right tract: %s" % (b, not i))
    mp.mp.dps = 50; u = mp.mpc(30); c = 0
    while abs(u) < 200: u = mp.exp(u) + 20; c += 1
    info("control: the orbit of 30 under 20+exp z breaks the same bound after %d step(s)" % c)
    return ok and c <= 2

CHECKS = {
    1: (check_orbit, "illustration only: finite slow orbits in three explicit tracts. Theorem 1 is a statement on all tracts and rests on proof.md alone"),
    2: (check_schottky, "illustration: inequalities behind Theorem 2 hold on 300 random examples. The theorem is proved in proof.md"),
    3: (check_circle, "illustration: preimages counted as Lemma 5 predicts. The lemma is proved in proof.md"),
    4: (check_chain, "illustration: recursion of Lemma 8 run for five growth functions. The lemma is proved in proof.md"),
    5: (check_density, "illustration: density bounds of Lemma 1 sampled. The bound for rho is classical (Hempel, Jenkins), the rest is proved in proof.md")}

if __name__ == "__main__":           # optional arguments: claim numbers, to run single checks
    for n in ([int(a) for a in sys.argv[1:]] or sorted(CHECKS)):
        random.seed(14988 + n); rng = np.random.default_rng(14988 + n)
        report(n, CHECKS[n][0](), CHECKS[n][1])
    good = all(OK.values()); print("ALL CHECKS PASS" if good else "SOME CHECK FAILS"); sys.exit(0 if good else 1)
