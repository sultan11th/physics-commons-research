#!/usr/bin/env python3
"""Checks for the results in proof.md (budget theta/L, m = 4 theta).
Run: python3 -I verify.py   (needs numpy and mpmath)
PASS means exactly what the line says. The theorems themselves rest on proof.md.
  Claim 1  interval check of every numerical constant in the proof of Theorem A
  Claim 2  floating point test of each inequality in section 3 on random designs
  Claim 3  interval check of the explicit designs of section 4 on a grid of (K, m)
  Claim 4  interval lower bounds for J of explicit designs, and the number in section 7
  Claim 5  floating point test of the lattice limit L*F_L -> J for theta = 1 and 4
  Claim 6  floating point test of the identities behind Theorem C (section 6)
"""
import sys
from fractions import Fraction
import numpy as np
import mpmath as mp
from mpmath import iv, mpf

RESULTS = {}


def report(n, ok, text):
    RESULTS[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)


# ---------------------------------------------------------------- claim 1
def claim1():
    iv.dps = 50
    I = lambda s: iv.mpf(s)
    e = iv.exp(1)
    third = I(1) / 3
    ok = []
    ok.append((1 - I(9) / 4 / e).a > mpf(1) / 6)                 # g(1) > 1/6
    ok.append((6 * I(7) / 8).a >= 1)                             # Lemma 1, s<0
    ok.append((6 * I(11) / 18).a >= mpf(9) / 4)                  # Lemma 1, s>0
    dy = iv.sqrt(1 + I(25) / 16)
    ok.append(dy.b < I('1.601').a)
    ok.append(iv.sqrt(2 * I('1.601')).b < I('1.8').a)            # |u(0)-1|
    ok.append(iv.sqrt(2 * I('1.601') * 5 / 4).b < I('2.01').a)   # |u'(0-)-1/2|
    ok.append((iv.sqrt(I(12)) + I(5) / 4).b < I('4.72').a)       # slope lemma
    ok.append((3 * I('4.72')).b < I('14.2').a)
    ok.append((I('2.43') ** 3).a > I('14.2').b)
    ok.append((iv.sqrt(I(3)) + I('2.43')).b < I('4.17').a)
    ok.append((I('4.17') ** 2).b < I('17.4').a)
    ok.append((I('14.2') / I('2.43')).b < I('5.85').a)
    ok.append((I('17.4') + 3 + I('5.85')).b < I('26.3').a)
    ok.append(iv.sqrt(I('26.3')).b < I('5.13').a)
    ok.append((I(1) / 2 - (I('2.01') + I(5) / 4) * I('0.15')).a > 0)
    ok.append((1 - I('1.8') * I('0.15')).a > I('0.15').b)
    ok.append((1 / I('6.93')).b < I('0.15').a)
    ok.append((6 * (I('5.13') + I('1.8')) ** 2).b < 289)
    ok.append((6 * (I('4.17') + I('1.8')) ** 2).b < 214)
    # section 4
    r = I(13) / 3 * 160 / 159
    ok.append(r.b < I('4.361').a)
    ok.append((I(40) / 3 * I('4.361')).b < I('58.2').a)
    ok.append((I('58.2') * e).b < 160)
    l4 = iv.log(I(4)) / iv.log(I(3))
    lm = iv.log(I(160))
    ok.append((4 * iv.exp(l4 * iv.log(lm))).b < I('31.1').a)
    ok.append((I(3) / 13 * 159).a > I('36.6').b)
    ok.append((4 * l4 * iv.exp((l4 - 1) * iv.log(lm)) / 160).b < I('0.05').a)
    ok.append(iv.log(I(160 * 289)).b < I('10.75').a)             # Corollary A
    # pointwise test of Lemma 1 (iii) on a grid, as a cross-check of the proof
    k = np.linspace(1e-3, 1, 20001)
    g = -np.expm1(2 * np.log(k + .5) + 1 - 2 * k)
    ok.append(bool(np.all((k * k - .25) ** 2 <= 6 * g + 1e-15)))
    # negative control: the constant 6 cannot be replaced by 3 in Lemma 1 (iii)
    ctrl = not np.all((k * k - .25) ** 2 <= 3 * g + 1e-15)
    report(1, all(ok) and ctrl,
           f"{sum(map(bool, ok))}/{len(ok)} constant inequalities hold (intervals, 50 digits), "
           f"control with constant 3 instead of 6 {'fails as it should' if ctrl else 'DID NOT FAIL'}")


