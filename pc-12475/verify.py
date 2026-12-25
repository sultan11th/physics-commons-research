#!/usr/bin/env python3
"""Checks for the large-period residual of truncated caustic lifts near a circle.
Run:  python3 -I verify.py        (needs mpmath and numpy, one core, about a minute)
      python3 -I verify.py 2 4    (only the listed claims)

The theorems are proved in proof.md. This program tests every identity and inequality used there, with 130 digits,
and evaluates the residual directly from its definition for families where the proposed bound fails.
Nothing here is used as a step of a proof. The constants c, q_0, a_1 of Theorem 2 are not explicit, so a program with
finite q cannot test the theorems themselves. It tests their ingredients and shows the effect at finite q.
"""
import random
import sys
import numpy as np
import mpmath as mp

mp.mp.dps = 130
mpf = mp.mpf
PI = mp.pi
vsin = np.vectorize(mp.sin, otypes=[object])
vcos = np.vectorize(mp.cos, otypes=[object])
OK = {}


def check(claim, name, cond, info=""):
    OK.setdefault(claim, []).append(bool(cond))
    print("   [%s] %s %s" % ("ok" if cond else "BAD", name, info), flush=True)


def f(x, d=4):
    return mp.nstr(x, d)


# ---------------------------------------------------------------- power series in eps, one row per order
def s_mul(a, b):
    K = len(a)
    out = np.empty_like(a)
    for k in range(K):
        out[k] = sum(a[j] * b[k - j] for j in range(k + 1))
    return out


def s_cos_sin(v):
    """cos and sin of a series v (rows are orders, columns are points of the orbit)."""
    K = len(v)
    c, s = np.empty_like(v), np.empty_like(v)
    c[0], s[0] = vcos(v[0]), vsin(v[0])
    for k in range(1, K):
        c[k] = -sum(j * v[j] * s[k - j] for j in range(1, k + 1)) / k
        s[k] = sum(j * v[j] * c[k - j] for j in range(1, k + 1)) / k
    return c, s


def s_sqrt(a):
    K = len(a)
    r = np.empty_like(a)
    r[0] = np.array([mp.sqrt(z) for z in a[0]], dtype=object)
    for k in range(1, K):
        r[k] = (a[k] - sum(r[j] * r[k - j] for j in range(1, k))) / (2 * r[0])
    return r


def s_div(a, b):
    K = len(a)
    r = np.empty_like(a)
    for k in range(K):
        r[k] = (a[k] - sum(r[j] * b[k - j] for j in range(k))) / b[0]
    return r


class Ellipse:
    """h = sqrt(1 + M eps cos 2 psi)"""

    def __init__(self, M):
        self.M = mpf(M)

    def series(self, psi):
        c, s = s_cos_sin(2 * psi)
        g = np.empty_like(c)
        g[0] = c[0] * 0 + 1
        g[1:] = self.M * c[:-1]
        h = s_sqrt(g)
        num = np.empty_like(c)
        num[0] = c[0] * 0
        num[1:] = -self.M * s[:-1]
        return h, s_div(num, h)

    def value(self, psi, eps):
        a = self.M * eps
        h = mp.sqrt(1 + a * mp.cos(2 * psi))
        return h, -a * mp.sin(2 * psi) / h

    def curv(self, psi, eps):
        a = self.M * eps
        return (1 - a * a) / (1 + a * mp.cos(2 * psi)) ** mpf(1.5)


class Harmonics:
    """h = 1 + sum_k eps^k (sum over (l, A, B) in terms[k] of A cos(l psi) + B sin(l psi))"""

    def __init__(self, terms):
        self.terms = terms

    def series(self, psi):
        K = len(psi)
        h, dh = psi * 0, psi * 0
        h[0] = h[0] + 1
        cache = {}
        for k, lst in self.terms.items():
            if k >= K:
                continue
            for l, A, B in lst:
                if l not in cache:
                    cache[l] = s_cos_sin(l * psi)
                c, s = cache[l]
                h[k:] += (A * c + B * s)[:K - k]
                dh[k:] += (l * (B * c - A * s))[:K - k]
        return h, dh

    def value(self, psi, eps):
        h, dh = mpf(1), mpf(0)
        for k, lst in self.terms.items():
            for l, A, B in lst:
                c, s = mp.cos(l * psi), mp.sin(l * psi)
                h += eps ** k * (A * c + B * s)
                dh += eps ** k * l * (B * c - A * s)
        return h, dh


