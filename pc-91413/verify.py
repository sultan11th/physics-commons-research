#!/usr/bin/env python3
"""Checker for: central masses 1 and M >= 2 with the same velocity-delay map.

Run: python3 -I verify.py      (needs numpy and sympy)

Claims 1, 2 and 5 are exact (sympy identities, or rational arithmetic rounded outward),
apart from one floating-point cross-check that is printed inside Claim 5.
Claim 3 is an exact rational power-series check up to a finite order.
Claim 4 is a floating-point test. It supports the proof but is not part of it.
The convergence and contour steps are proved in proof.md (Lemmas 6 to 9).
"""
import sys
from fractions import Fraction as F
from math import comb, factorial, isqrt, pi
import numpy as np
import sympy as sp

results = {}


def claim(n, ok, text):
    results[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)


# ------------------------------------------------------------------ helpers
def c(n):
    """Coefficients of V: v + w v^3 = 1, v = sum (-1)^n c(n) w^n."""
    return F(comb(3 * n, n), 2 * n + 1)


E_UP = F(27182818285, 10**10)          # upper bound for e = 2.71828182845904...
C274 = F(27, 4)


def f_up(k):
    """Upper bound for f(k) = k! e^k / k^k."""
    return F(1) if k == 0 else factorial(k) * E_UP**k / F(k)**k