# ---------------------------------------------------------------- claim 2
def states(a, t):
    """bound states of -u''-sum a_i delta_{t_i}: list of (k, weights c), psi=sum c_i e^{-k|x-t_i|}/(2k)"""
    D = abs(t[:, None] - t[None])
    s = np.sqrt(a)

    def ev(k):
        return np.linalg.eigvalsh(s[:, None] * s[None] * np.exp(-k * D) / (2 * k))[::-1]
    out = []
    kmin = 1e-7
    e0 = ev(kmin)
    for i in range(len(a)):
        if e0[i] <= 1:
            continue
        lo, hi = kmin, a.sum() / 2 * (1 + 1e-12) + 1e-9
        for _ in range(70):
            mid = (lo + hi) / 2
            if ev(mid)[i] > 1:
                lo = mid
            else:
                hi = mid
        k = (lo + hi) / 2
        V = np.linalg.eigh(s[:, None] * s[None] * np.exp(-k * D) / (2 * k))[1][:, ::-1][:, i]
        w = s * V
        n = w @ ((1 + k * D) * np.exp(-k * D) / (4 * k ** 3)) @ w
        out.append((k, w / np.sqrt(n)))
    return out


def claim2():
    rng = np.random.default_rng(91550)
    worst = np.zeros(7)
    count = 0
    ctrl = ctrln = 0
    for _ in range(1200):
        K = int(rng.integers(1, 6))
        m = 10 ** rng.uniform(0, 2.5)
        a = rng.dirichlet(np.ones(K) * .7) * m + 1e-9
        m = max(m, a.sum())
        t = np.r_[0, np.cumsum(10 ** rng.uniform(-2, 1, K - 1))]
        if rng.random() < .3:
            t = t + 10 ** rng.uniform(-3, 0)
        st = states(a, t)
        if not st:
            continue
        count += 1
        ks = np.array([s[0] for s in st])

        def psi(x):
            x = np.atleast_1d(x)
            return np.array([(np.exp(-k * abs(x[:, None] - t[None])) / (2 * k)) @ c for k, c in st])
        p0 = psi(0.)[:, 0]
        A = p0 ** 2
        eps = 1 - np.e * (A * np.exp(-2 * ks)).sum()
        pn = A / (ks + .5) ** 2
        g = 1 - (ks + .5) ** 2 * np.exp(1 - 2 * ks)
        ident = abs(eps - (1 - pn.sum() + (pn * g).sum()))
        # control: the identity with g replaced by the wrong exponent e^{1-k}
        # (only designs with e*J > 0.01, for the others both sides are trivially close to 1)
        if eps < 0.99:
            ctrln += 1
            ctrl += abs(eps - (1 - pn.sum() + (pn * (1 - (ks + .5) ** 2 * np.exp(1 - ks))).sum())) < 1e-6
        eta = np.sqrt(6 * eps)
        low = ks <= 1
        co = p0 / (ks + .5) * low
        G = [0.]
        ed = np.r_[t, t[-1] + 25]
        r = 0.
        for i in range(K - 1, -1, -1):
            H = max(abs(co @ psi(np.linspace(ed[i], ed[i + 1], 300))).max(), G[-1])
            r = max(r, H ** 3 / (G[-1] ** 3 + 3 * m * G[-1] * eta ** 2 + 14.2 * eta ** 3))
            G.append(H)
        rec = max(G[j + 1] / (5.13 * m ** ((1 - 3. ** -j) / 2) * eta) for j in range(K))
        gam = 1 - 3. ** (1 - K)
        row = [ident / 1e-9,
               (1 - pn[low].sum()) / eta ** 2,
               (pn * (ks ** 2 - .25) ** 2)[low].sum() / eta ** 2,
               max(abs(co @ p0 - 1) / 1.8, abs(co @ (ks * p0) - .5) / 2.01) / eta,
               r, rec, m ** -gam / 289 / eps]
        worst = np.maximum(worst, row)
    ok = count > 1000 and np.all(worst <= 1) and ctrln > 500 and ctrl == 0
    report(2, ok, f"{count} random designs, largest ratio to the proved bounds: identity error {worst[0]*1e-9:.1e}, "
           f"|b-u|^2 {worst[1]:.3f}, |z|^2 {worst[2]:.3f}, values at 0 {worst[3]:.3f}, gap lemma {worst[4]:.3f}, "
           f"heights {worst[5]:.3f}, final bound {worst[6]:.4f} (all must be <= 1). Control (wrong exponent in the identity) accepted in {ctrl} of {ctrln} designs")