# ---------------------------------------------------------------- the truncated lift from its definition
def lift_coeffs(fam, p, q, chi, t0):
    """phi_k on the orbit t0 + j omega, j = 0..q-1, for k < chi.
    Zero qZ-modes means zero average over each orbit, so the recursion closes on one orbit.
    Returns the array and the largest orbit sum of E_k (it must vanish, this is solvability)."""
    om = 2 * PI * p / q
    s = mp.sin(om / 2)
    t = np.array([t0 + j * om for j in range(q)], dtype=object)
    phi = np.empty((chi, q), dtype=object)
    phi[:] = mpf(0)
    phi[0] = t - om / 2
    worst = mpf(0)
    for k in range(1, chi):
        ph = phi[:k + 1]
        nx = np.roll(ph, -1, axis=1).copy()
        nx[0] = ph[0] + om
        psi, th = (nx + ph) / 2, (nx - ph) / 2
        h, dh = fam.series(psi)
        ct, st = s_cos_sin(th)
        A = sum(dh[j] * st[k - j] for j in range(k + 1))
        B = sum(h[j] * ct[k - j] for j in range(k + 1))
        E = np.roll(A, -1) + A - np.roll(B, -1) + B
        worst = max(worst, abs(sum(E)) / (1 + max(abs(E))))
        # (s/2) delta^2 phi_k = -E_k
        g = -2 * E / s
        for _ in range(2):
            acc = [mpf(0)]
            for z in g[:-1]:
                acc.append(acc[-1] + z)
            g = np.array(acc, dtype=object)
            g = g - sum(g) / q
        phi[k] = g
    return phi, worst


def residual(fam, eps, om, ph):
    """max |E| over the orbit, straight from A and B. ph holds phi(t0 + j omega)."""
    q = len(ph)
    A, B = [], []
    for j in range(q):
        a, b = ph[j], ph[(j + 1) % q] + (2 * PI * round(om * q / (2 * PI)) if j == q - 1 else 0)
        psi, th = (a + b) / 2, (b - a) / 2
        h, dh = fam.value(psi, eps)
        A.append(dh * mp.sin(th))
        B.append(h * mp.cos(th))
    return [A[(j + 1) % q] + A[j] - B[(j + 1) % q] + B[j] for j in range(q)]


def sup_from_definition(fam, p, q, chi, eps, starts=3):
    om = 2 * PI * p / q
    best, solv = mpf(0), mpf(0)
    for i in range(starts):
        t0 = 2 * PI * (i + mpf(1) / 3) / (q * starts)
        phi, w = lift_coeffs(fam, p, q, chi, t0)
        val = [sum(phi[k][j] * eps ** k for k in range(chi)) for j in range(q)]
        best = max(best, max(abs(e) for e in residual(fam, eps, om, val)))
        solv = max(solv, w)
    assert best > mpf(10) ** (25 - mp.mp.dps), "residual is at the rounding level, raise the precision"
    return best, solv


# ---------------------------------------------------------------- ellipse in closed form
def a_of_Q(Q, om):
    def P(Q):
        z = om / 2
        t0 = 1 + 2 * sum(Q ** (j * j) for j in range(1, 24))
        tz = 1 + 2 * sum(Q ** (j * j) * mp.cos(2 * j * z) for j in range(1, 24))
        return (t0 * tz) ** 2
    u, v = P(Q), P(-Q)
    return (u - v) / (u + v)


def nome(a, om):
    Q1 = 1 / (8 * mp.cos(om / 2) ** 2)
    return mp.findroot(lambda Q: a_of_Q(Q, om) - a, (Q1 * a, Q1 * a * mpf("1.01")), tol=mpf(10) ** (-2 * mp.mp.dps + 20),
                       maxsteps=80)


def mode_series(m, om, N):
    """Taylor coefficients in a, orders < N, of 2Q^m/(m(1+Q^{2m})), from the inverse series of a(Q)."""
    return MODES[(m, N, mp.nstr(om, 30))]


