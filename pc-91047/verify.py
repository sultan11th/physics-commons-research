#!/usr/bin/env python3
"""Checker for: c_n -> b_2, the root of int_0^oo exp(-b u)(u-2)/Gamma(u) du = 0.  Run: python3 -I verify.py
The theorem rests on the written proof in proof.md. This program certifies the numbers used there and tests its lemmas.
Parts marked PROOF use interval or exact rational arithmetic. Parts marked TEST are floating-point tests of statements proved in proof.md."""
import json, math, os, random, sys, time
from fractions import Fraction as Fr
import numpy as np, mpmath
from mpmath import mp, iv, mpf
iv.dps = 60; mp.dps = 50
T0 = time.time(); HERE = os.path.dirname(os.path.abspath(__file__)); RES = {}
def report(n, ok, text):
    RES[n] = bool(ok); print("CLAIM %d: %s %s  [%.0f s]" % (n, "PASS" if ok else "FAIL", text, time.time() - T0), flush=True)
def frac(x):                                # exact value of an interval end
    s, m, e, _ = x._mpi_[0]; return Fr((-1) ** s * int(m)) * Fr(2) ** int(e)
def show(x, d, up):                         # decimal string with d digits, rounded outward (up=True: upper bound, False: lower bound)
    k = frac(x) * 10 ** d; k = math.ceil(k) if up else math.floor(k); t = str(abs(k)).rjust(d + 1, "0"); return ("-" if k < 0 else "") + t[:-d] + "." + t[-d:]
def q(x):                                   # rational -> interval
    x = Fr(x); return iv.mpf(x.numerator) / iv.mpf(x.denominator)
# ---------------------------------------------------------------- interval enclosure of 1/Gamma at positive rationals
BER = [Fr(1, 6), Fr(-1, 30), Fr(1, 42), Fr(-1, 30), Fr(5, 66), Fr(-691, 2730), Fr(7, 6), Fr(-3617, 510), Fr(43867, 798),
       Fr(-174611, 330), Fr(854513, 138), Fr(-236364091, 2730), Fr(8553103, 6), Fr(-23749461029, 870), Fr(8615841276005, 14322)]
def rgamma_iv(u):
    """1/Gamma(u), u>0 rational. Shift to x=u+30 and Stirling series. For real x>0 the remainder is between 0 and the first omitted term."""
    u = Fr(u); assert u > 0
    x = u + 30; X = q(x); pr = iv.mpf(1)
    for i in range(30): pr *= q(u + i)
    s = (X - q(Fr(1, 2))) * iv.log(X) - X + iv.log(2 * iv.pi) / 2
    for k in range(1, 15): s += q(BER[k - 1] / (2 * k * (2 * k - 1))) / X ** (2 * k - 1)
    k = 15; t = q(BER[k - 1] / (2 * k * (2 * k - 1))) / X ** (2 * k - 1)
    s += iv.mpf([min(0, t.a), max(0, t.b)])
    return pr * iv.exp(-s)
# ---------------------------------------------------------------- quadrature rule with rational nodes and exactly computed moment defects
NG = 30
def gauss_rule():
    mp.dps = 45; out = []
    for i in range(NG):
        x = mpmath.cos(mpmath.pi * (i + mpf(3) / 4) / (NG + mpf(1) / 2))
        for _ in range(8):                   # Newton steps, Legendre polynomials by recursion
            p0, p1 = mpf(1), x
            for l in range(2, NG + 1): p0, p1 = p1, ((2 * l - 1) * x * p1 - (l - 1) * p0) / l
            d = NG * (x * p1 - p0) / (x * x - 1); x -= p1 / d
        w = 2 / ((1 - x * x) * d * d)
        out.append((Fr(int(mpmath.nint(x * mpf(10) ** 40)), 2 * 10 ** 40), Fr(int(mpmath.nint(w * mpf(10) ** 40)), 2 * 10 ** 40)))
    mp.dps = 50; return out