# ---------------------------------------------------------------- claim 3
def design_bounds(K, m):
    """intervals for (mass, I) of the design of section 4, plus the exact ordering checks"""
    one = iv.mpf(1)
    mp_ = iv.mpf(3) * (m - 1) / 13
    eK = (1 - one / 3 ** (K - 1)) / 2
    logP = sum((iv.mpf(n) / 3 ** n * iv.log(iv.mpf(4)) for n in range(1, K)), iv.mpf(0))
    lm = iv.log(mp_)
    D = iv.exp(2 * (logP - eK * lm))
    H = [iv.sqrt(D)]
    L = []
    for j in range(K - 1):
        n = K - 1 - j
        H.append(iv.exp(iv.log(D * mp_ * H[-1] / 4 ** n) / 3))
        L.append(D / 2 ** n / H[-1] ** 2)
    top = H[-1]
    h, l = H[::-1], L[::-1]
    h[0] = one if (top.a <= 1 <= top.b) else None
    good = h[0] is not None
    a = [one / 2] + [iv.mpf(0)] * (K - 1)
    integral = iv.mpf(0)
    for i in range(K - 1):
        s, c = iv.sinh(l[i] / 2), iv.cosh(l[i] / 2)
        good &= h[i].a >= h[i + 1].b and l[i].b <= 1
        a[i] += (h[i] * c + h[i + 1]) / (2 * s) / h[i]
        a[i + 1] += (h[i] + h[i + 1] * c) / (2 * s) / h[i + 1]
        integral += ((h[i] ** 2 + h[i + 1] ** 2) * (iv.sinh(l[i]) - l[i]) / 2
                     - 2 * h[i] * h[i + 1] * (l[i] * c / 2 - s)) / s ** 2
    a[-1] += one / 2
    integral += h[-1] ** 2
    return sum(a, iv.mpf(0)), integral, good


def claim3():
    iv.dps = 500
    iv.sinh = lambda x: (iv.exp(x) - iv.exp(-x)) / 2
    iv.cosh = lambda x: (iv.exp(x) + iv.exp(-x)) / 2
    n = 0
    ok = True
    cmax = mpf(0)
    strict = []
    for q in (0, 1, 2, 4, 8, 16, 32, 64, 100):
        m = iv.mpf(160) * iv.mpf(10) ** q
        lm = iv.log(m)
        K0 = 1
        while not (iv.mpf(3) ** (K0 - 1)).a >= lm.b:
            K0 += 1
        for K in range(1, K0 + 1):
            mass, I, good = design_bounds(K, m)
            gam = 1 - iv.mpf(1) / 3 ** (K - 1)
            c = I / (1 + I) * iv.exp(gam * lm)      # upper bound for (1-eJ) m^gamma
            ok &= bool(good and mass.b <= m.a and c.b <= mpf('58.2'))
            cmax = max(cmax, mpf(c.b))
            n += 1
    # explicit budgets where K+1 masses beat K masses: design(K+1) against the bound of Theorem A
    for K, q in ((1, 7), (2, 21), (3, 63)):
        m = iv.mpf(10) ** q
        _, I, good = design_bounds(K + 1, m)
        low = iv.exp(-(1 - iv.mpf(1) / 3 ** (K - 1)) * iv.log(m)) / 289
        s = bool(good and (I / (1 + I)).b < low.a)
        ok &= s
        strict.append(f"C_{K}<C_{K+1} at m=1e{q}" if s else f"K={K} not shown")
    # negative control: the exponent of K+1 is not reached by the design with K atoms
    m = iv.mpf(10) ** 40
    _, I, _ = design_bounds(2, m)
    ctrl = (I / (1 + I) * iv.exp(iv.mpf(8) / 9 * iv.log(m))).a > 160
    ok &= bool(ctrl)
    report(3, ok, f"{n} designs (K up to K_0, m from 160 to 1.6e102) have mass <= m and "
           f"(1-eJ) m^gamma <= {mp.nstr(mp.ceil(cmax*100)/100, 6)} <= 58.2. With the bound of Theorem A: "
           + ", ".join(strict) + f". Control (2 atoms, exponent 8/9) {'fails as it should' if ctrl else 'DID NOT FAIL'}")
    iv.dps = 50


