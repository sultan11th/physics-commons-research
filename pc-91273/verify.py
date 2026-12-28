#!/usr/bin/env python3
"""Checker for proof.md. Run: python3 -I verify.py   (needs numpy and mpmath)
Optional: --jobs 7 runs the seven sections in parallel with the same output.

What is rigorous here: every numerical constant used in the proof is tested with
outward rounded interval arithmetic (mpmath.iv) or exact fractions, and the
lower-bound pairs are tested in exact arithmetic for the listed N.
What is a test only: the lemmas are exercised on random instances by code that
does not follow the proof. The analytic argument itself is in proof.md.
"""
import contextlib, io, math, multiprocessing, random, sys
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
from mpmath import iv

mp.mp.dps = 50
iv.dps = 40
results, ctrl = {}, []
def ok(claim, name, cond):
    cond = bool(cond)
    results.setdefault(claim, []).append(cond)
    print("   [%s] %s" % ("ok" if cond else "FAILED", name))
    return cond
def le(a, b):            # certain inequality between intervals or numbers
    a, b = iv.mpf(a), iv.mpf(b)
    return a.b <= b.a
def up(x, d=0):          # upper endpoint, rounded up, as text
    q = 10**d; return "%.*f" % (d, float(mp.ceil(mp.make_mpf(iv.mpf(x)._mpi_[1]) * q) / q))
def lt(a, b):
    a, b = iv.mpf(a), iv.mpf(b)
    return a.b < b.a
D = lambda s: iv.mpf(s)  # decimal string to enclosing interval
PI = iv.pi
R0 = iv.mpf(1) / 200
ETA = D('1e-7')

# ---------------------------------------------------------------- power series
def moments(at, n):
    return [sum(w * x**j for x, w in at) for j in range(n + 1)]
def series_XY(m):        # phi = X + iY, real coefficients of X and Y
    X, Y, f = [], [], 1
    for j, mj in enumerate(m):
        if j: f *= j
        c = mj / f
        r = j % 4        # (-i)^j = 1, -i, -1, i
        X.append(c if r == 0 else -c if r == 2 else 0 * c)
        Y.append(-c if r == 1 else c if r == 3 else 0 * c)
    return X, Y