RULE = gauss_rule()
DEF = []                                    # |sum w t^k - int_{-1/2}^{1/2} t^k|, exact, for k < 2 NG
for k in range(2 * NG):
    ex = Fr(0) if k % 2 else Fr(2, (k + 1) * 2 ** (k + 1)); DEF.append(abs(sum(w * t ** k for t, w in RULE) - ex))
SW = sum(abs(w) for _, w in RULE)
RHO = 3
def quad_iv(b, poly, s=0, U=40):
    """Enclosure of int_0^oo exp(-b u) p(u)/Gamma(u+s) du for rational b in [-1,3], p(u)=prod (u-c), c in poly, integer 0<=s<=2."""
    b = Fr(b); assert -1 <= b <= 3 and 0 <= s <= 2 and len(poly) <= 4 and all(abs(c) <= 3 for c in poly)
    tot = iv.mpf(0)
    for j in range(U):
        c = Fr(2 * j + 1, 2); S = iv.mpf(0)
        for t, w in RULE:
            u = c + t; p = Fr(1)
            for r in poly: p *= u - r
            S += q(w * p) * iv.exp(-q(b * u)) * rgamma_iv(u + s)
        # bound of the integrand on |z-c|<=3: 1/Gamma(z+s)=(z+s)...(z+s+3)/Gamma(z+s+4), Re(z+s+4)>=1.5,
        # |1/Gamma(x+iy)| <= (1/Gamma(x)) sqrt(sinh(pi y)/(pi y)) for x>=1, 1/Gamma(x) <= 1.13 for x>0
        R = c + RHO; B = q(Fr(113, 100)) * iv.sqrt(((iv.exp(3 * iv.pi) - iv.exp(-3 * iv.pi)) / 2) / (3 * iv.pi))
        for i in range(4): B *= q(R + s + i)
        for r in poly: B *= q(R + abs(r))
        B *= iv.exp(q(max(-b * (c - RHO), -b * (c + RHO))))
        err = sum(DEF[k] / Fr(RHO) ** k for k in range(2 * NG)) + (SW + 1) * Fr(1, 6) ** (2 * NG) * Fr(6, 5)
        E = B * q(err); tot += S + iv.mpf([-E.b, E.b])
    # tail u>=40: Gamma(u+s)>=Gamma(u)>=39! exp(3.6(u-40)) (psi(x)>=log x-1/x>3.6), |p(u)|<=(u+3)^d<=43^d exp(0.1(u-40)) for d<=4, exp(-b u)<=exp(40) exp(u-40)
    E = q(Fr(43 ** max(3, len(poly)), 2 * math.factorial(39))) * iv.exp(40); return tot + iv.mpf([-E.b, E.b])
pos = lambda I: I.a > 0
neg = lambda I: I.b < 0
# ---------------------------------------------------------------- claim 1: the constants (PROOF)
B2 = "-0.0583328181207064623453"; BS = "1.4194974462722288437153"
def claim1():
    st = Fr(1, 10 ** 21); ok = True
    for c, r in ((Fr(B2), 2), (Fr(BS), 1)):
        ok &= pos(quad_iv(c - st, (r,))) and neg(quad_iv(c + st, (r,)))
    ok &= not pos(quad_iv(Fr(B2) + st, (2,)))                 # negative control: wrong side of the root
    ok &= Fr(-6, 100) < Fr(B2) - st and Fr(B2) + st < Fr(-5, 100) and Fr(BS) + st < 2
    gap = q(Fr(BS)) - iv.log(2) - q(Fr(B2)) + iv.mpf([-3e-21, 3e-21]); ok &= pos(gap - q(Fr("0.78468308383298"))) and neg(gap - q(Fr("0.784683083833")))
    report(1, ok, "constants (PROOF): b_2 = %s +- 1e-21, b_* = %s +- 1e-21, (b_*-log 2) - b_2 in (0.78468308383298, 0.784683083833)" % (B2, BS))
# ---------------------------------------------------------------- claim 2: kernel lemma (N2 PROOF, grid TEST)
def kern(k, t, c, U=45.0, h=1 / 64):
    """Phi_k(t) by Gauss panels in double precision, k=None is infinity."""
    x, w = GL; ed = np.arange(-t, U, 0.5); v = (ed[:, None] + 0.25 + 0.25 * x[None]).ravel(); W = np.tile(w * 0.25, len(ed))
    return float(np.sum(W * np.exp(-c * v) * RG(v) / (1.0 if k is None else v + k)))