# ---------------------------------------------------------------- shooting, used by claims 4 and 5
def shoot(k, a, t, ctx):
    """u(0)=1, u'(0-)=k. Returns u'(t_K+)+k u(t_K) (zero at an eigenvalue) and int_0^inf u^2 (at an eigenvalue)"""
    v, d, I = ctx.mpf(1), k, ctx.mpf(0)
    for i in range(len(a)):
        d = d - a[i] * v
        if i + 1 < len(a):
            l = t[i + 1] - t[i]
            p, q = (v + d / k) / 2, (v - d / k) / 2
            E = ctx.exp(k * l)
            I += (p * p * (E * E - 1) + q * q * (1 - 1 / (E * E))) / (2 * k) + 2 * p * q * l
            v, d = p * E + q / E, k * (p * E - q / E)
    return d + k * v, I + v * v / (2 * k)


def J_mp(a, t):
    """J for atoms a at positions t with t[0] = 0"""
    a = [mpf(x) for x in a]
    t = [mpf(x) for x in t]
    f = lambda k: shoot(k, a, t, mp)[0]
    grid = [sum(a) / 2 * mpf(j) / 60 for j in range(1, 62)]
    val = [f(k) for k in grid]
    J = mpf(0)
    for i in range(60):
        if val[i] * val[i + 1] < 0:
            lo, hi, s = grid[i], grid[i + 1], mp.sign(val[i])
            for _ in range(20):
                mid = (lo + hi) / 2
                if mp.sign(f(mid)) == s:
                    lo = mid
                else:
                    hi = mid
            k = mp.findroot(f, (lo, hi), solver='anderson', tol=mpf(10) ** (-2 * mp.mp.dps + 14), maxsteps=100)
            J += mp.exp(-2 * k) / (1 / (2 * k) + shoot(k, a, t, mp)[1])
    return J


# ---------------------------------------------------------------- claim 4
def decimal_iv(x):
    return iv.mpf(x)


def J_lower(a, t):
    """rigorous lower bound: each bracket with a sign change of the shooting function contains an eigenvalue"""
    A = [iv.mpf(x) for x in a]
    T = [iv.mpf(x) for x in t]
    am, tm = [mpf(x) for x in a], [mpf(x) for x in t]
    f = lambda k: shoot(k, am, tm, mp)[0]
    top = sum(am) / 2 * mpf('1.001')
    grid = [top * j / 200 for j in range(1, 201)]
    val = [f(k) for k in grid]
    total = iv.mpf(0)
    S = iv.mpf(0)
    ks = []
    for i in range(199):
        if val[i] * val[i + 1] < 0:
            lo, hi, s = grid[i], grid[i + 1], mp.sign(val[i])
            for _ in range(90):
                mid = (lo + hi) / 2
                if mp.sign(f(mid)) == s:
                    lo = mid
                else:
                    hi = mid
            lo -= mpf(10) ** -24
            hi += mpf(10) ** -24
            fl, fh = shoot(iv.mpf(lo), A, T, iv)[0], shoot(iv.mpf(hi), A, T, iv)[0]
            if not (fl.b < 0 < fh.a or fh.b < 0 < fl.a):
                return None
            K = iv.mpf([lo, hi])
            c2 = iv.exp(-2 * K) / (1 / (2 * K) + shoot(K, A, T, iv)[1])
            total += c2
            S += (1 - 2 * K) * c2
            ks.append(mp.nstr((lo + hi) / 2, 6))
    return total, S, ks