def sqrt_up(x, den=10**12):
    """Rational upper bound for sqrt(x), x a nonnegative Fraction."""
    y = x * den * den
    n = -((-y.numerator) // y.denominator)
    r = isqrt(n)
    return F(r if r * r >= n else r + 1, den)


def phi_k_up(k, W, nmax=80):
    """Upper bound for phi^(k)(W)/k!, phi(W) = sum (n+1) c(n+1) W^n, W >= 0.
    Tail: (j+1) c(j+1) <= (1/2) (27/4)^(j+1)."""
    s = sum(comb(n + k, k) * (n + k + 1) * c(n + k + 1) * W**n for n in range(nmax + 1))
    n1 = nmax + 1
    ratio = F(n1 + k + 1, n1 + 1) * C274 * W
    if ratio >= 1:
        return None
    first = comb(n1 + k, k) * F(1, 2) * C274**(n1 + k + 1) * W**n1
    return s + first / (1 - ratio)


def e_up(x, s0, nmax=60):
    """Upper bound for sup |M beta_00(q) - 1| over |q-1| <= x and all M >= 1/s0."""
    t = F(0)
    for j in range(1, 7):
        b3 = comb(3, j)
        t += x**j * max(abs(F(b3)), abs(b3 - 6 * s0 * comb(5, j - 1)))
    t += sum((n + 1) * c(n + 1) * (s0 * x)**n * (1 + x)**(2 * n + 3) for n in range(2, nmax + 1))
    ratio = C274 * s0 * x * (1 + x)**2
    if ratio >= 1:
        return None
    return t + F(1, 2) * C274 * ratio**(nmax + 1) * (1 + x)**3 / (1 - ratio)


def conditions(M0, sH, R, L, eta, rho2, K=25):
    """The conditions (C1)-(C7) of proof.md for all M >= M0. sH = sqrt(H).
    Returns (list of (name, bool)), dictionary of numbers."""
    s0 = 1 / F(M0)
    H = sH * sH
    out = []
    C1 = s0 * (1 + eta)**3 < 1 and sH < eta <= F(1, 4)
    out.append(("C1", C1))
    if not C1:
        return out, {}
    kap_eta = 1 / (1 - s0 * (1 + eta)**3)
    kap_0 = 1 / (1 - s0)
    kap_H = 1 / (1 - s0 * (1 + sH)**3)
    out.append(("C2", F(3) * (2 - sH) / (2 * (1 + eta)) > 2 and F(3, 2) * (2 - kap_0 * eta - sH) > 2))
    out.append(("C3", eta - sH > sH * sqrt_up(kap_eta - 1)))
    rho = sqrt_up(max(F(2), kap_H)) * sH
    out.append(("C4", rho + L * H < R))
    cH = 1 / (1 - sH)**3
    Wst = (s0 * (sH + rho) + sH * sqrt_up(s0 * cH)) * (2 + sH + rho)**2 / 8
    out.append(("C5", Wst < F(1, 10) and (3 * sH + rho) / (2 - sH - rho) < F(1, 2)
                and s0 * 4 * sH * (2 + 3 * sH)**2 / 8 < F(4, 27)))
    P = 2 + 3 * R
    W0 = 3 * R * P * P * s0 / 8
    W2 = (3 * R + rho2) * P * P * s0 / 8
    eR, er = e_up(R, s0), e_up(rho, s0)
    ph2 = phi_k_up(0, W2) if W2 < F(4, 27) else None
    c6a = W0 < F(4, 27)                   # first inequality of (C6), tested on its own
    pks = [phi_k_up(k, W0) for k in range(1, K + 1)] if c6a else [None]
    ok6 = (c6a and eR is not None and eR < 1 and ph2 is not None and rho2 * L > 1
           and all(t is not None for t in pks))
    Lam = None
    if ok6:
        Lam = F(0)
        for k in range(1, K + 1):
            Lam += f_up(k) * P**3 / 8 * (s0 * P * P / 8)**k * pks[k - 1] / L**k
        z = 1 / (rho2 * L)               # tail: f(k) <= e k, Cauchy bound at radius rho2
        a = K + 1
        tail = z**a * (a + z / (1 - z)) / (1 - z)      # = sum_{k >= a} k z^k
        Lam += E_UP * P**3 / 8 * ph2 * tail
        ok6 = Lam <= 1 - eR
    out.append(("C6", ok6))
    x = L * H / (R - rho) if rho < R else F(2)
    out.append(("C7", ok6 and er is not None and x < 1 and x / (1 - x) / (1 - eR) < 1 / (1 + er)))
    num = dict(kappa_H=kap_H, rho=rho, W=Wst, W0=W0, e_R=eR, e_rho=er, Lambda=Lam, x=x)
    return out, num


# ------------------------------------------------------------------ Claim 1
def claim1():
    M, r, q, u, H, x, y, a, h, q2, th, p, v = sp.symbols("M r q u H x y a h q2 theta p v")
    k = M / r**3
    A = k - 1
    qs = (k * r - 1) / A
    kap = k / A
    z = lambda ex: sp.simplify(sp.together(ex)) == 0
    checks = []
    B = H - kap * (r - 1)**2
    tau = H - u - (q - 1)**2
    checks.append(("square", z(B - (u + k * (q - r)**2) - (tau - A * (q - qs)**2))))
    checks.append(("vertex", z(qs - 1 - kap * (r - 1))))
    # d/dr of sqrt(A)(q* - q) = (k/sqrt A) ( 3(q*+q)/(2r) - 2 ), multiplied by sqrt(A)
    lhs = sp.diff(A, r) / 2 * (qs - q) + A * sp.diff(qs, r)
    checks.append(("monotone", z(lhs - k * (3 * (qs + q) / (2 * r) - 2))))
    # theta zeta = -(x^2+y^2) in the coordinates x = a(q*-q), y = -i a(q'-q*)
    theta = A * (q + q2 - 2 * qs)
    checks.append(("phase", z(theta * (q2 - q) - (A * (q2 - qs)**2 - A * (q - qs)**2))))
    cubic = (p - 2 + th) * r**3 + 2 * M * r - M * p
    checks.append(("cubic", z(cubic.subs(th, A * p - 2 * (k * r - 1)))))
    w = (p - 2 + th) * p**2 / (8 * M)
    checks.append(("scaled cubic", z(cubic.subs(r, p * v / 2) - M * p * (v + w * v**3 - 1))))
    # orbit arc: u = h sin^2, q = r + r a cos, h = M a^2 / r
    cs = sp.symbols("cs")
    checks.append(("orbit", z(M * a**2 / r * (1 - cs**2) - (M * a**2 / r - k * (r * a * cs)**2))))
    # series of V up to order 12
    W = sp.symbols("W")
    N = 12
    V = sum((-1)**n * sp.Rational(c(n).numerator, c(n).denominator) * W**n for n in range(N + 1))
    rem = sp.Poly(sp.expand(V + W * V**3 - 1), W)
    checks.append(("V series", all(rem.coeff_monomial(W**i) == 0 for i in range(N + 1))))
    # negative control: a wrong vertex curve must fail
    bad = z((H - kap * (r - 1)**2 / 2) - (u + k * (q - r)**2) - (tau - A * (q - qs)**2))
    for n, o in checks:
        print("   identity %-13s %s" % (n, o))
    print("   control: wrong vertex curve accepted:", bad)
    claim(1, all(o for _, o in checks) and not bad,
          "exact identities of the reduction to parabolas and of the change of variables")


# ------------------------------------------------------------------ Claim 2
MAIN = dict(M0=F(2), sH=F(1, 50), R=F(1, 20), L=F(18), eta=F(1, 10), rho2=F(1, 4))
OTHER = [dict(M0=F(3, 2), sH=F(1, 80), R=F(1, 20), L=F(40), eta=F(1, 20), rho2=F(1, 8)),
         dict(M0=F(11, 10), sH=F(1, 400), R=F(1, 25), L=F(60), eta=F(1, 50), rho2=F(1, 8))]


def up(x, d=6):
    return "%.*f" % (d, -((-x * 10**d).__floor__()) / 10**d)


def claim2():
    res, num = conditions(**MAIN)
    ok = all(o for _, o in res)
    print("   M0=2, H=1/2500, R=1/20, L=18:", " ".join("%s=%s" % t for t in res))
    print("   upper bounds:", ", ".join("%s<=%s" % (k, up(v)) for k, v in num.items()))
    printed = (num["kappa_H"] <= F("2.1305") and num["rho"] <= F("0.0292") and num["W"] <= F("0.0206")
               and num["e_R"] <= F("0.2220") and num["e_rho"] <= F("0.1100") and num["Lambda"] <= F("0.7281")
               and num["x"] <= F("0.3462") and num["W0"] <= F("0.0434"))
    print("   printed bounds of proof.md hold:", printed)
    ok2 = True
    for o in OTHER:
        r2, _ = conditions(**o)
        g = all(b for _, b in r2)
        ok2 &= g
        print("   M0=%s, H=(%s)^2, R=%s, L=%s: %s" % (o["M0"], o["sH"], o["R"], o["L"], " ".join("%s=%s" % t for t in r2)))
    bad = dict(MAIN)
    bad["sH"] = F(1, 25)
    rb, _ = conditions(**bad)
    ctrl = all(b for _, b in rb)
    print("   control: H=1/625 accepted:", ctrl)
    big = dict(MAIN)
    big["R"] = F(1, 4)
    rg, _ = conditions(**big)
    ctrl2 = dict(rg)["C6"]
    print("   control: R=1/4 (first part of C6 violated) accepted:", ctrl2)
    claim(2, ok and printed and ok2 and not ctrl and not ctrl2,
          "conditions (C1)-(C7) hold in rational arithmetic, for all M>=2 with H=1/2500 (also M>=3/2 and M>=11/10)")
    return num


# ------------------------------------------------------------------ series tools
def g_series(M, W, sign=-1):
    """pi*g_m(1+d) = sum_i G[m][i] d^i for i + 2m <= W, from the recursion (2) of Lemma 6."""
    s = 1 / F(M)

    def mul3(a, b):
        o = {}
        for (i, j, k), v in a.items():
            for (i2, j2, k2), w in b.items():
                if i + i2 + j + j2 + k + k2 <= W:
                    key = (i + i2, j + j2, k + k2)
                    o[key] = o.get(key, 0) + v * w
        return o
    p = {(0, 0, 0): F(2), (1, 0, 0): F(2), (0, 1, 0): F(1)}
    p2 = mul3(p, p)
    p3 = mul3(p2, p)
    w = {k: v * s / 8 for k, v in mul3({(1, 0, 0): F(2), (0, 1, 0): F(1), (0, 0, 1): F(1)}, p2).items()}
    pw = {(0, 0, 0): F(1)}
    ph = {}
    for n in range(W + 1):
        for k, v in pw.items():
            ph[k] = ph.get(k, 0) + v * (n + 1) * c(n + 1) * (-1)**n
        pw = mul3(pw, w)
    beta = {k: v * s / 8 for k, v in mul3(p3, ph).items()}
    b0 = [beta.get((i, 0, 0), F(0)) for i in range(W + 1)]
    G = []
    for n in range(W // 2 + 1):
        D = W - 2 * n
        rhs = [F(0)] * (D + 1)
        if n == 0:
            rhs[0] = F(1)
        for k in range(1, n + 1):
            gm = G[n - k]
            for l in range(k + 1):
                fac = -F(sign)**k * factorial(k)
                for a in range(D + 1):
                    bb = beta.get((a, k - l, k), 0)
                    if bb:
                        for b in range(D - a + 1):
                            if b + l < len(gm):
                                rhs[a + b] += fac * bb * gm[b + l] * comb(b + l, l)
        g = []
        for i in range(D + 1):
            g.append((rhs[i] - sum(b0[j] * g[i - j] for j in range(1, i + 1))) / b0[0])
        G.append(g)
    return G


def beta_half(i, j):
    """Beta(i+1/2, j+1), rational."""
    v = F(1)
    for t in range(j + 1):
        v *= F(t if t else 1) / (F(2 * i + 1, 2) + t)
    return v


def gam_half(n):
    """Gamma(n+1/2)/sqrt(pi)."""
    return F(factorial(2 * n), 4**n * factorial(n))


def smul(a, b, D):
    o = [F(0)] * (D + 1)
    for i, x in enumerate(a[:D + 1]):
        if x:
            for j, y in enumerate(b[:D + 1 - i]):
                o[i + j] += x * y
    return o


def sinv(a, D):
    o = [1 / a[0]]
    for i in range(1, D + 1):
        o.append(-sum(a[j] * o[i - j] for j in range(1, i + 1) if j < len(a)) / a[0])
    return o


def ssqrt(a, a0, D):
    o = [F(a0)]
    for i in range(1, D + 1):
        o.append((a[i] - sum(o[j] * o[i - j] for j in range(1, i))) / (2 * o[0]))
    return o


def N_series(M, rootA, W, sign=-1):
    """pi*N(1+d,t) = sum_n t^(n+1/2) sum_i C[n][i] d^i, from N = S g. rootA = sqrt(M-1)."""
    G = g_series(M, W, sign)
    kk = [F(M) * (-1)**i * comb(i + 2, 2) for i in range(W + 2)]
    A = kk[:]
    A[0] -= 1
    iA = sinv(A, W + 1)
    iS = sinv(ssqrt(A, rootA, W + 1), W + 1)
    kap = smul(kk, iA, W)
    qd = [F(0)] + kap[:W]                 # q*(r) - 1 = kappa(r)(r-1)
    qp = [[F(1)] + [F(0)] * W]
    for _ in range(W):
        qp.append(smul(qp[-1], qd, W))
    C = [[F(0)] * (W - 2 * n + 1) for n in range(W // 2 + 1)]
    for m, gm in enumerate(G):
        iAp = iS[:]
        for i in range((W - 2 * m) // 2 + 1):
            n = m + i
            D = W - 2 * n
            ser = [F(0)] * (D + 1)
            for b in range(D + 1):
                co = gm[b + 2 * i] * comb(b + 2 * i, 2 * i)
                for d in range(D + 1):
                    ser[d] += co * qp[b][d]
            ser = smul(ser, iAp, D)
            fac = F((-1)**i, factorial(m)) * beta_half(i, m)
            for d in range(D + 1):
                C[n][d] += fac * ser[d]
            iAp = smul(iAp, iA, W)
    return G, C


def T_check(M, rootA, W, C):
    """Coefficients of T N - tau, computed directly from T in the variable x (Claim 3).
    Only the definition of T is used, not the kernel beta."""
    kk = [F(M) * (-1)**i * comb(i + 2, 2) for i in range(W + 2)]
    A = kk[:]
    A[0] -= 1
    sA = ssqrt(A, rootA, W + 1)
    iS = sinv(sA, W + 1)
    kS = smul(kk, iS, W + 1)              # x = kS(rho) rho - sA(rho) d,  rho = r-1, d = q-1

    def mul2(a, b, D):
        o = {}
        for (i, j), v in a.items():
            for (i2, j2), w in b.items():
                if i + i2 + j + j2 <= D:
                    o[i + i2, j + j2] = o.get((i + i2, j + j2), 0) + v * w
        return o
    D = W + 1
    rho = {}
    for _ in range(D):
        new = {(0, 1): F(1)}
        pw = {(0, 0): F(1)}
        for n in range(D + 1):
            for (i, j), v in pw.items():
                if i + j + 1 <= D:
                    new[i + 1, j] = new.get((i + 1, j), 0) + sA[n] * v
            pw = mul2(pw, rho, D)
            if n >= 1:
                for key, v in pw.items():
                    new[key] = new.get(key, 0) - kS[n] * v
        rho = {k: v / kS[0] for k, v in new.items() if v}
    pows = [{(0, 0): F(1)}]
    for _ in range(W + 1):
        pows.append(mul2(pows[-1], rho, D))
    err = 0
    count = 0
    tot = {}
    for n, cn in enumerate(C):
        for i, v in enumerate(cn):        # int rho^i J (tau-x^2)^(n+1/2) dx, J rho^i = d/dx rho^(i+1)/(i+1)
            for (a, j), w in pows[i + 1].items():
                if j % 2 == 1:
                    l = (j - 1) // 2
                    if a + 2 * l + 2 * n <= W:
                        # Beta(l+1/2, n+3/2) = pi * gam_half(l) gam_half(n+1) / (n+l+1)!
                        b = gam_half(l) * gam_half(n + 1) / factorial(n + l + 1)
                        key = (a, n + l)
                        tot[key] = tot.get(key, 0) + v * w * F(j, i + 1) * b
    for a in range(W + 1):
        for n in range((W - a) // 2 + 1):
            want = 1 if (a, n) == (0, 0) else 0
            count += 1
            if tot.get((a, n), 0) != want:
                err += 1
    return err, count


def lemma6_inequality(nmax=40):
    """k! j! (j+l)^(j+l) / (j^j l^l) <= (j+k)! l! e^l / l^l for 0 <= l <= k, tested with e rounded down."""
    e_low = F(27182818284, 10**10)
    for k in range(1, nmax + 1):
        for j in range(nmax + 1):
            for l in range(k + 1):
                lhs = factorial(k) * factorial(j) * F((j + l)**(j + l), j**j)
                if lhs > factorial(j + k) * factorial(l) * e_low**l:
                    return False
    return True


def claim3():
    ok = True
    for M, ra in ((F(2), 1), (F(5), 2), (F(10), 3), (F(5, 4), F(1, 2))):
        G, C = N_series(M, ra, 10)
        err, cnt = T_check(M, F(ra), 10, C)
        print("   M=%s: %d of %d coefficients of T(Sg)-tau are nonzero" % (M, err, cnt))
        ok &= err == 0
    G, C = N_series(F(2), 1, 10, sign=1)
    err, cnt = T_check(F(2), F(1), 10, C)
    print("   control: wrong sign in the recursion gives %d nonzero coefficients" % err)
    # coefficient bound (3) of Lemma 6 at q=1, for the computed terms
    G, _ = N_series(F(2), 1, 16)
    s0, R, L = F(1, 2), MAIN["R"], MAIN["L"]
    Gc = 2 / (1 - e_up(R, s0))
    bd = all(abs(G[m][0]) <= Gc * factorial(m) * (L / R)**m for m in range(len(G)))
    print("   Lemma 6 bound holds for the computed g_m(1), m<=%d: %s" % (len(G) - 1, bd))
    ineq = lemma6_inequality()
    print("   combinatorial inequality in Lemma 6 for all 1<=k<=40, 0<=j<=40, 0<=l<=k:", ineq)
    claim(3, ok and err > 0 and bd and ineq,
          "exact series: N=Sg solves the matching equation through weight 10, for M=2, 5, 10, 5/4")


# ------------------------------------------------------------------ Claim 4
def law(M, rootA, sH, W=14, nw=64, nz=16):
    """Quadrature nodes (r, a, weight) of the scaled law of mass M (r near 1), from N = S g."""
    H = sH**2
    _, C = N_series(F(M), F(rootA), W)
    M = float(M)
    om = -np.pi / 2 + np.pi * (np.arange(nw) + 0.5) / nw
    y = np.sin(om) * sH                    # sqrt(kappa)(r-1) = y, B = H cos^2
    d = y.copy()
    fun = lambda d: d / np.sqrt(1 - (1 + d)**3 / M)
    dfun = lambda d: (1 - (1 + d)**3 / M)**-0.5 + d * 1.5 * (1 + d)**2 / M * (1 - (1 + d)**3 / M)**-1.5
    for _ in range(60):
        d = d - (fun(d) - y) / dfun(d)
    drdw = np.cos(om) * sH / dfun(d) * np.pi / nw
    B = H * np.cos(om)**2
    z, wz = np.polynomial.legendre.leggauss(nz)
    z = (z + 1) / 2
    wz = wz / 2
    r = (1 + d)[:, None] * np.ones(nz)
    t = B[:, None] * z**2
    dt = 2 * B[:, None] * z * wz
    poly = np.zeros_like(t)
    for n in range(len(C) - 1, -1, -1):
        cn = np.zeros_like(d)
        for v in reversed(C[n]):
            cn = cn * d + float(v)
        poly = poly * t + cn[:, None]
    dens = 2 / H**2 * np.sqrt(t) * poly / np.pi / np.sqrt(M / r**3)
    h = B[:, None] - t
    a = np.sqrt(h * r / M)
    return r.ravel(), a.ravel(), (dens * dt * drdw[:, None]).ravel(), poly.min() / np.pi


def law1(sH, nz=40):
    H = sH**2
    z, wz = np.polynomial.legendre.leggauss(nz)
    h = H * (z + 1) / 2
    return np.ones(nz), np.sqrt(h), wz * H / 2 * 2 / H**2 * (H - h)


def moments(m, r, a, w, sH, imax=8, jmax=5, nphi=64):
    """E[((Q-1)/sqrt H)^i (V^2/H)^j] from the definition of the map (r0 = 1)."""
    ph = 2 * np.pi * (np.arange(nphi) + 0.5) / nphi
    X = ((r - 1)[:, None] + (r * a)[:, None] * np.cos(ph)) / sH
    Y = (np.sqrt(m / r) * a)[:, None]**2 * np.sin(ph)**2 / sH**2
    return np.array([[np.sum(w * np.mean(X**i * Y**j, axis=1)) for j in range(jmax + 1)] for i in range(imax + 1)])


def claim4():
    sH = 0.02
    ref = moments(1.0, *law1(sH), sH)
    ok = True
    for M, ra in ((2, 1), (5, 2), (10, 3), (101, 10)):
        r, a, w, pmin = law(M, ra, sH)
        gap = np.abs(moments(float(M), r, a, w, sH) - ref).max()
        print("   M=%d: total mass-1 = %.1e, largest gap of 54 scaled moments %.1e, min N/sqrt(t) on nodes %.3f"
              % (M, w.sum() - 1, gap, pmin))
        ok &= gap < 1e-11 and pmin > 0
    r, a, w, _ = law(2, 1, sH)
    bad = np.abs(moments(2.02, r, a, w, sH) - ref).max()
    print("   control: the mass-2 orbit law used with mass 2.02 gives gap %.1e" % bad)
    claim(4, ok and bad > 1e-4,
          "floating-point test in (r,a,phi): 54 scaled mixed moments agree within 1e-11 for M=2, 5, 10, 101")


# ------------------------------------------------------------------ Claim 5
def claim5():
    H, r0, sH, eta = F(1, 2500), F(7, 5), MAIN["sH"], MAIN["eta"]
    # Support of mu_M, derived here for all s = 1/M in (0, 1/2] and |r-1| <= eta:
    # 0 < s r^3 <= (1+eta)^3/2 < 1, so kappa = 1/(1 - s r^3) > 1 and B(r) = H - kappa (r-1)^2 <= H - (r-1)^2.
    # Hence B(r) > 0 forces |r-1| < sqrt(H), and 0 < h < B(r) <= H gives a^2 = h r/M < H (1+sqrt H)/2.
    top = (1 + eta)**3 / 2
    kap_low = F(1)                         # infimum of kappa, reached as s -> 0
    derived = top < 1 and sH * sH == H and sH < eta and H - kap_low * sH**2 <= 0
    print("   s r^3 <= %s < 1 on |r-1| <= %s, so kappa > 1 and B <= 0 for |r-1| >= %s: %s" % (top, eta, sH, derived))
    # spot check of the same fact at exact points
    spot = True
    for M in (F(2), F(5, 2), F(7), F(1000)):
        for i in range(81):
            d = sH + (eta - sH) * F(i, 80)
            for r in (1 + d, 1 - d):
                spot &= H - (r - 1)**2 / (1 - r**3 / M) < 0
    print("   B < 0 at 648 exact points with %s <= |r-1| <= %s: %s" % (sH, eta, spot))
    # nodes of the independent quadrature of Claim 4 (floating point)
    nodes = True
    for M, ra in ((2, 1), (5, 2), (10, 3), (101, 10)):
        r, a, w, _ = law(M, ra, float(sH))
        nodes &= bool(np.all(np.abs(r - 1) < float(sH)) and np.all(a > 0)
                      and np.all(a**2 < float(H * (1 + sH) / 2)))
    print("   quadrature nodes for M=2, 5, 10, 101 lie inside these bounds:", nodes)
    rlo, rhi = r0 * (1 - sH), r0 * (1 + sH)
    a1sq, aMsq = H, H * (1 + sH) / 2
    # E V^2 = E[h]/2 / r0 with E h = H/3, and E[Q V^2] = H/6
    h = sp.symbols("h")
    HH = sp.Rational(1, 2500)
    Eh = sp.integrate(2 / HH**2 * (HH - h) * h, (h, 0, HH))
    EV2 = F(int(Eh.p), int(Eh.q)) / 2 / r0
    EW = F(int(Eh.p), int(Eh.q)) / 2
    print("   radii in [%s, %s], a^2 <= %s (mass 1), a^2 <= %s (mass M>=2)" % (rlo, rhi, a1sq, aMsq))
    print("   E V^2 = %s, E Q V^2 = %s" % (EV2, EW))
    ok = (derived and spot and nodes and 1 <= rlo and rhi <= 2 and max(a1sq, aMsq) <= F(1, 2500)
          and EV2 == F(1, 21000) and EW == F(1, 15000) and EW < F(3, 40))
    claim(5, ok, "all orbits lie in [1,2]x(0,1/2] with a <= 1/50, E V^2 = 1/21000 > 0 and E QV^2 = 1/15000 < 3/40")


if __name__ == "__main__":
    claim1()
    claim2()
    claim3()
    claim4()
    claim5()
    good = len(results) == 5 and all(results.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
    sys.exit(0 if good else 1)