GL = np.polynomial.legendre.leggauss(12)
def RG(v):
    from scipy.special import rgamma
    return rgamma(v)
def claim2():
    n2 = quad_iv(0, (0, 1), 2); ok = pos(n2); lo = 9e9; b2 = float(B2)     # (u-1)/((u+1)Gamma(u)) = u(u-1)/Gamma(u+2)
    for c in (b2 - 1e-3, -0.2, -0.4228, -1.0, -2.0):
        for k in (0, 1, 2, 3, 4, 7, 20, 300, None):
            for t in np.linspace(0, 2, 41): lo = min(lo, kern(k, float(t), c) * (1 + (k or 0)))
    ok &= lo > 0; bad = kern(1, 2.0, b2 + 0.01); ok &= bad < 0             # negative control: positivity fails above b_2
    report(2, ok, "kernel lemma: int (u-1)/((u+1)Gamma(u)) du >= %s (PROOF), smallest kernel value on the grid %.2e > 0 (TEST), control at b_2+0.01: %.2e < 0" % (show(n2.a, 12, False), lo, bad))
# ---------------------------------------------------------------- claim 3: converse, phase count and limit identity (TEST)
def claim3(trials=1500):
    rng = np.random.default_rng(5); ok = True; worst = 9; cmin = 9; idm = 0; nt = 0
    for _ in range(trials):
        n = int(rng.integers(3, 26)); e = (n - 1) / 2; V = rng.normal(size=(n, 2)) * np.exp(rng.normal() * 0.7 - 0.5)
        if rng.random() < .5: V *= np.exp(rng.normal(size=(n, 1)) * 0.5)
        lam = np.linalg.eigvals(np.diag(np.arange(n) - e) - 1j * V @ V.T); eta = -lam.imag; rho = np.sort(e - lam.real); a = eta.min()
        if a < 1e-7 or eta.max() > 1e3: continue
        nt += 1; ph = lambda v: np.sum(np.angle(v + (e - lam.real) + 1j * eta))
        for m in range(n):
            s = ph(-m) / math.pi; d = min(s - m, m + 1 - s); worst = min(worst, d); ok &= d > -1e-7
        j = np.arange(1, n + 1); ok &= bool(np.all(rho <= j + 4 * np.sqrt(j) + 5) and np.all(rho >= j / 2 - 2))
        v = float(rng.uniform(0.2, 4)); P = np.prod(v + e - lam); w2 = (V ** 2).sum(1)[::-1]
        B = np.prod(v + np.arange(n)) * np.sum(w2 / (v + np.arange(n))); idm = max(idm, abs(B - P.imag) / abs(P)); cmin = min(cmin, math.pi / a - math.log(n))
    ok &= idm < 1e-7 and nt > trials // 2 and cmin > float(B2)
    # two-block limit identity: with F=F_1F_2, (b_1+b_2')F-F' = g_1F_2+g_2F_1, and int_{-r}^oo e^{-bv}(g_1F_2+g_2F_1)dv=0 at the first zero -r of F
    M = 6; b1, bb = 0.05, 1.5 / M
    from scipy.special import gamma, rgamma
    g2 = lambda v: rgamma((v + 1) / M); g1 = lambda v: gamma((v + 1) / M + 1) / (v + 1) * rgamma(v)
    x, wt = GL
    def tail(g, b, v0):
        ed = np.arange(v0, v0 + 60, .5); v = (ed[:, None] + .25 + .25 * x[None]).ravel(); return float(np.sum(np.tile(wt * .25, len(ed)) * np.exp(-b * (v - v0)) * g(v)))
    F1 = lambda v: tail(g1, b1, v); F2 = lambda v: tail(g2, bb, v)
    ts = np.linspace(0.005, 2.6, 520); s = [F1(-t) * F2(-t) for t in ts]; i = next(i for i in range(519) if s[i] * s[i + 1] < 0); lo, hi = ts[i], ts[i + 1]
    for _ in range(50):
        md = (lo + hi) / 2
        if F1(-md) * F2(-md) * s[i] > 0: lo = md
        else: hi = md
    r = lo; ed = np.arange(-r, 40, .5); v = (ed[:, None] + .25 + .25 * x[None]).ravel(); w = np.tile(wt * .25, len(ed)) * np.exp(-(b1 + bb) * v)
    h = np.array([g1(t) * F2(t) + g2(t) * F1(t) for t in v]); val = abs(np.sum(w * h)) / np.sum(w * abs(h)); ok &= val < 1e-9 and r <= 2 + 1e-9
    report(3, ok, "TESTS of the converse (its proof is Part A of proof.md): phase bounds, distance bounds and Im P = Q tr K on %d random designs (smallest margin %.1e, smallest c_n %.3f > b_2), edge identity residual %.1e at r_1=%.6f" % (nt, worst, cmin, val, r))