def mul(a, b, n):
    c = [0 * a[0]] * (n + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(min(len(b), n + 1 - i)):
                if b[j]: c[i + j] += x * b[j]
    return c
FAC = [1]
for _i in range(1, 400): FAC.append(FAC[-1] * _i)
def dia(a, b, n):        # (h<>k)(t) = int_0^1 h(st) k((1-s)t) ds
    c = [0 * a[0]] * (n + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(min(len(b), n + 1 - i)):
                if b[j]: c[i + j] += x * b[j] * FAC[i] * FAC[j] / FAC[i + j + 1]
    return c
def Jop(a): return [x / (j + 1) for j, x in enumerate(a)]
def add(*fs): return [sum(z) for z in zip(*fs)]
def sc(c, a): return [c * x for x in a]
def cdia(p, q, n):       # complex pairs (re, im)
    return (add(dia(p[0], q[0], n), sc(-1, dia(p[1], q[1], n))),
            add(dia(p[0], q[1], n), dia(p[1], q[0], n)))
def field(at, n):
    """Taylor coefficients (real part, imaginary part) of B through degree n.
    The t^n coefficient of the k-fold convolution is (-i)^(n-k+1) S/n!, where S is the coefficient
    of z^(n-k+1) in (sum m_j z^j)^k (section 3 of proof.md)."""
    m = moments(at, n); den = 1
    for c in m: den = den * c.denominator // math.gcd(den, c.denominator)
    a = [int(c * den) for c in m]                   # integers over a common denominator
    re, im, P, dk = [Fr(0)] * (n + 1), [Fr(0)] * (n + 1), a[:], den
    for k in range(1, n + 2):
        for d in range(n + 2 - k):                  # degree d + k - 1 in t
            c = Fr((-1)**(k - 1) * P[d], dk * FAC[k] * FAC[d + k - 1])
            if d % 4 == 0: re[d + k - 1] += c
            elif d % 4 == 1: im[d + k - 1] -= c
            elif d % 4 == 2: re[d + k - 1] -= c
            else: im[d + k - 1] += c
        P = [sum(P[i] * a[d - i] for i in range(d + 1)) for d in range(n + 1 - k)]; dk *= den
    return re, im
def intensity(at, n):
    re, im = field(at, n)
    return add(mul(re, re, n), mul(im, im, n))
def pieces(p, q, n):
    Xm, Ym = series_XY(moments(p, n)); Xn, Yn = series_XY(moments(q, n))
    e = add(Xm, sc(-1, Xn)); u = add(Ym, sc(-1, Yn)); v = add(Ym, Yn)
    dI = add(intensity(p, n), sc(-1, intensity(q, n)))
    A = [c if j % 2 == 0 else 0 * c for j, c in enumerate(dI)]
    C1 = [dI[j + 1] if j % 2 == 0 else 0 * dI[0] for j in range(n)] + [0 * dI[0]]
    C2 = add(C1, sc(Fr(1, 2), A) if isinstance(A[0], Fr) else sc(mp.mpf(1) / 2, A), Jop(A))
    return e, u, v, dI, A, C1, C2
def bform(u, v, n):
    half = Fr(1, 2) if isinstance(u[0], Fr) else mp.mpf(1) / 2
    uv = mul(u, v, n)
    return add(sc(half, uv), Jop(uv), dia(u, v, n), sc(-1, mul(u, Jop(v), n)), sc(-1, mul(v, Jop(u), n)))
def b_rs(r, s):
    return Fr(1, 2) + Fr(1, r + s + 1) + Fr(FAC[r] * FAC[s], FAC[r + s + 1]) - Fr(1, r + 1) - Fr(1, s + 1)
def ev(a, t):
    s = mp.mpc(0)
    for c in reversed(a): s = s * t + c
    return s
def random_spectrum(k):
    xs = [Fr(rng.randint(-60, 60), 60) for _ in range(k)]
    ws = [rng.randint(1, 20) for _ in range(k)]
    W = sum(ws); mean = sum(w * x for w, x in zip(ws, xs)) / W
    xs = [(x - mean) / 2 for x in xs]
    return [(x, Fr(w, W)) for x, w in zip(xs, ws)]
def W1(p, q):
    pts = sorted(set([x for x, _ in p] + [x for x, _ in q]))
    F, tot = 0, 0
    dp = {}
    for x, w in p: dp[x] = dp.get(x, 0) + w
    for x, w in q: dp[x] = dp.get(x, 0) - w
    for a, b in zip(pts, pts[1:]):
        F += dp[a]; tot += abs(F) * (b - a)
    return tot


# ---------------------------------------------------------------- helpers
def lagr_norm(m):         # exact sum of coefficient norms of the Lagrange basis at j/m
    tot = Fr(0)
    for j in range(m + 1):
        c, den = [Fr(1)], Fr(1)
        for i in range(m + 1):
            if i != j:
                c = [(c[k - 1] * m if k else 0) - (c[k] * i if k < len(c) else 0) for k in range(len(c) + 1)]
                den *= (j - i)
        tot += sum(abs(x) for x in c) / abs(den)
    return tot
def logabs(x, th, s, zs):
    t2 = np.exp(2 * (x + 1j * th))
    with np.errstate(divide='ignore'):
        return s * x + sum(np.log(abs(1 - t2 / np.exp(2 * z))) for z in zs)
def common_record(s1, z1, s2_, z2, K, th):
    x = np.linspace(0, 7, 14001)
    a, b = logabs(x, th, s1, z1), logabs(x, th, s2_, z2)
    qa, qb = a - K * x, b - K * x
    rec = (qa >= np.maximum.accumulate(qa)) & (qb >= np.maximum.accumulate(qb)) & (x >= 5.5) & (x <= 6.75)
    return x, rec
def B_quad(s1, z1, s2_, z2, x0, th):    # |B/(uv)| by Gauss quadrature on graded panels
    xs, ws = np.polynomial.legendre.leggauss(30)
    edges = [0.0] + [2.0**-j for j in range(40, 0, -1)] + [1 - 2.0**-j for j in range(2, 41)] + [1.0]
    s = np.concatenate([(b - a) / 2 * xs + (a + b) / 2 for a, b in zip(edges, edges[1:])])
    w = np.concatenate([(b - a) / 2 * ws for a, b in zip(edges, edges[1:])])
    def ratio(S, zz, sg):
        t0 = np.exp(x0 + 1j * th)
        r = np.exp(sg * np.log(S)) + 0j
        for z in zz: r = r * (1 - (S * t0)**2 / np.exp(2 * z)) / (1 - t0**2 / np.exp(2 * z))
        return r
    U, V, Vr = ratio(s, z1, s1), ratio(s, z2, s2_), ratio(np.maximum(1 - s, 1e-300), z2, s2_)
    return abs(0.5 + (w * U * V).sum() + (w * U * Vr).sum() - (w * U).sum() - (w * V).sum())
def pair(N):
    w = Fr(1, 2**(N - 1))
    P = [(Fr(-1) + Fr(2 * j, N), w * math.comb(N, j)) for j in range(N + 1)]
    return P[0::2], P[1::2]

def claim1():
    global rng
    rng, nr = random.Random(20261228), np.random.default_rng(5)
    print("Claim 1: reduction to the bilinear form (Lemmas 1 and 2)")
    M = (iv.e + 1 / iv.e) / 2          # cosh 1
    xi1, y1 = M - 1, (iv.e - 1 / iv.e) / 2 - 1
    def tailsum(par, n0):
        s = iv.mpf(0)
        for n in range(n0, 60):
            if n % 2 == par:
                z = sum(Fr(1, FAC[j] * FAC[n - j] * FAC[j - 1] * FAC[n - j - 1]) for j in range(1, n))
                s += iv.mpf(2)**(n - 1) * n * M**(n - 1) * iv.mpf(z.numerator) / z.denominator
        n = 60                # remaining terms: ratio below 1/2, so at most twice the first bound
        s += 2 * n * (8 * M)**(n - 1) / (iv.mpf(FAC[n]) * FAC[n - 2])
        return s
    KA = 2 * xi1 + tailsum(0, 4)
    KC = 3 * (2 * xi1 + xi1**2) + 3 * y1**2 + tailsum(1, 5)
    K2 = KC + KA * 3 / 2
    ok(1, "K_A <= 78, K_C <= 59, K_C + 1.5 K_A <= 174", le(KA, 78) and le(KC, 59) and le(K2, 174))
    ok(1, "tail ratio 8M/(n(n-1)) < 1/2 from n = 60 on", lt(8 * M / (60 * iv.mpf(59)) * 61 / 60, 0.5))
    ok(1, "K_A r0^2 <= 1/2 and K_2 r0^2 <= 0.0044", le(KA * R0**2, 0.5) and le(174 * R0**2, D('0.0044')))
    ok(1, "|u|, |v| <= 1 on the unit disc: 2(sinh 1 - 1) <= 1", le(2 * y1, 1))
    bmin = min((b_rs(r, s), r, s) for r in range(3, 61, 2) for s in range(3, 61, 2))
    ok(1, "1/12 <= b_rs <= 0.65 for odd 3 <= r, s <= 59 (proof covers all), min %s at %s" % (bmin[0], bmin[1:]),
       bmin[0] >= Fr(1, 12) and all(b_rs(r, s) <= Fr(13, 20) for r in range(3, 61, 2) for s in range(3, 61, 2)))
    # exact: orders (1,1), (1,2), (2,1) have the leading part stated in the proof
    good = True
    for _ in range(6):
        p, n = random_spectrum(4), 14
        X, Y = series_XY(moments(p, n)); phi, bar = (X, Y), (X, sc(Fr(-1), Y))
        pp = cdia(phi, phi, n)
        re = add(mul(X, pp[0], n), mul(Y, pp[1], n))
        good &= sc(-1, re) == add(sc(-1, mul(X, dia(X, X, n), n)), mul(X, dia(Y, Y, n), n),
                                  sc(-2, mul(Y, dia(X, Y, n), n)))
    ok(1, "third-order part of I/t equals -X(X<>X)+X(Y<>Y)-2Y(X<>Y), exact on 6 spectra", good)
    worstA = worst2 = worstI = 0
    good0 = True
    for trial in range(40):
        p, q = random_spectrum(rng.randint(2, 7)), random_spectrum(rng.randint(2, 7))
        n = 26
        e, u, v, dI, A, C1, C2 = pieces(p, q, n)
        I = intensity(p, n)
        good0 &= all(abs(c) * FAC[j] <= 4**j for j, c in enumerate(I))
        B = bform(u, v, n)
        rA, r2 = add(A, sc(-2, e), sc(-1, mul(u, v, n))), add(C2, sc(-1, B))
        F = lambda a: [mp.mpf(c.numerator) / c.denominator if isinstance(c, Fr) else mp.mpf(c) for c in a]
        e, u, v, rA, r2 = map(F, (e, u, v, rA, r2))
        for r in (1.0, 0.5, 0.1, 0.005):
            t = mp.mpf(r) * mp.expjpi(2 * rng.random())
            S = [mp.mpf(i) / 40 for i in range(41)]
            nm = lambda a: max(abs(ev(a, s * t)) for s in S)
            DD = nm(e) + nm(u) * nm(v)
            worstA = max(worstA, nm(rA) / (r * r * DD)); worst2 = max(worst2, abs(ev(r2, t)) / (r * r * DD))
    ok(1, "|I^(n)(0)| <= 4^n, exact through n = 26 on 40 spectra", good0)
    ok(1, "40 random pairs, |t| in {1,.5,.1,.005}: remainder ratios %.3f <= 78, %.3f <= 174" % (worstA, worst2),
       worstA <= 78 and worst2 <= 174)

def claim2():
    global rng
    rng, nr = random.Random(20261228), np.random.default_rng(5)
    print("Claim 2: data step and moment step (Lemmas 3 and 4)")
    ok(2, "Lagrange coefficient norms <= (4e)^M, exact for M = 1..14",
       all(le(iv.mpf(z.numerator) / z.denominator, (4 * iv.e)**m) for m in range(1, 15) for z in [lagr_norm(m)]))
    ok(2, "data step for all L >= 1e9: log(5e7/(4e)) >= 15.3, log(4e)/20 <= 0.12, 9 <= e^{0.145 L} at L = 1e9",
       le(D('15.3'), iv.log(iv.mpf(5 * 10**7) / (4 * iv.e))) and le(iv.log(4 * iv.e) / 20, D('0.12'))
       and le(iv.log(iv.mpf(9)), D('0.145') * 10**9) and Fr(153, 200) - Fr(12, 100) == Fr(645, 1000))
    T = [[1], [0, 1]]
    for j in range(2, 61):
        a = [0] + [2 * c for c in T[-1]]
        for i, c in enumerate(T[-2]): a[i] -= c
        T.append(a)
    s2 = 1 + iv.sqrt(2)
    ok(2, "Chebyshev coefficient norms <= (1+sqrt2)^j, j = 0..60", all(le(sum(map(abs, T[j])), s2**j) for j in range(61)))
    ok(2, "2 sum_{j<=N}(1+sqrt2)^j <= 3.5 (1+sqrt2)^N constant: 2 s/(s-1) <= 3.5", le(2 * s2 / (s2 - 1), D('3.5')))
    ok(2, "kernel constant: 4 * 2 pi^5/32 <= 77", le(4 * 2 * PI**5 / 32, 77))
    ok(2, "3.5 N (1+sqrt2)^N <= e^{2N}: base N = 2 and step ratio 1.5 (1+sqrt2) <= e^2",
       le(7 * s2**2, iv.exp(4)) and le(D('1.5') * s2, iv.exp(2)))
    good = True
    for _ in range(200):
        p, q = random_spectrum(rng.randint(2, 6)), random_spectrum(rng.randint(2, 6))
        for N in (2, 5, 12, 100, 200):
            mm = max(abs(a - b) for a, b in zip(moments(p, min(N, 12)), moments(q, min(N, 12))))
            good &= float(W1(p, q)) <= 77 / N + 3.5 * (1 + 2**.5)**N * float(mm)
    ok(2, "W1 inequality on 200 random pairs", good)

def claim3():
    global rng
    rng, nr = random.Random(20261228), np.random.default_rng(5)
    print("Claim 3: slow growth controls u on an annulus (Lemmas 5 to 7)")
    rho = iv.sqrt(1 + PI**2)
    ok(3, "rectangle lies in the disc of radius 3.3", le(rho, D('3.3')))
    r = D('3.3')
    Hc = (6 + r) / (6 - r); area = 4 * PI
    ok(3, "harmonic part: integral <= 137 G, gradient <= 87 G", le(area * Hc, 137) and le(area * 2 * Hc / (6 - r), 87))
    hf = (5 + r) / (5 - r)
    ok(3, "zeros at distance >= 5: <= 137, <= 87", le(area * hf, 137) and le(area * 2 * hf / (5 - r), 87))
    pm = iv.log(iv.mpf(6) / 5)
    ok(3, "zeros at distance < 5: <= 137, <= 87",
       le(area * (iv.log((36 + 5 * r) / 12) + D('0.5')) / pm, 137) and le(area * (1 + 5 / (36 - 5 * r)) / pm, 87))
    print("      upper values: H %s, %s   far zeros %s, %s   near zeros %s, %s" % tuple(up(z, 2) for z in (
        area * Hc, area * 2 * Hc / (6 - r), area * hf, area * 2 * hf / (5 - r),
        area * (iv.log((36 + 5 * r) / 12) + D('0.5')) / pm, area * (1 + 5 / (36 - 5 * r)) / pm)))
    lam = 2 * (137 + 87) * 12 * ETA / (2 * PI)
    ok(3, "lambda = 856 eta bound and bad measure 28 lambda < 5/4", le(lam, 856 * ETA) and lt(28 * 856 * ETA, D('1.25')))
    G = 12 * ETA * 40
    ok(3, "low index: no zero within 5.9, since log(6/5.9) > 480 eta", lt(G, iv.log(6 / D('5.9'))))
    gr = 2 * G * (D('5.9') + r) / (D('5.9') - r)**2
    om = iv.exp(2 * gr * r) - 1
    eps = D('9e-4') / (1 - D('9e-4')) * 2 / (iv.exp(D('0.5')) - 1)
    print("      upper values: gradient %s, omega0 %s, eps %s" % (up(gr, 8), up(om, 7), up(eps, 7)))
    ok(3, "low index: gradient <= 1.31e-4, omega0 <= 9e-4, eps <= 0.0028",
       le(gr, D('1.31e-4')) and le(iv.exp(2 * D('1.31e-4') * r) - 1, D('9e-4')) and le(om, D('9e-4')) and le(eps, D('0.0028')))
    # numerical test of the 137 G and 87 G bounds, zeros placed at random in the disc
    nx, ny = 160, 500
    gx, gy = np.meshgrid((np.arange(nx) + .5) / nx * 2 - 1, ((np.arange(ny) + .5) / ny * 2 - 1) * math.pi)
    W, dA = gx + 1j * gy, 4 * math.pi / nx / ny
    w1 = w2 = 0
    nr = np.random.default_rng(5)
    for trial in range(60):
        k = nr.integers(1, 6)
        ze = 6 * np.sqrt(nr.random(k)) * np.exp(2j * np.pi * nr.random(k))
        if trial % 3 == 0: ze = ze / abs(ze) * (6 - 10.0**(-nr.random(k) * 3))
        g = sum(np.log(abs((36 - np.conj(z) * W) / (6 * (W - z)))) for z in ze)
        gg = abs(sum(-np.conj(z) / (36 - np.conj(z) * W) - 1 / (W - z) for z in ze))
        g0 = sum(np.log(6 / abs(z)) for z in ze)
        w1, w2 = max(w1, g.sum() * dA / g0), max(w2, gg.sum() * dA / g0)
    ok(3, "60 random zero sets: integral ratios %.1f <= 137 and %.1f <= 87" % (w1, w2), w1 <= 137 and w2 <= 87)

def claim4():
    global rng
    rng, nr = random.Random(20261228), np.random.default_rng(5)
    print("Claim 4: no cancellation at a common record point (Lemmas 8 and 9)")
    kh = iv.mpf(1) / 21 + iv.exp(D('-115'))
    e_ = D('0.0028')
    kl = (1 + e_) / (1 - e_) / 4
    gam = (1 + e_) / (1 - e_)
    ok(4, "high-high: 1/2 - 4 kappa >= 0.3", le(D('0.3'), D('0.5') - 4 * kh))
    ok(4, "low-high: 1/2 - kappa_low - (1 + 2 gamma) kappa_high >= 0.1", le(D('0.1'), D('0.5') - kl - (1 + 2 * gam) * kh))
    ok(4, "low-low: (1/12 - 0.65(2 eps + eps^2))/(1+eps)^2 >= 1/20",
       le(D('0.05'), (iv.mpf(1) / 12 - D('0.65') * (2 * e_ + e_**2)) / (1 + e_)**2))
    ok(4, "absorption: (2.5 + 0.0044)/(1/20 - 2 gamma^2 0.0044) <= 62",
       le(D('2.5044') / (D('0.05') - 2 * gam**2 * D('0.0044')), 62))
    # Independent test: u = t^s prod(1 - t^2/z^2), log-coordinates, window [0,12], no use of the lemma's choices
    worst, found, tot = 9, 0, 0
    for trial in range(60):
        s1, s2_ = 2 * int(nr.integers(50, 3000)) + 1, 2 * int(nr.integers(50, 3000)) + 1
        z1 = [complex(12 * nr.random(), 2 * math.pi * nr.random()) for _ in range(nr.integers(0, 4))]
        z2 = [complex(12 * nr.random(), 2 * math.pi * nr.random()) for _ in range(nr.integers(0, 4))]
        th = 2 * math.pi * nr.random()
        x, rec = common_record(s1, z1, s2_, z2, 20, th); tot += 1
        if rec.any():
            found += 1
            for i in nr.choice(np.flatnonzero(rec), 3): worst = min(worst, B_quad(s1, z1, s2_, z2, x[i], th))
    ok(4, "synthetic slow-growth pairs: common record point on %d of %d random rays, min |B/(uv)| = %.3f >= 0.3" % (found, tot, worst),
       found == tot and worst >= 0.3)
    worst = 9
    for trial in range(300):                 # low index: perturbed monomials, exact multipliers
        k, l = rng.choice([3, 5, 7, 9]), rng.choice([3, 5, 7, 9])
        def pert(k):
            c = [mp.mpf(0)] * 40; c[k] = mp.mpf(1)
            js = [j for j in range(3, 40, 2) if j != k]; w = [rng.random() for _ in js]
            for j, a in zip(js, w): c[j] = mp.mpf('0.0028') * a / sum(w) * rng.choice([-1, 1])
            return c
        a, b = pert(k), pert(l); t = mp.expjpi(2 * rng.random())
        worst = min(worst, abs(ev(bform(a, b, 80), t)) / abs(ev(a, t) * ev(b, t)))
    ok(4, "300 perturbed monomial pairs: min |B/(uv)| = %.4f >= 1/20" % worst, worst >= mp.mpf(1) / 20)
    # Real spectra with |phi_mu| = |phi_nu|: mu = law of X + Y, nu = law of X - Y. Then e and uv have the same
    # size, so the inequality in the proof of Lemma 9 is tested at a point t where condition (L) holds.
    def small(k): return [(x / 2, w) for x, w in random_spectrum(k)]
    def law(a, b, sg):
        out = {}
        for x, w in a:
            for y, z in b: out[x + sg * y] = out.get(x + sg * y, 0) + w * z
        return sorted(out.items())
    F = lambda a: [mp.mpf(Fr(c).numerator) / Fr(c).denominator for c in a]
    used, need, lo, hi = 0, mp.inf, mp.inf, mp.mpf(0)
    g2, r = ((1 + mp.mpf('0.0028')) / (1 - mp.mpf('0.0028')))**2, mp.mpf(1) / 200
    for trial in range(30):
        a, b = small(3), small(3)
        e, u, v, dI, A, C1, C2 = map(F, pieces(law(a, b, 1), law(a, b, -1), 24))
        if any(sum(abs(c) * r**j for j, c in enumerate(f) if j != 3) > mp.mpf('0.0028') * abs(f[3]) * r**3 for f in (u, v)):
            continue                          # condition (L) with k = 3 fails, the lemma says nothing here
        used += 1; t = r * mp.expjpi(2 * rng.random())
        nA = max(abs(ev(A, t * i / 40)) for i in range(41))
        uv, c2 = abs(ev(u, t) * ev(v, t)), abs(ev(C2, t))
        need = min(need, (c2 + mp.mpf('0.0044') * (nA + 2 * g2 * uv)) / uv)
        lo, hi = min(lo, c2 / uv), max(hi, c2 / uv)
    ok(4, "real pairs with equal |phi|, %d of 30 satisfy (L): |C_2/(uv)| in [%.4f, %.4f], smallest right side/|uv| = %.4f >= 1/20"
       % (used, lo, hi, need), used >= 10 and need >= mp.mpf(1) / 20)

def claim5():
    global rng
    rng, nr = random.Random(20261228), np.random.default_rng(5)
    print("Claim 5: explicit constants in the upper bound (Theorem 1)")
    ok(5, "tail step 12 e^{2N} r0^N N! <= (2N+1)! : e^2 r0 <= 1 and 12 N! <= (2N+1)! for N = 2..150",
       le(iv.exp(2) * R0, 1) and all(12 * FAC[N] <= FAC[2 * N + 1] for N in range(2, 151)))
    lr, l2, le1 = iv.log(200), iv.log(2), iv.log(1 + ETA)
    ok(5, "log(1/b_N) <= 12 N log N for N >= 2: 1 + (2 + log 200)/log 2 + log 1.5/(2 log 2) <= 12",
       le(1 + (2 + lr) / l2 + iv.log(D('1.5')) / (2 * l2), 12))
    ok(5, "S/3 <= N (log N + 7.5012)/(3 log 200): 2 + log 200 + log(1.5)/2 <= 7.5012",
       le(2 + lr + iv.log(D('1.5')) / 2, D('7.5012')))
    z0 = D('24.7'); val = iv.exp(D('0.03') * z0)
    gap, slope = val - (z0 + D('7.5012')) / (3 * lr), D('0.03') * val - 1 / (3 * lr)
    ok(5, "(z + 7.5012)/(3 log 200) <= e^{0.03 z} for z >= 0: tangent at 24.7, gap >= 0.07, slope difference in [0, 0.001]",
       le(D('0.07'), gap) and le(0, slope) and le(slope, D('0.001')) and lt(D('0.0247'), D('0.07')))
    lead = 192 * D('1.03') / le1
    rest = 2 * iv.log(64) / (2 * l2) + 48 + 4 + 8 * lr / l2 + 96 / l2
    ok(5, "192*1.03/log(1+eta) = %s, other terms %s <= 258, sum < 2e9" % (up(lead), up(rest, 1)),
       le(rest, 258) and lt(lead + 258, D('2e9')))
    ok(5, "78 * (51/50) * 2e9 <= 2e11 and 1e11/2e9 = 50", le(iv.mpf(78 * 51) / 50 * D('2e9'), D('2e11')) and 50 * 2 * 10**9 == 10**11)
    def chain(lN):   # the same bound with all terms kept, in units of N log N
        lN = iv.mpf(lN); N = iv.exp(lN)
        lb = N * lN + N * (2 + lr) + iv.log(D('1.5'))            # log 1/b_N, using N! <= N^N
        P = (2 * iv.log(lb / lr) - iv.log(9)) / le1 + 1
        return (2 * iv.log(64) + 4 * (lb + iv.log(2 * N) + 2 * N * (lr + 12 * P))) / (N * lN)
    vals = [("log 2", chain(iv.log(2)))] + [("%g" % l, chain(l)) for l in (2, 5, 10, 20, 28, 50, 100, 1000, 10**5)]
    print("      bound for L/(N log N) at log N =", ", ".join("%s: %s" % (l, up(c)) for l, c in vals))
    ok(5, "full chain stays below 2e9 at these ten values (every N >= 2: inequalities above and proof.md)",
       all(lt(c, D('2e9')) for _, c in vals))

def claim6():
    global rng
    rng, nr = random.Random(20261228), np.random.default_rng(5)
    print("Claim 6: matching lower bound (Theorem 2), exact pairs")
    good = True
    for N in range(4, 42, 2):
        p, q = pair(N); a, b = moments(p, N), moments(q, N)
        good &= a[:N] == b[:N] and a[N] != b[N] and a[0] == 1 and a[1] == 0 and W1(p, q) == Fr(2, N)
        good &= sorted((-x, w) for x, w in q) == sorted(q)
    ok(6, "N = 4..40 even: probabilities, centered, symmetric, moments agree below N, W1 = 2/N", good)
    good = True
    for N in (4, 6, 8, 10, 12):
        p, q = pair(N); n = N + 8
        dI = add(intensity(p, n), sc(-1, intensity(q, n)))
        good &= all(c == 0 for c in dI[:N]) and any(dI)
        good &= sum(abs(c) for c in dI) <= Fr(4 * 4**N, FAC[N])
    ok(6, "intensity coefficients agree below N, sum of the next ones <= 4*4^N/N!, N = 4..12", good)
    good = True
    for N in (4, 6, 8, 10, 12):
        p, q = pair(N); n = N + 8
        dB = [add(x, sc(-1, y)) for x, y in zip(field(p, n), field(q, n))]
        good &= all(c == 0 for z in dB for c in z[:N]) and any(map(any, dB))
        good &= sum(abs(c) for z in dB for c in z) <= Fr(4 * 2**N, FAC[N])
    ok(6, "complex field: coefficients agree below N, sum of the next ones <= 4*2^N/N!, N = 4..12", good)
    ok(6, "tail ratio 4/(N+1) <= 1/2 for N >= 8", Fr(4, 9) <= Fr(1, 2))
    seq = []
    for l in (1e2, 1e4, 1e8, 1e16):       # smallest even N with 4*4^N/N! <= e^{-L}, L = l
        f = lambda N: math.lgamma(N + 1) - (N + 1) * math.log(4) - l
        lo, hi = 4, 10**18
        while hi - lo > 1:
            m = (lo + hi) // 2; lo, hi = (lo, m) if f(m) >= 0 else (m, hi)
        N = hi + hi % 2; seq.append(2 / N * l / math.log(l))
    print("      (2/N) L/log L for L = 1e2, 1e4, 1e8, 1e16:", ", ".join("%.3f" % s for s in seq), "(tends to 2)")
    ok(6, "the sequence increases and stays below 2", all(a < b for a, b in zip(seq, seq[1:])) and seq[-1] < 2)

def controls():
    print("Negative controls (each wrong statement must be refuted)")
    def control(name, refuted):
        ctrl.append(bool(refuted)); print("   [%s] %s" % ("refuted" if refuted else "NOT REFUTED", name))
    control("without centering: b_11 >= 1/12 (true value %s)" % b_rs(1, 1), not b_rs(1, 1) >= Fr(1, 12))
    u = [mp.mpf(0), mp.mpf(1)] + [mp.mpf(0)] * 5
    control("B(t,t) nonzero", abs(ev(bform(u, u, 6), mp.mpc(0.3, 0.4))) < mp.mpf(10)**-40)
    control("record exponent K = 3 is enough in Lemma 9", not le(0, D('0.5') - 4 * iv.mpf(1) / 4))
    control("eta = 1e-2 is enough for Lemma 7", not lt(28 * 856 * D('0.01'), D('1.25')))
    p, q = pair(8)
    control("moments of the N = 8 pair agree through order 8", moments(p, 8)[8] != moments(q, 8)[8])
    x, rec = common_record(3, [complex(1.0, 0.0)] , 3, [complex(6.9, 0.0)], 20, 0.3)
    control("fast growing low-degree pair has a common record of exponent 20", not rec.any())

names = {1: "constants of the reduction checked with intervals, reduction tested on random spectra (proof: Lemmas 1, 2)",
         2: "constants of the data and moment steps checked, tested on random pairs (proof: Lemmas 3, 4)",
         3: "constants of the slow-growth step checked with intervals, tested on random zeros (proof: Lemmas 5 to 7)",
         4: "constants of the no-cancellation step checked, tested on synthetic pairs and real spectra (proof: Lemmas 8, 9)",
         5: "explicit constants 2e9 (N >= 2) and 2e11 (L >= 2) checked with intervals (the theorems rest on proof.md)",
         6: "lower-bound pairs verified exactly for the listed N (all N: proof.md)"}

SECTIONS = [claim1, claim2, claim3, claim4, claim5, claim6, controls]
def run(i):              # one section, its output captured so that the order is fixed
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): SECTIONS[i]()
    return buf.getvalue(), dict(results).get(i + 1), list(ctrl)
def main():
    jobs = int(sys.argv[2]) if len(sys.argv) == 3 and sys.argv[1] == "--jobs" else 1
    if jobs > 1:
        with multiprocessing.Pool(jobs) as pool: res = pool.map(run, range(7), chunksize=1)
    else: res = [run(i) for i in range(7)]
    good = []
    for text, _, _ in res: print(text, end="")
    print()
    for c in range(1, 7):
        good.append(bool(res[c - 1][1]) and all(res[c - 1][1]))
        print("CLAIM %d: %s  %s" % (c, "PASS" if good[-1] else "FAIL", names[c]))
    good.append(len(res[6][2]) == 6 and all(res[6][2]))
    print("CONTROLS: %s" % ("PASS" if good[-1] else "FAIL"))
    sys.exit(0 if all(good) else 1)
if __name__ == "__main__":
    main()