MODES = {}


def prepare_modes(om, N):
    """Truncated power series arithmetic: a(Q), its inverse Q(a), and all modes m < N."""
    key = mp.nstr(om, 30)
    if (1, N, key) in MODES:
        return

    def mul(x, y):
        z = [mpf(0)] * N
        for i, xi in enumerate(x):
            if xi:
                for j in range(N - i):
                    if y[j]:
                        z[i + j] += xi * y[j]
        return z
    c = [mp.cos(j * om) for j in range(N + 1)]
    t0, tz = [mpf(0)] * N, [mpf(0)] * N
    t0[0] = tz[0] = mpf(1)
    j = 1
    while j * j < N:
        t0[j * j], tz[j * j] = mpf(2), 2 * c[j]
        j += 1
    P = mul(t0, tz)
    P = mul(P, P)
    odd = [P[i] if i % 2 else mpf(0) for i in range(N)]
    even = [P[i] if i % 2 == 0 else mpf(0) for i in range(N)]
    inv = [mpf(0)] * N
    inv[0] = 1 / even[0]
    for k in range(1, N):
        inv[k] = -sum(even[i] * inv[k - i] for i in range(1, k + 1)) * inv[0]
    a = mul(odd, inv)                      # a = a1 Q + a3 Q^3 + ...
    # Lagrange inversion: [a^k] Q^m = (m/k) [Q^(k-m)] (Q/a(Q))^k
    b = a[1:] + [mpf(0)]
    rec = [mpf(0)] * N
    rec[0] = 1 / b[0]
    for k in range(1, N):
        rec[k] = -sum(b[i] * rec[k - i] for i in range(1, k + 1)) * rec[0]
    Qpow = [[mpf(0)] * N for _ in range(N)]
    pw = [mpf(1)] + [mpf(0)] * (N - 1)
    for k in range(1, N):
        pw = mul(pw, rec)
        for m in range(1, k + 1):
            Qpow[m][k] = pw[k - m] * m / k
    for m in range(1, N):
        co = [mpf(0)] * N
        r = 0
        while m * (2 * r + 1) < N:
            for k in range(N):
                co[k] += (-1) ** r * Qpow[m * (2 * r + 1)][k]
            r += 1
        MODES[(m, N, key)] = [2 * z / m for z in co]


def ellipse_lift(a, om, x, N=None):
    """Exact lift Phi (N None) or its Taylor truncation at order N-1 in a, at the point x = t - omega/2."""
    if N is None:
        Q = nome(a, om)
        M = 1
        while abs(Q) ** M > mpf(10) ** (-mp.mp.dps - 5):
            M += 1
        return x + sum(2 * Q ** m / (m * (1 + Q ** (2 * m))) * mp.sin(2 * m * x) for m in range(1, M))
    prepare_modes(om, N)
    out = x
    for m in range(1, N):
        co = mode_series(m, om, N)
        out += sum(co[k] * a ** k for k in range(m, N)) * mp.sin(2 * m * x)
    return out


def ellipse_sup(a, p, q, N, starts=2):
    om = 2 * PI * p / q
    E = Ellipse(1)
    best = mpf(0)
    for i in range(starts):
        t0 = 2 * PI * (i + mpf(1) / 3) / (q * starts)
        ph = [ellipse_lift(a, om, t0 + j * om - om / 2, N) for j in range(q)]
        best = max(best, max(abs(e) for e in residual(E, a, om, ph)))
    assert best > mpf(10) ** (25 - mp.mp.dps), "residual is at the rounding level, raise the precision"
    return best


def Q1(p, q):
    return 1 / (8 * mp.cos(PI * p / q) ** 2)