# ---------------------------------------------------------------- claim 4: construction (edge integrals PROOF, lemmas TEST)
def logQ_sign(S, v):
    """log|prod(v+s)| and its sign for an array v."""
    d = v[:, None] + S[None, :]; a = np.abs(d); a[a == 0] = 1e-300; return np.log(a).sum(1), 1 - 2 * ((d < 0).sum(1) % 2)
def f_sign(S, kap, y, W=120.0, h=1 / 32):
    """sign of sec(aD)Q_S at depth y (trapezoid rule for (B1), kap=pi/(2a)), and |f|/int|integrand|."""
    u = np.arange(-W, W + h / 2, h) + 1e-7; L, s = [], []
    for i in range(0, len(u), 512):
        l, t = logQ_sign(S, u[i:i + 512] - y); L.append(l); s.append(t)
    L = np.concatenate(L) - kap * np.abs(u) - np.log1p(np.exp(-2 * kap * np.abs(u))); w = np.exp(L - L.max()); x = np.dot(np.concatenate(s), w)
    return (1 if x > 0 else -1), abs(x) / w.sum()
def Gstar(S, y, kap):
    p = np.sort(y - S[S < y]); r = np.sort(S[S > y] - y); k = len(p)
    if k > len(r): return None
    ts = np.abs(1 / r[:k] - 1 / p).sum() + (1 / r[k:]).sum(); return k, kap - ts, kap - (1 / r).sum() + (1 / p).sum()