def claim4():
    iv.dps = 50
    mp.mp.dps = 50
    D = [(4, ('1.2619', '2.7381'), ('0', '1.62905'), '0.251827'),
         (12, ('2.54168', '8.263', '1.19532'), ('0', '0.61103', '3.39992'), '0.305940'),
         (16, ('3.18256', '10.7286', '2.08884'), ('0', '0.46864', '2.38755'), '0.317641'),
         (40, ('6.9761', '26.1791', '6.8448'), ('0', '0.19487', '0.94861'), '0.344094')]
    ok = True
    txt = []
    for m, a, t, low in D:
        r = J_lower(a, t)
        # the masses are exact decimals, so the budget is compared in exact fractions
        good = r is not None and sum(map(Fraction, a)) <= m and r[0].a >= decimal_iv(low).b
        ok &= bool(good)
        txt.append(f"C(m={m})>={low} ({len(a)} atoms)")
        if m == 4:
            ok &= bool(r[1].a > 0)
            ks4 = r[2]
    pc = iv.mpf(3) / 4 * iv.exp(iv.mpf(1) / 4) * iv.mpf('0.251827')
    ok &= bool(pc.a > mpf('0.2425'))
    # controls: a wrong target and a design above the budget must be rejected
    r = J_lower(D[0][1], D[0][2])
    ctrl = r[0].b < decimal_iv('0.2519').a and not sum(map(Fraction, ('1.2619', '2.7382'))) <= 4
    ok &= bool(ctrl)
    report(4, ok, "interval bounds " + ", ".join(txt) + f". The design for m=4 has the states k={ks4} and S>0. "
           f"Number in section 7: (3/4)e^(1/4)*0.251827 > 0.2425. Controls (target 0.2519, mass 4.0001) {'are rejected' if ctrl else 'NOT rejected'}")


# ---------------------------------------------------------------- claim 5
def lattice_F(d, pos, L):
    """F_L for deficits d at integer sites pos: v = w^2 (w^2-D)^{-1} d v, w^2 = 2+2cosh(s)"""
    d = np.asarray(d, float)
    pos = np.asarray(pos)
    R = abs(pos[:, None] - pos[None])
    q = np.sqrt(d)

    def ev(s):
        w2 = 2 + 2 * np.cosh(s)
        return np.linalg.eigvalsh(w2 * q[:, None] * q[None] * np.exp(-s * R) / (2 * np.sinh(s)))[::-1]
    F = 0.
    lo0 = 1e-9
    e0 = ev(lo0)
    for i in range(len(d)):
        if e0[i] <= 1:
            continue
        lo, hi = lo0, 5.
        for _ in range(70):
            mid = (lo + hi) / 2
            if ev(mid)[i] > 1:
                lo = mid
            else:
                hi = mid
        s = (lo + hi) / 2
        w2 = 2 + 2 * np.cosh(s)
        V = np.linalg.eigh(w2 * q[:, None] * q[None] * np.exp(-s * R) / (2 * np.sinh(s)))[1][:, ::-1][:, i]
        c = q * V                                 # v_j = (sign) sum_i c_i e^{-s|j-pos_i|}
        E = np.exp(-s * R)
        norm = c @ (E * (R + 1 / np.tanh(s))) @ c - (d * (E @ c) ** 2).sum()
        F += (c @ np.exp(-s * (pos + L))) ** 2 / norm
    return F


def lattice_dense(d, pos, L, pad):
    n = 2 * pad + 1
    M = np.ones(n)
    M[np.asarray(pos) + pad] -= d
    A = 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
    A = A / np.sqrt(M)[:, None] / np.sqrt(M)[None]
    w, V = np.linalg.eigh(A)
    return (V[pad - L, w > 4 + 1e-4] ** 2).sum()