# ================================================================ CLAIM 4
def claim4(rng):
    print("CLAIM 4 tests: typical families, every degree n")
    # (a) the lower bound |W| >= 4 on the box of the proof
    worst = mpf(100)
    for q in list(range(4, 40)) + [100, 1000, 10 ** 5]:
        for w0 in (-1, 0, 1):
            for w1 in (-1, 0, 1):
                a, b = mpf(w0) / 40, mpf(w1) / 40
                om = 2 * PI / q
                t0, t1 = om * (mpf(1) / 2 + a), om * (mpf(1) / 2 + b)
                z = PI / 2 / q
                W = 0
                for (ps, th, sg) in ((z - t0, t0, 1), (z + t1, t1, -1)):
                    W += -q * mp.sin(q * ps) * mp.sin(th) + sg * mp.cos(q * ps) * mp.cos(th)
                worst = min(worst, W)
    check(4, "W(t*) >= 4 at the corners and centre of the box |w| <= 1/40", worst >= 4, "min %s" % f(worst))
    # (b) E is affine in the coefficient of order chi, with slope eps^chi W, for random families
    for n in (1, 2, 3):
        q = 6 * n if n < 3 else 12
        chi = q // n
        M = 2
        terms = {k: [(n * k, mpf(rng.uniform(-1, 1)) * M ** k, mpf(0))] for k in range(1, chi)}
        if n > 1:
            terms[1].append((1, mpf(rng.uniform(-1, 1)), mpf(rng.uniform(-1, 1))))
        eps, t0, om = mpf("0.004"), mpf("0.123"), 2 * PI / q
        phi, solv = lift_coeffs(Harmonics(terms), 1, q, chi, t0)
        val = [sum(phi[k][j] * eps ** k for k in range(chi)) for j in range(q)]
        res = []
        for c in (0, 1, 5):
            tt = dict(terms)
            tt[chi] = [(q, mpf(c), mpf(0))]
            res.append(residual(Harmonics(tt), eps, om, val))
        W = [(res[1][j] - res[0][j]) / eps ** chi for j in range(q)]
        aff = max(abs(res[2][j] - res[0][j] - 5 * eps ** chi * W[j]) / eps ** chi for j in range(q))
        # W from the formula of the proof
        d = mpf(0)
        for j in range(q):
            v = [val[j], val[(j + 1) % q] + (2 * PI if j + 1 >= q else 0), val[(j + 2) % q] + (2 * PI if j + 2 >= q else 0)]
            w = 0
            for (x, y, sg) in ((v[0], v[1], 1), (v[1], v[2], -1)):
                ps, th = (x + y) / 2, (y - x) / 2
                w += -q * mp.sin(q * ps) * mp.sin(th) + sg * mp.cos(q * ps) * mp.cos(th)
            d = max(d, abs(w - W[j]))
        check(4, "n=%d q=%d: E affine in c_chi with slope eps^chi W" % (n, q), aff < 1e-30 and d < 1e-30 and solv < 1e-40,
              "errors %s %s" % (f(aff), f(d)))
    # (c) samples: random families with |c_k| <= M^k, M = 3, compared with the proposed bound |eps|^{q/n}
    eps = mpf("0.002")
    for n, qs in ((2, (12, 20, 28)), (3, (12, 24, 36))):
        rat = []
        for q in qs:
            chi = q // n
            terms = {k: [(n * k, mpf(rng.uniform(-1, 1)) * 3 ** k, mpf(0))] for k in range(1, chi + 6)}
            sup, _ = sup_from_definition(Harmonics(terms), 1, q, chi, eps, 4)
            rat.append((sup / eps ** (mpf(q) / n), 4 * mpf(3) ** chi / q ** 2))
        check(4, "n=%d random sample, M=3, q=%s: sup|E|/eps^(q/n) exceeds 4 M^(q/n)/q^2" % (n, qs),
              all(x > y for x, y in rat), " ".join(f(x) for x, _ in rat))