def claim4():
    from scipy.special import gamma, rgamma
    i2 = quad_iv(2, (1,)); ok = neg(i2)                                                   # I_1(2)<0, PROOF
    # (N3) PROOF: I(b)=int e^{-bu}(u-1)(u-3)/Gamma > 0 on [b_2, b_2+1/8]. Taylor at two centres c, |b-c|<=1/32+1e-20, I'=-int u(u-1)(u-3)...,
    # |I''| <= K = int u^2((u-2)^2+1)e^{-b_2 u}/Gamma, since |(u-1)(u-3)| <= (u-2)^2+1 and b>=b_2.
    b0 = Fr(B2) - Fr(1, 10 ** 21); dl = q(Fr(1, 32) + Fr(1, 10 ** 20)); K = quad_iv(b0, (0, 0, 2, 2)) + quad_iv(b0, (0, 0)); lows = []
    for c in (Fr(B2) + Fr(1, 32), Fr(B2) + Fr(3, 32)):
        J = quad_iv(c, (0, 1, 3)); lows.append((quad_iv(c, (1, 3)) - iv.mpf(max(abs(J.a), abs(J.b))) * dl - K * dl * dl / 2).a)
    n3 = min(lows); ok &= n3 > 0
    x, wt = GL; b2 = float(B2)
    def edge(h, b, t):
        ed = np.arange(-t, 60, .5); v = (ed[:, None] + .25 + .25 * x[None]).ravel(); return float(np.sum(np.tile(wt * .25, len(ed)) * np.exp(-b * (v + t)) * h(v)))
    # (a) sign pattern of block 1 at b_1=b_2+eps/2 for finite M, and of block 2 (Lemmas 11, 12). Control: the pattern fails for b_1 < b_2.
    for eps, M in ((0.2, 100), (0.05, 800)):
        h = lambda v: gamma(1 + (v + 1) / M) / (v + 1) * rgamma(v)
        ok &= edge(h, b2 + eps / 2, 0) > 0 and all((-1) ** k * edge(h, b2 + eps / 2, k + 1.0) > 0 for k in range(1, 26))
        ok &= not edge(h, b2 - eps, 2.0) < 0
    ok &= all((-1) ** k * edge(rgamma, 2.0, float(k)) > 0 for k in range(26))
    # (b) Lemma 8 on random sets
    rng = np.random.default_rng(8); n8 = 0
    while n8 < 60:
        gm = rng.integers(1, rng.integers(2, 7), size=int(rng.integers(8, 60))); S = np.cumsum(gm).astype(float); m = len(S)
        k = int(rng.integers(1, m // 2 + 1)); y = (S[k - 1] + S[k]) / 2; g0 = Gstar(S, y, 0.0); kap = -g0[1] + rng.uniform(13, 22); _, gs, g = Gstar(S, y, kap)
        if gs < math.pi + 1 or 16 * math.exp(math.pi ** 2 / 16) * g * math.exp(-(gs - math.pi) / 2) >= 1: continue
        n8 += 1; sg, _ = f_sign(S, kap, y); ok &= sg == (-1) ** k
    # (c) Lemma 9 on a set with the densities of the proof (steps 4, 3, 2, then 1,2, then 2), at and between the breakpoints
    A = [1]; X = []
    for st, top in (((4,), 20), ((3,), 600), ((2,), 20000), ((1, 2), 200000), ((2,), 2500000)):
        while A[-1] < top:
            for d in st: A.append(A[-1] + d)
        X.append(A[-1])
    A2 = np.array(A, float); al = np.ones(int(A2[-1]) + 1, bool); al[A2.astype(int)] = False; A1 = np.nonzero(al)[0].astype(float); lowest = 9e9
    dens = [(1 / 4, 1 / 3), (1 / 3, 1 / 2), (1 / 2, 2 / 3), (2 / 3, 1 / 2)]
    for S in (A2, A1):
        L = (1 / S[S > 0]).sum()
        for y0 in [X[i] * f for i in range(4) for f in (.7, .95, 1, 1.001, 1.05, 1.4, 2.5, 4)] + [5, 50, 150]:
            i = int(np.searchsorted(S, y0)); y = (S[i - 1] + S[i]) / 2; k, gs, g = Gstar(S, y, L); D = max([abs(u - v) for (u, v), Xm in zip(dens, X) if y / 2 < Xm < 1.5 * y] + [0])
            sg = (1 / S[(S > 0) & (S < y)]).sum(); lowest = min(lowest, gs - (sg - D * math.log(y))); ok &= g <= 2 * math.log(y) + 6
    ok &= lowest > -8
    # (d) Lemma 7: f_j(e-t) against its limit for block 2 with M=3 (levels 1,4,7,...), kappa=sum 1/s + tau_2
    M = 3; t2 = 2 / M + float(mpmath.digamma(mpf(1) / M)) / M; dev = []
    lim = [edge(lambda v: rgamma((v + 1) / M), 2 / M, t) for t in (0.0, 1.0, 2.5, 4.0)]
    for N in (10 ** 2, 10 ** 3, 10 ** 4):
        S = np.arange(1, N, M).astype(float); kap = (1 / S).sum() + t2; r = []
        for t in (0.0, 1.0, 2.5, 4.0):
            v = np.arange(-t - 12, 60, 1 / 200) + 1e-7; l, s = [], []
            for i in range(0, len(v), 1000):
                p, q_ = logQ_sign(S, v[i:i + 1000]); l.append(p); s.append(q_)
            E = np.concatenate(l) - np.log(S).sum() - kap * v - np.logaddexp(0, -2 * kap * (v + t)) - t * 2 / M; r.append(np.dot(np.concatenate(s), np.exp(E)) / 200 * float(mpmath.rgamma(mpf(1) / M)))
        dev.append(max(abs(p - q_) for p, q_ in zip(r, lim)))
    ok &= dev[2] < dev[1] < dev[0] and dev[2] < 0.05
    report(4, ok, "certified numbers and TESTS for the construction (its proof is Part B of proof.md): int e^{-bu}(u-1)(u-3)/Gamma >= %s for b_2<=b<=b_2+1/8 and int e^{-2u}(u-1)/Gamma <= %s (PROOF), sign patterns, Lemma 8 on %d sets, Lemma 9 constant %.2f, Lemma 7 errors %s (TESTS)" % (show(n3, 6, False), show(i2.b, 10, True), n8, lowest, ["%.3f" % d for d in dev]))
# ---------------------------------------------------------------- claim 5: explicit design for n=2001, exact rational arithmetic (PROOF)
def exact_f(S, n, a):
    """Integer coefficients (up to a positive factor) of sec(a d/dz)Q_S in the variable w=2z=(n-1)-2*depth."""
    Q = [1]                                  # S symmetric: product over pairs (w^2-c^2), times w for the central level
    cs = sorted({abs(n - 1 - 2 * s) for s in S}); z = 0 in cs; cs = [c for c in cs if c]
    assert len(S) == 2 * len(cs) + z and all(n - 1 - s in S for s in S)
    for c in cs:                             # polynomial in t=w^2, ascending
        c2 = c * c; R = [0] * (len(Q) + 1)
        for i, x in enumerate(Q): R[i + 1] += x; R[i] -= c2 * x
        Q = R
    h = len(cs); al = 4 * a * a; p, r = al.numerator, al.denominator    # d/dz = 2 d/dw
    Ej = [1]                                 # secant numbers: sum_j C(2k,2j)(-1)^j E_j = 0
    for k in range(1, h + 1):
        t = 0; b = 1
        for j in range(k):                   # b = C(2k,2j)
            t += b * Ej[j] * (-1) ** (k - 1 - j); b = b * (2 * k - 2 * j) * (2 * k - 2 * j - 1) // ((2 * j + 1) * (2 * j + 2))
        Ej.append(t)
    Pj = [Ej[j] * p ** j * r ** (h - j) for j in range(h + 1)]; out = []
    for l in range(h + 1):                   # coefficient of w^(2l+z): sum_j E_j al^j C(2l+z+2j,2j) q_{l+j}
        t = 0; b = 1; d = 2 * l + z
        for j in range(h - l + 1):
            t += Pj[j] * b * Q[l + j]; b = b * (d + 2 * j + 1) * (d + 2 * j + 2) // ((2 * j + 1) * (2 * j + 2))
        out.append(t)
    return out, z
def exact_sign(co, z, num, den):
    """sign at w=num/den, den>0."""
    A, B = num * num, den * den; v = 0; pw = 1
    for x in reversed(co): v = v * A + x * pw; pw *= B
    s = (v > 0) - (v < 0); return s * ((num > 0) - (num < 0)) if z else s
def count_changes(S, n, a, pts16):
    co, z = exact_f(S, n, a); m = len(S); assert all(x < y for x, y in zip(pts16, pts16[1:])) and pts16[-1] <= 8 * (n - 1)
    sg = [exact_sign(co, z, 8 * (n - 1) - y, 8) for y in pts16]         # w = (n-1) - 2*depth, depth=y/16
    full = sg + [(-1) ** m * s for y, s in reversed(list(zip(pts16, sg))) if y < 8 * (n - 1)]
    return sum(1 for s, t in zip(full, full[1:]) if s * t < 0), m
def claim5():
    sys.set_int_max_str_digits(0) if hasattr(sys, "set_int_max_str_digits") else None
    # exact_f against the definition for a small set, and a negative control: at a larger width real zeros are lost
    S = [0, 2, 3, 5]; a = Fr(1, 3); co, z = exact_f(S, 6, a); D = lambda p: [i * x for i, x in enumerate(p)][1:]
    Qz = [Fr(1)]
    for s in S:
        c = Fr(5, 2) - s; Qz = [(Qz[i - 1] if i else 0) - (c * Qz[i] if i < len(Qz) else 0) for i in range(len(Qz) + 1)]
    q2 = D(D(Qz)); q4 = D(D(q2)); f = [Qz[i] + a * a / 2 * (q2[i] if i < len(q2) else 0) + 5 * a ** 4 / 24 * (q4[i] if i < len(q4) else 0) for i in range(5)]
    g = [Fr(co[i // 2], 1) * 2 ** i if i % 2 == 0 else Fr(0) for i in range(5)]; ok = z is False and all(x * g[4] == y * f[4] for x, y in zip(f, g))
    d = json.load(open(os.path.join(HERE, "split_certificate.json"))); n = d["n"]; a = Fr(*d["width"]); U = d["block2_upper_half_depths"]
    ok &= all(0 <= s <= (n - 1) // 2 for s in U); S2 = set(U) | {n - 1 - s for s in U}; S1 = set(range(n)) - S2; cnt = []
    for S, p in zip((S1, S2), d["points_times_16"]):
        c, m = count_changes(S, n, a, p); cnt.append((c, m)); ok &= c == m
    c = iv.pi / q(a) - iv.log(n); ok &= neg(c - q(Fr(BS)) + iv.log(2) + q(Fr(1, 100)))
    T = [0, 2, 3, 5]; bad = count_changes(T, 6, Fr(3), [0, 20, 40]); good = count_changes(T, 6, Fr(1, 3), [0, 20, 40]); ok &= good[0] == 4 and bad[0] < 4
    # end-to-end TEST: couplings and eigenvalues of the full matrix H for a split at n=21
    n0 = 21; a0 = 0.7; e0 = 10.0; V = np.zeros((n0, 2)); D0 = np.arange(n0) - e0
    for i in (0, 1):
        S = [s for s in range(n0) if s % 2 == i]; co, z = exact_f(S, n0, Fr(7, 10)); full = [0.0] * (2 * len(co) - 1 + z)
        for l, x in enumerate(co): full[2 * l + z] = mpf(x) / mpf(co[-1])
        zz = mpmath.polyroots(full[::-1], maxsteps=200, extraprec=200); ok &= max(abs(mpmath.im(x)) for x in zz) < 1e-20   # the zeros are real
        ro = [mpmath.re(x) / 2 for x in zz]; de = [e0 - s for s in S]
        for x in de:
            P = mpmath.fprod([mpmath.mpc(x - y, a0) for y in ro]); dq = mpmath.fprod([x - y for y in de if y != x]); V[int(x + e0), i] = float(mpmath.sqrt(P.imag / dq))
    co, z = exact_f([s for s in range(n0) if s % 2], n0, Fr(9, 10)); zz = mpmath.polyroots([mpf(x) / mpf(co[-1]) for x in co[::-1]], maxsteps=200, extraprec=200)
    ok &= max(abs(mpmath.im(x)) for x in zz) > 1e-3 or min(mpmath.re(x) for x in zz) < 0    # negative control: width 0.9 is not realisable by this block
    im = -np.linalg.eigvals(np.diag(D0) - 1j * V @ V.T).imag; ok &= abs(im - a0).max() < 1e-5
    report(5, ok, "exact certificate (PROOF): n=%d, sign changes/degree %s, so alpha_{n,2} >= %s and c_n <= %s < b_*-log 2 = 0.72635 (control: width 3 on a 4-level set gives %d of 4), eigenvalue TEST at n=21: widths within %.0e of 0.7" % (n, cnt, a, show(c.b, 5, True), bad[0], abs(im - a0).max()))
if __name__ == "__main__":
    for f in (claim1, claim2, claim3, claim4, claim5):
        try: f()
        except Exception as ex: report(int(f.__name__[-1]), False, repr(ex))
    print("ALL PASS" if len(RES) == 5 and all(RES.values()) else "SOME CLAIM FAILED"); sys.exit(0 if len(RES) == 5 and all(RES.values()) else 1)