def claim5():
    ok = True
    txt = []
    for th, a, t in ((1, (1.2619, 2.7381), (0, 1.62905)), (4, (3.18256, 10.7286, 2.08884), (0, .46864, 2.38755))):
        J = float(J_mp([repr(x) for x in a], [repr(x) for x in t]))
        err = []
        for L in (100, 400, 1600, 6400):
            pos = np.rint(np.array(t) * L).astype(int)
            err.append(abs(L * lattice_F(np.array(a) / 4 / L, pos, L) - J))
        ok &= err[-1] < 1e-3 * J and err[-1] < err[0] / 8
        txt.append(f"theta={th}: |L F_L - J| = {err[0]:.1e} at L=100 and {err[-1]:.1e} at L=6400")
    L = 12
    d = np.array([1.2, 2.8]) / 4 / L
    pos = np.array([0, 19])
    f1, f2 = lattice_F(d, pos, L), lattice_dense(d, pos, L, 500)
    ok &= abs(f1 - f2) < 1e-9
    rng, rnd, cnt = np.random.default_rng(3), 0.0, 0
    while cnt < 10:
        n, th = int(rng.integers(2, 6)), float(rng.uniform(.5, 5))
        a = 4 * th * rng.dirichlet(np.ones(n))
        t = np.sort(np.rint(rng.uniform(0, 4, n) * 100)) / 100
        if n > 1 and np.min(np.diff(t)) < .05:
            continue
        cnt += 1
        # the source is at distance s = 1 + t[0] from the first atom, rescale to distance 1
        s = 1 + t[0]
        J = float(J_mp([repr(float(x * s)) for x in a], [repr(float((x - t[0]) / s)) for x in t])) / s
        rnd = max(rnd, abs(3200 * lattice_F(a / 4 / 3200, np.rint(t * 3200).astype(int), 3200) - J))
    ok &= rnd < 1e-4
    txt.append(f"10 random designs with 2 to 5 atoms and theta in (0.5, 5): largest error {rnd:.1e} at L=3200")
    # negative control: a source on the wrong site changes the value
    ctrl = abs(lattice_F(d, pos, L + 1) - f2) > 1e-4
    ok &= ctrl
    report(5, ok, "; ".join(txt).replace("; ", ", ") + f". Formula against a dense matrix: {abs(f1-f2):.1e}")


# ---------------------------------------------------------------- claim 6
def green(k, a, t, x, raw=False):
    """(q, q') at x >= -1 (right limits) for (H_a - z) q = delta_{-1}, z = -k^2"""
    def down(x0):
        p = max(t[-1], x0)
        f = mp.exp(-k * (p - t[-1]))
        g = -k * f
        for y, w in reversed(list(zip(t, a))):
            if y <= x0:
                break
            c, s = mp.cosh(k * (p - y)), mp.sinh(k * (p - y))
            f, g, p = f * c - g * s / k, g * c - f * k * s, y
            g += w * f
        c, s = mp.cosh(k * (p - x0)), mp.sinh(k * (p - x0))
        return f * c - g * s / k, g * c - f * k * s
    f1, g1 = down(mpf(-1))
    f, g = down(x)
    w = k * f1 - g1
    return (w, f1) if raw else (f / w, g / w)


def circles(ks, n=40):
    for i, k0 in enumerate(ks):
        r = min([k0 / 2] + [abs(k0 - o) / 2 for o in ks if o != k0])
        for j in range(n):
            u = r * mp.expjpi(2 * mpf(j) / n)
            yield i, k0 + u, 2 * (k0 + u) * u / n      # -dz/(2 pi i)


def moments(a, t, x, ks, jmax):
    """rows j: E_j, D_j, C_j of section 6"""
    out = [[mpf(0)] * 3 for _ in range(jmax + 1)]
    for _, k, w in circles(ks):
        q, dq = green(k, a, t, x)
        for j in range(jmax + 1):
            c = w * (-k * k) ** j
            for i, v in enumerate((q * q, q * dq, dq * dq)):
                out[j][i] += c * v
    return [[mp.re(v) for v in row] for row in out]