# ================================================================ CLAIM 3
def claim3(_rng):
    print("CLAIM 3 tests: ellipse family sqrt(1+16 eps cos 2 psi), p=1")
    for eps in (mpf("0.005"), mpf("-0.001")):
        rows = []
        for q in (16, 24, 32, 40, 48, 56, 64, 72):
            sup = ellipse_sup(16 * eps, 1, q, q // 2, 8)
            rows.append((q, sup / abs(eps) ** (q // 2), sup * mpf(q) ** 4 / (Q1(1, q) * 16 * abs(eps)) ** (q // 2)))
        check(3, "eps=%s: ratio sup|E|/|eps|^(q/2) grows" % f(eps), all(100 * rows[i][1] < rows[i + 1][1] < 10 ** 6 * rows[i][1] for i in range(7)),
              " ".join("q=%d:%s" % (q, f(r)) for q, r, _ in rows))
        check(3, "eps=%s: q^4 sup|E| / (2|eps|/cos^2(pi/q))^(q/2) stays above 1" % f(eps), min(r[2] for r in rows) > 1,
              "min %s" % f(min(r[2] for r in rows)))
    for q in (16, 24, 32):
        d, solv = sup_from_definition(Ellipse(16), 1, q, q // 2, mpf("0.005"), 2)
        c = ellipse_sup(mpf("0.08"), 1, q, q // 2)
        check(3, "q=%d: recursion from the definition agrees with the closed form" % q, abs(d / c - 1) < 1e-20,
              "sup %s, relative difference %s" % (f(d), f(abs(d / c - 1))))
    # the mode 2m, m = N-2, of Phi minus its truncation: |d_m| >= |beta| a^2 y^m / (4m), y = max(|Q|, Q1|a|)
    ok = True
    for a in (mpf("0.08"), mpf("-0.03"), mpf("0.01")):
        for p, q in ((1, 12), (1, 40), (1, 200), (1, 1000), (2, 51), (9, 20), (21, 50), (171, 400)):
            N = (q + 1) // 2
            m, om = N - 2, 2 * PI * p / q
            c, Q, q1 = mp.cos(om), nome(a / 4, om), Q1(p, q)
            aa = a / 4
            beta = (1 + 3 * c + c * c) / (4 * (1 + c) ** 2)
            d = 2 * (Q ** m / (1 + Q ** (2 * m)) - (q1 * aa) ** m) / m
            ok &= abs(d) >= abs(beta) * aa ** 2 / (4 * m) * max(abs(Q), q1 * abs(aa)) ** m
    check(3, "mode inequality of the proof, q up to 1000", ok)
    # n = 3 for the same family: chi = ceil(q/3)
    r = []
    for q in (24, 48, 72):
        N = -(-q // 3)
        r.append(ellipse_sup(mpf("0.08"), 1, q, N) / mpf("0.005") ** N)
    check(3, "same family with n=3, eps=0.005, q=24,48,72: ratio grows", r[0] > 100 and r[1] > 100 * r[0] and r[2] > 100 * r[1],
          " ".join(f(x) for x in r))
    # negative control: M = 1, p = 1 must not be flagged
    r = [ellipse_sup(mpf("0.02"), 1, q, q // 2) / mpf("0.02") ** (q // 2) for q in (16, 32, 48)]
    check(3, "negative control: M=1, p=1 shows no violation", max(r) < 1, " ".join(f(x) for x in r))
    # translated ellipse, odd q allowed
    class Tr(Ellipse):
        def series(self, psi):
            h, dh = Ellipse.series(self, psi)
            c, s = s_cos_sin(psi)
            h[1:] = h[1:] + c[:-1]
            dh[1:] = dh[1:] - s[:-1]
            return h, dh

        def value(self, psi, eps):
            h, dh = Ellipse.value(self, psi, eps)
            return h + eps * mp.cos(psi), dh - eps * mp.sin(psi)
    for q in (15, 17, 20):
        chi = (q + 1) // 2
        d, solv = sup_from_definition(Tr(16), 1, q, chi, mpf("0.005"), 2)
        c = ellipse_sup(mpf("0.08"), 1, q, chi)
        check(3, "q=%d translated ellipse (no central symmetry): same residual" % q, abs(d / c - 1) < 1e-20,
              "ratio to eps^(q/2): %s" % f(d / mpf("0.005") ** (mpf(q) / 2)))


# ================================================================ CLAIM 1
def claim1(_rng):
    print("CLAIM 1 tests: unscaled ellipse sqrt(1+eps cos 2 psi), rotation numbers near 1/2")
    eps = mpf("0.002")
    for pq in (((7, 16), (11, 26), (17, 40), (27, 64)), ((9, 20), (13, 28), (19, 42), (29, 64))):
        rat, low = [], []
        for p, q in pq:
            sup = ellipse_sup(eps, p, q, q // 2)
            rat.append(sup / eps ** (q // 2))
            low.append(sup * mpf(q) ** 4 / (Q1(p, q) * eps) ** (q // 2))
        check(1, "p/q in %s: lower bound of the theorem with constant 1" % (["%d/%d" % x for x in pq],), min(low) > 1,
              "ratios " + " ".join(f(x) for x in rat))
    check(1, "ratio at 29/64 is above 1e20 with M=1", rat[-1] > mpf(10) ** 20, f(rat[-1]))
    d, _ = sup_from_definition(Ellipse(1), 11, 26, 13, eps, 2)
    c = ellipse_sup(eps, 11, 26, 13)
    check(1, "11/26: recursion from the definition agrees with the closed form", abs(d / c - 1) < 1e-20, f(abs(d / c - 1)))
    check(1, "threshold 8 cos^2(pi rho) = 1 lies in (0.3849, 0.3850)",
          8 * mp.cos(PI * mpf("0.3849")) ** 2 > 1 > 8 * mp.cos(PI * mpf("0.3850")) ** 2)


# ================================================================ CLAIM 2
def fourier_l1(rows, G):
    """Fourier l1 norms of real trigonometric polynomials of degree < G/2, from G equispaced samples per row."""
    cs = [mp.cos(2 * PI * j / G) for j in range(G)]
    sn = [mp.sin(2 * PI * j / G) for j in range(G)]
    out = []
    for f_ in rows:
        tot = abs(sum(f_)) / G
        for l in range(1, (G + 1) // 2):
            idx = [(l * j) % G for j in range(G)]
            a = sum(x * cs[i] for x, i in zip(f_, idx))
            b = sum(x * sn[i] for x, i in zip(f_, idx))
            tot += 2 * mp.sqrt(a * a + b * b) / G
        out.append(tot)
    return out


def majorant(D, n, p, W, r):
    """The function F(r, W) of the proof. D[k] bounds the l1 norm of h_k + h_k''."""
    e1 = sum(d * r ** k * mp.exp(n * k * PI * p * W) for k, d in D.items())
    e2 = sum(n * k * d * r ** k * mp.exp(n * k * PI * (p + 1) * W) for k, d in D.items())
    H = mpf(1) / 2 + W
    G = 2 * H ** 3 * mp.cosh(PI * H) * e2
    C = H ** 2 * mp.cosh(PI * H)
    return PI / 2 * (PI * p / 2 * G + e1 * C + W ** 2 * mp.exp(PI * W))


def claim2(rng):
    print("CLAIM 2 tests: corrected bound C1 omega^2 (|eps|/r)^chi")
    print("   (D_k is the exact l1 norm of h_k + h_k'', which is at most the D_k of the proof. r is the first admissible")
    print("    value in a search with steps of factor 0.9, not the largest admissible value.)")
    W = mpf(1) / 40
    fams = [("cos 3 psi", 3, {1: [(3, mpf(1), mpf(0))]}),
            ("random, n=2", 2, {k: [(l, mpf(rng.uniform(-1, 1)), mpf(rng.uniform(-1, 1))) for l in range(1, 2 * k + 1)]
                                for k in range(1, 4)})]
    for name, n, terms in fams:
        D = {k: sum(abs(1 - l * l) * mp.sqrt(A * A + B * B) for l, A, B in lst) for k, lst in terms.items()}
        for p in (1, 2):
            r = mpf(1)
            while majorant(D, n, p, W, r) > W:
                r *= mpf("0.9")
            H = mpf(1) / 2 + W
            C1 = (1 + sum(d * r ** k * mp.exp(n * k * PI * (p + 1) * W) for k, d in D.items())) * H ** 2 * mp.cosh(PI * H)
            good, wm = True, mpf(0)
            for q in (9, 15, 21, 27):
                om = 2 * PI * p / q
                chi = -(-q // n)
                # w_k has degree <= n k < q, so S = 3 orbits give G = 3q samples on an equispaced grid
                S, G = 3, 3 * q
                grid = np.empty((chi - 1, G), dtype=object)
                solv = mpf(0)
                for i in range(S):
                    t0 = 2 * PI * i / G
                    ph_i, so = lift_coeffs(Harmonics(terms), p, q, chi, t0)
                    solv = max(solv, so)
                    w = (np.roll(ph_i[1:], -1, axis=1) - ph_i[1:]) / (2 * om)
                    for j in range(q):
                        grid[:, (i + S * p * j) % G] = w[:, j]
                    if i == 1:
                        phi = ph_i
                l1 = fourier_l1(grid, G)
                pointwise = max(sum(abs(grid[k - 1][j]) * r ** k for k in range(1, chi)) for j in range(G))
                tot = sum(l1[k - 1] * r ** k for k in range(1, chi))
                good &= pointwise <= tot
                wm = max(wm, tot)
                good &= tot <= W and solv < 1e-40
                for eps in (r / 2, -r / 3):
                    val = [sum(phi[k][j] * eps ** k for k in range(chi)) for j in range(q)]
                    sup = max(abs(e) for e in residual(Harmonics(terms), eps, om, val))
                    good &= sup <= C1 * om ** 2 * (abs(eps) / r) ** chi
            check(2, "%s, p=%d: explicit r=%s, C1=%s, bound holds for q=9..27" % (name, p, f(r), f(C1)), good,
                  "sum r^k ||w_k|| (Fourier l1) <= %s (allowed 0.025)" % f(wm))
    # norm of P = omega/delta outside qZ
    ok = True
    for q in range(3, 80):
        for p in range(1, (q + 1) // 2):
            if mp.libmp.gcd(p, q) == 1:
                m = max(float(PI * p / q) / abs(np.sin(np.pi * ((p * l) % q) / q)) for l in range(1, q))
                ok &= m <= np.pi * p / 2 + 1e-9
    check(2, "omega/|exp(i l omega)-1| <= pi p/2 for q < 80, all p, all l", ok)


# ================================================================ CLAIM 5
def claim5(rng):
    print("CLAIM 5 tests: exact identities")
    # E = int R(z+s) sin s ds and delta Y = 2E + 2 int R'(z+s)(1-cos s) ds for arbitrary three angles
    w1 = w2 = mpf(0)
    for _ in range(12):
        T = [(l, mpf(rng.uniform(-.1, .1)), mpf(rng.uniform(-.1, .1))) for l in range(1, 6)]
        H = Harmonics({1: T})
        R = lambda x: 1 + sum((1 - l * l) * (A * mp.cos(l * x) + B * mp.sin(l * x)) for l, A, B in T)
        dR = lambda x: sum((1 - l * l) * l * (B * mp.cos(l * x) - A * mp.sin(l * x)) for l, A, B in T)
        t0, t1, z = [mpf(rng.uniform(0.1, 1.4)) for _ in range(2)] + [mpf(rng.uniform(0, 6))]
        (h0, d0), (h1, d1) = H.value(z - t0, mpf(1)), H.value(z + t1, mpf(1))
        E = d1 * mp.sin(t1) + d0 * mp.sin(t0) - h1 * mp.cos(t1) + h0 * mp.cos(t0)
        I1 = mp.quad(lambda s: R(z + s) * mp.sin(s), [-t0, 0, t1])
        I2 = mp.quad(lambda s: dR(z + s) * (1 - mp.cos(s)), [-t0, 0, t1])
        dY = 2 * R(z + t1) * (1 - mp.cos(t1)) - 2 * R(z - t0) * (1 - mp.cos(t0))
        w1, w2 = max(w1, abs(E - I1)), max(w2, abs(dY - 2 * E - 2 * I2))
    check(5, "E = int R sin and delta Y identity, random data", w1 < 1e-40 and w2 < 1e-40, "%s %s" % (f(w1), f(w2)))
    # exact ellipse lift
    E = Ellipse(1)
    w = mpf(0)
    for a, p, q in ((mpf("0.1"), 1, 7), (mpf("-0.2"), 1, 30), (mpf("0.05"), 2, 5), (mpf("0.01"), 9, 20), (mpf("0.3"), 1, 9)):
        om = 2 * PI * p / q
        w = max(w, max(abs(e) for e in residual(E, a, om, [ellipse_lift(a, om, mpf("0.3") + j * om) for j in range(q)])))
    check(5, "exact ellipse lift has zero residual", w < 1e-50, f(w))
    a, om = mpf("0.1"), 2 * PI / 7
    Q = nome(a, om) * mpf("1.001")
    ph = [x + sum(2 * Q ** m / (m * (1 + Q ** (2 * m))) * mp.sin(2 * m * x) for m in range(1, 60))
          for x in [mpf("0.3") + j * om for j in range(7)]]
    bad = max(abs(e) for e in residual(E, a, om, ph))
    check(5, "negative control: nome changed by 0.1 percent gives a residual", bad > 1e-7, f(bad))
    # Q = Q1 a (1 + beta a^2 + O(a^4))
    ok = True
    for x in (mpf("0.01"), mpf("0.1"), mpf("0.2"), mpf("0.3"), mpf("0.35"), mpf("0.42"), mpf("0.45")):
        om = 2 * PI * x
        c = mp.cos(om)
        beta = (1 + 3 * c + c * c) / (4 * (1 + c) ** 2)
        a = mpf("1e-5")
        b = (nome(a, om) / (a / (8 * mp.cos(om / 2) ** 2)) - 1) / a ** 2
        ok &= abs(b - beta) < 1e-5
    check(5, "Q/(Q1 a) = 1 + beta a^2 + ..., beta = (1+3c+c^2)/(4(1+c)^2)", ok)
    # linear part of the residual: Phi'(t+w) L[Phi' v] = delta(b delta v), b = S_12 Phi'(t) Phi'(t+w)
    a, om, x = mpf("0.1"), 2 * PI / 9, mpf("0.7")
    ex = lambda z: ellipse_lift(a, om, z)
    X = [ex(x + j * om) for j in range(3)]
    dX = [mp.diff(ex, x + j * om) for j in range(3)]
    v = [mpf("0.3"), mpf("-0.8"), mpf("0.45")]

    def EE(h):
        Y = [X[j] + h * dX[j] * v[j] for j in range(3)]
        out = 0
        for (u0, u1, sg) in ((Y[0], Y[1], 1), (Y[1], Y[2], -1)):
            hh, dh = E.value((u0 + u1) / 2, a)
            out += dh * mp.sin((u1 - u0) / 2) + sg * hh * mp.cos((u1 - u0) / 2)
        return out
    b = [E.curv((X[j] + X[j + 1]) / 2, a) * mp.sin((X[j + 1] - X[j]) / 2) / 2 * dX[j] * dX[j + 1] for j in (0, 1)]
    err = abs(dX[1] * mp.diff(EE, 0) - (b[1] * (v[2] - v[1]) - b[0] * (v[1] - v[0])))
    check(5, "linear part in divergence form", err < 1e-30, f(err))
    x0, x1 = mpf("0.4"), mpf("1.1")
    S = lambda x, y: 2 * E.value((x + y) / 2, a)[0] * mp.sin((y - x) / 2)
    a = mpf("0.1")
    lhs = mp.diff(S, (x0, x1), (1, 1))
    rhs = E.curv((x0 + x1) / 2, a) * mp.sin((x1 - x0) / 2) / 2
    check(5, "S_12 = R(psi) sin(theta)/2", abs(lhs - rhs) < 1e-15, f(abs(lhs - rhs)))


def main():
    print("python %s, numpy %s, mpmath %s, %d digits" % (sys.version.split()[0], np.__version__, mp.__version__, mp.mp.dps))
    want = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5]
    for c, fun, seed in ((1, claim1, 3), (2, claim2, 4), (3, claim3, 2), (4, claim4, 1), (5, claim5, 5)):
        if c in want:
            fun(random.Random(12475 + seed))
    text = {1: "the unscaled ellipse violates the bound for p/q near 1/2, no constant is uniform in p (Theorem 2 ii, iii)",
            2: "the corrected bound C1 omega^2 (|eps|/r)^chi holds for every family at fixed p (Theorem 3)",
            3: "ellipses sqrt(1+M eps cos 2 psi), M > 8, p = 1, violate the bound at every small eps (Theorem 2 i)",
            4: "typical families of every degree n violate the bound (Theorem 1)",
            5: "the exact identities behind the three theorems"}
    print("The theorems are proved in proof.md. The CLAIM lines test their ingredients and finite q only.")
    good = True
    for c in want:
        res = all(OK[c])
        good &= res
        print("CLAIM %d: %s  %s [%d checks]" % (c, "PASS" if res else "FAIL", text[c], len(OK[c])))
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