def bound_states(a, t):
    W = lambda k: green(k, a, t, mpf(-1), raw=True)[0]
    M = sum(a)
    g = [M / 2 * mpf(i) / 300 * mpf("1.0001") for i in range(1, 301)]
    v = [W(k) for k in g]
    return [mp.findroot(W, (g[i], g[i + 1]), solver="anderson", tol=1e-40) for i in range(299) if v[i] * v[i + 1] < 0]


def kernel(k, a, t, x, y):
    """R_z(x, y) for -1 <= x <= y"""
    f, g, p = mpf(1), k, mpf(-1)                 # left solution, from the source to x
    for s, w in list(zip(t, a)) + [(None, 0)]:
        end = x if s is None or s > x else s
        c, h = mp.cosh(k * (end - p)), mp.sinh(k * (end - p))
        f, g, p = f * c + g * h / k, g * c + f * k * h, end
        if s is None or s > x:
            break
        g -= w * f
    w0, _ = green(k, a, t, mpf(-1), raw=True)
    # green(...)[0] is f_right(y)/w0 and w0 is the Wronskian y1' y2 - y1 y2' (constant in x)
    return f * green(k, a, t, y)[0]


def dipole(a, t, ks, x, e):
    """second variation Q for eta = delta_x - delta_{x+e}, divided by the leading term G(x) e of (6.2)"""
    Q = G = mpf(0)
    for _, k, w in circles(ks):
        q1, q2 = green(k, a, t, x)[0], green(k, a, t, x + e)[0]
        Q += w * (q1 * q1 * kernel(k, a, t, x, x) - 2 * q1 * q2 * kernel(k, a, t, x, x + e)
                  + q2 * q2 * kernel(k, a, t, x + e, x + e))
        G += w * q1 * q1
    return mp.re(Q), mp.re(G) * e


def claim6():
    mp.mp.dps = 30
    rng = np.random.default_rng(6)
    worst = dict(ode=0, jump=0, grad=0, div=0, mass=0, second=0)
    slope = mpf(0)
    ok, ctrl, far, nst = True, mpf(1), True, []
    h, tiny = mpf(10) ** -6, mpf(10) ** -18
    done = 0
    while done < 12:
        t = [mpf(0)] + [mpf(float(y)) for y in np.sort(rng.uniform(.4, 3.5, 2))]
        a = [mpf(float(y)) for y in rng.uniform(.5, 2, 3)]
        ks = bound_states(a, t)
        if t[2] - t[1] < .1 or not ks or min(ks) < .15 or (len(ks) > 1 and min(np.diff([float(k) for k in ks])) < .1):
            continue
        done += 1
        nst.append(len(ks))
        x = (t[1] + t[2]) / 2
        m0, mp1, mm1 = moments(a, t, x, ks, 3), moments(a, t, x + h, ks, 2), moments(a, t, x - h, ks, 2)
        for j in range(3):
            d = [(mp1[j][i] - mm1[j][i]) / (2 * h) for i in range(3)]
            worst["ode"] = max(worst["ode"], abs(d[0] - 2 * m0[j][1]), abs(d[1] - m0[j][2] + m0[j + 1][0]),
                               abs(d[2] + 2 * m0[j + 1][1]))
        L, R = moments(a, t, t[1] - tiny, ks, 1), moments(a, t, t[1], ks, 1)
        for j in range(2):
            worst["jump"] = max(worst["jump"], abs(R[j][1] - L[j][1] + a[1] * R[j][0]),
                                abs(R[j][2] - L[j][2] + a[1] * (R[j][1] + L[j][1])))
        ctrl = min(ctrl, abs(R[0][1] - L[0][1] - a[1] * R[0][0]))           # wrong sign of the atom term
        # G is the derivative of J when mass is added at x, S is the derivative under mass scaling plus dilation
        def val(aa, tt):
            kk = [k for k in bound_states(aa, tt) if k > .1]
            return sum(mp.re(w * green(k, aa, tt, mpf(-1))[0]) for _, k, w in circles(kk))
        e = mpf(10) ** -7
        f = lambda s: val([a[0], a[1], s, a[2]], [t[0], t[1], x, t[2]])
        worst["grad"] = max(worst["grad"], abs((f(e) - f(-e)) / (2 * e) - m0[0][0]))
        J_n = [mpf(0)] * len(ks)
        for i, k, w in circles(ks):
            J_n[i] += w * green(k, a, t, mpf(-1))[0]
        S = sum((1 - 2 * k) * mp.re(v) for k, v in zip(ks, J_n))
        f = lambda s: val([s * y for y in a], [y / s for y in t])
        worst["mass"] = max(worst["mass"], abs((f(1 + e) - f(1 - e)) / (2 * e) - S))
        # (6.2): Q = G(x) e + c e^2 + O(e^3) for a dipole of length e
        r = [(lambda z: (z[0] - z[1]) / e2 ** 2)(dipole(a, t, ks, x, e2)) for e2 in (mpf('1e-3'), mpf('1e-4'))]
        worst["second"] = max(worst["second"], abs(r[0]))
        slope = max(slope, abs(r[0] - r[1]))
        # the coefficient Q against a second difference of J
        if done <= 3:
            # second difference of J for a dipole of finite length
            e2, s2 = mpf('0.1'), mpf('1e-4')
            f = lambda s: val([a[0], a[1], s, -s, a[2]], [t[0], t[1], x, x + e2 * (t[2] - x), t[2]])
            Q = dipole(a, t, ks, x, e2 * (t[2] - x))[0]
            ok &= abs((f(s2) + f(-s2) - 2 * f(mpf(0))) / (2 * s2 ** 2) - Q) < 1e-5 * (1 + abs(Q))
        far &= moments(a, t, t[2] + 60 / min(ks), ks, 0)[0][0] < 0
        # (6.4): interpolating polynomials from the moments, remainder of AB - D^2 modulo Pi
        n2 = 2 * len(ks)
        mom = moments(a, t, x, ks, n2 - 1)
        Pi = [mpf(1)]
        for k in ks:
            for _ in range(2):
                Pi = [p + k * k * q for p, q in zip(Pi + [mpf(0)], [mpf(0)] + Pi)]   # highest degree first
        poly = []
        for i in range(3):
            # F/Pi = -(E_0/z + E_1/z^2 + ...) at infinity
            poly.append([-sum(Pi[r] * mom[c - r][i] for r in range(c + 1)) for c in range(n2)])
        A, D, B = poly
        q0 = green(ks[0] * (1 + mpf(10) ** -12), a, t, x)
        rem = [sum(A[r] * B[c - r] - D[r] * D[c - r] for r in range(max(0, c - n2 + 1), min(c, n2 - 1) + 1))
               for c in range(2 * n2 - 1)]
        size = max(abs(v) for v in rem)
        for c in range(n2 - 1):
            lead = rem[c]
            for r in range(n2 + 1):
                rem[c + r] -= lead * Pi[r]
        worst["div"] = max(worst["div"], max(abs(v) for v in rem[n2 - 1:]) / size)
        ev = lambda F, z: mp.polyval(F, z)
        z0 = -ks[0] ** 2
        ok &= abs(ev(D, z0) / ev(A, z0) - q0[1] / q0[0]) < 1e-9
    ok &= worst["ode"] < 1e-9 and worst["jump"] < 1e-14 and worst["grad"] < 1e-9 and worst["mass"] < 1e-9
    ok &= worst["second"] < 1 and slope < 1e-2
    ok &= worst["div"] < 1e-12 and far and ctrl > 1e-6 and 2 in nst
    report(6, ok, f"identities of section 6 on 12 random designs with bound states {sorted(set(nst))} in number (floating point, "
           + "30 digits): " + ", ".join(f"{k} {mp.nstr(v, 2)}" for k, v in worst.items())
           + f" (the last one is the coefficient |Q - G e| / e^2 of (6.2), it is stable to {mp.nstr(slope, 2)}), Q agrees with a second difference of J. G < 0 far out in all cases. Control with the wrong jump sign is off by at least {mp.nstr(ctrl, 2)}. "
           + "Theorem C itself rests on the written proof")


if __name__ == "__main__":
    for c in (claim1, claim2, claim3, claim4, claim5, claim6):
        c()
    good = len(RESULTS) == 6 and all(RESULTS.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
    sys.exit(0 if good else 1)
