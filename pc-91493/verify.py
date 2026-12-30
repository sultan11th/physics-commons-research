#!/usr/bin/env python3
"""Checker for: uniqueness of the convex four-body central configuration for power laws r^-a.

Run:  python3 -I verify.py            (all claims, one core)
      python3 -I verify.py --slab A B (only the certificate for s = a+2 in [A,B])

Notation of proof.md: s = a+2, scale lambda' = 1, w_e = r_e^-s - 1. Side 12 is a shortest side and r14 <= r23.
eps = r12, r13 = 1+eps x, r24 = 1+eps y, r14 = 1-eps z, r23 = 1-eps t, all of x,y,z,t in [0,1].
Every interval operation is rounded outward. exp and log are enclosed by basic arithmetic only (section 6 of proof.md).
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys
import time
import numpy as np

np.seterr(all="ignore")
U = 2.0**-52
TINY = 1e-290
INF = np.inf
EPS0 = 2.0**-10


# ====================================================================== outward rounding
def dn(a):
    return a - (np.abs(a) * U + TINY)


def up(a):
    return a + (np.abs(a) * U + TINY)


# sums, products and quotients of nonnegative numbers, every single operation rounded in the direction of the name
def mulu(a, *v):
    for b in v:
        a = up(a * b)
    return a


def muld(a, *v):
    for b in v:
        a = np.maximum(dn(a * b), 0)
    return a


def addu(a, *v):
    for b in v:
        a = up(a + b)
    return a


def addd(a, *v):
    for b in v:
        a = np.maximum(dn(a + b), 0)
    return a


def divu(a, b):
    return up(a / b)


def divd(a, b):
    return np.maximum(dn(a / b), 0)


# ====================================================================== exp and log
LN2HI, LN2LO = 0.693147180369123816490, 1.90821492927058770002e-10
COEF = [1.0]
for _k in range(1, 15):
    COEF.append(COEF[-1] / _k)
RX = 2e-14


def fexp(x):
    k = np.rint(x * 1.4426950408889634)
    r = (x - k * LN2HI) - k * LN2LO
    p = np.full_like(r, COEF[14])
    for c in COEF[13::-1]:
        p = p * r + c
    return np.ldexp(p, k.astype(np.int64))


def exp_lo(x):
    return np.where(x < -690, 0.0, fexp(np.clip(x, -690, 690)) * (1 - RX))


def exp_hi(x):
    return np.where(x > 690, INF, fexp(np.clip(x, -690, 690)) * (1 + RX))


def flog(x):
    y = np.log(x)
    d = np.abs(x * fexp(-y) - 1)
    return y, np.where(d < 0.1, 2 * d + 6e-14, INF)


def log_lo(x):
    y, e = flog(np.maximum(x, 1e-290))
    return np.where(x < 1e-290, -INF, dn(y - e))


def log_hi(x):
    y, e = flog(np.maximum(x, 1e-290))
    return up(y + e)


# ====================================================================== stage 1: corner enclosures and the trace bound
def lg1(e, u, sg, hi):
    """bound of log(1 + sg e u), e,u >= 0 floats"""
    if sg > 0:
        return log_hi(up(1 + up(e * u))) if hi else log_lo(dn(1 + dn(e * u)))
    return log_hi(up(1 - dn(e * u))) if hi else log_lo(dn(1 - up(e * u)))


def big(e):
    return e >= EPS0


def Fpos(e, u, s, hi):
    """((1+eu)^s-1)/e"""
    E = np.maximum(e, EPS0)
    if hi:
        a = up(up(exp_hi(up(s * lg1(E, u, 1, True))) - 1) / E)
        b = up(up(s * u) * exp_hi(up(up(up(s - 1) * e) * u)))
        return np.where(big(e), a, b)
    a = dn(dn(exp_lo(dn(s * lg1(E, u, 1, False))) - 1) / E)
    return np.maximum(np.where(big(e), a, dn(s * u)), 0)


def Fneg(e, u, s, hi):
    """(1-(1+eu)^-s)/e"""
    E = np.maximum(e, EPS0)
    if hi:
        a = up(up(1 - exp_lo(dn(-s * lg1(E, u, 1, True)))) / E)
        return np.where(big(e), a, up(s * u))
    a = dn(dn(1 - exp_hi(up(-s * lg1(E, u, 1, False)))) / E)
    b = dn(np.maximum(dn(s * u), 0) * np.maximum(dn(1 - up(up(up(s + 1) * e) * u)), 0))
    return np.maximum(np.where(big(e), a, b), 0)


def Gpos(e, u, s, hi):
    """(1-(1-eu)^s)/e"""
    E = np.maximum(e, EPS0)
    if hi:
        a = up(up(1 - exp_lo(dn(s * lg1(E, u, -1, False)))) / E)
        return np.where(big(e), a, up(s * u))
    a = dn(dn(1 - exp_hi(up(s * lg1(E, u, -1, True)))) / E)
    b = dn(np.maximum(dn(s * u), 0) * np.maximum(dn(1 - up(up(up(s - 1) * e) * u)), 0))
    return np.maximum(np.where(big(e), a, b), 0)


def Gneg(e, u, s, hi):
    """((1-eu)^-s-1)/e"""
    E = np.maximum(e, EPS0)
    if hi:
        a = up(up(exp_hi(up(-s * lg1(E, u, -1, False))) - 1) / E)
        q = up(e * u)
        b = up(up(s * u) * exp_hi(up(up(up(s + 1) * q) / dn(1 - q))))
        return np.where(big(e), a, b)
    a = dn(dn(exp_lo(dn(-s * lg1(E, u, -1, True))) - 1) / E)
    return np.maximum(np.where(big(e), a, dn(s * u)), 0)


def Tfun(e, H, s, hi):
    """(1-(1+eH)^(-1/s))/e"""
    E = np.maximum(e, EPS0)
    if hi:
        a = up(up(1 - exp_lo(dn(-up(lg1(E, H, 1, True) / s)))) / E)
        return np.where(big(e), a, up(H / s))
    a = dn(dn(1 - exp_hi(up(-dn(lg1(E, H, 1, False) / s)))) / E)
    b = dn(np.maximum(dn(H / s), 0) * np.maximum(dn(1 - up(up(up(1 + up(1 / s)) * e) * H)), 0))
    return np.maximum(np.where(big(e), a, b), 0)


def pow_b(r, s, hi):
    """bound of r^s for a float r in [0,1]"""
    if hi:
        return np.where(r > 0, np.minimum(exp_hi(up(s * log_hi(r))), 1), 0.0)
    return np.where(r > 1e-280, exp_lo(dn(s * log_lo(r))), 0.0)


def c13f(e, x, t, hi):
    """cos(theta), theta = angle 213"""
    if hi:
        n = up(up(x + t) + up(e * up(up(1 + up(x * x)) - dn(t * t))) / 2)
        return np.minimum(up(n / dn(1 + dn(e * x))), 1)
    n = dn(dn(x + t) + dn(e * dn(dn(1 + dn(x * x)) - up(t * t))) / 2)
    return np.maximum(dn(n / up(1 + up(e * x))), -1)


def c14f(e, z, y, hi):
    """cos(psi), psi = angle 214"""
    if hi:
        n = up(-dn(z + y) + up(e * up(up(1 + up(z * z)) - dn(y * y))) / 2)
        low = dn(1 - up(e * z))
        m = np.where(n > 0, low, up(1 - dn(e * z)))
        return np.where(low > 1e-9, np.minimum(up(n / m), 1), 1.0)  # 1 if the corner is outside the domain
    n = dn(-up(z + y) + dn(e * dn(dn(1 + dn(z * z)) - up(y * y))) / 2)
    m = np.where(n > 0, up(1 - dn(e * z)), dn(1 - up(e * z)))
    return np.maximum(dn(n / m), -1)


def sin_b(c, hi):
    return np.minimum(up(np.sqrt(np.maximum(up(1 - dn(c * c)), 0))), 1) if hi else dn(np.sqrt(np.maximum(dn(1 - up(c * c)), 0)))


def cadd(c1, c2, hi):
    """bound of cos(alpha+beta) for alpha = acos c1, beta = acos c2. The lower bound is -1 unless alpha+beta <= pi is certain."""
    if hi:
        return up(up(c1 * c2) - dn(np.maximum(sin_b(c1, False), 0) * np.maximum(sin_b(c2, False), 0)))
    s1l, s2l, s1h, s2h = sin_b(c1, False), sin_b(c2, False), sin_b(c1, True), sin_b(c2, True)
    sn = dn(np.minimum(dn(s1l * c2), dn(s1h * c2)) + np.minimum(dn(c1 * s2l), dn(c1 * s2h)))
    return np.where(sn >= 0, dn(dn(c1 * c2) - up(s1h * s2h)), -1.0)


def sin_range(cl, ch):
    lo = np.minimum(sin_b(cl, False), sin_b(ch, False))
    return lo, np.where((cl <= 0) & (ch >= 0), 1.0, np.maximum(sin_b(cl, True), sin_b(ch, True)))


def stage1(b, iters=6):
    """b (10,N): el eh xl xh zl zh yl yh sl sh. Returns (excluded, trace bound < 1, contracted boxes, rough trace bound)."""
    el, eh, xl, xh, zl, zh, yl, yh, sl, sh = b
    zh = np.where(el > 0, np.minimum(zh, up(up(1 - el) / np.maximum(el, 1e-200))), zh)  # r14 >= eps
    dead = zl > zh
    bad = dn(1 - up(eh * zh)) <= 1e-6
    zz = np.where(bad, 0.0, zh)
    r14l = np.maximum(np.where(bad, 1e-6, dn(1 - up(eh * zz))), el)
    r14h = up(1 - dn(el * zl))
    r13l, r13h = np.maximum(dn(1 + dn(el * xl)), 1), up(1 + up(eh * xh))  # diagonals are > 1
    dead |= el > r14h
    w13h, w13l = Fneg(el, xh, sh, True), Fneg(eh, xl, sl, False)
    v13h, v13l = Fneg(eh, xh, sh, True), Fneg(el, xl, sl, False)
    w14l = Gneg(el, zl, sl, False)
    w14h = np.where(bad, INF, Gneg(eh, zz, sh, True))
    # 1/w12 = eps^s/(1-eps^s)
    q = pow_b(eh, sl, True)
    iw12h = np.where(q < 1 - 1e-12, up(q / dn(1 - q)), INF)
    q = pow_b(el, sh, False)
    iw12l = dn(q / up(1 - q))
    k34h = up(up(up(eh * eh) * v13h) * iw12h)
    k34l = np.maximum(dn(dn(dn(el * el) * v13l) * iw12l), 0)

    def t_hi(y):
        H = np.where(w14l > 1e-200, up(up(w13h * Fneg(el, y, sh, True)) / np.maximum(w14l, 1e-200)), INF)
        H = np.minimum(H, w14h)
        t = np.where(H < 1e200, Tfun(el, np.minimum(H, 1e200), sl, True), 1.0)
        return np.minimum(np.minimum(t, zh), 1)

    def t_lo(y):
        H = np.where(np.isfinite(w14h), dn(dn(w13l * Fneg(eh, y, sl, False)) / np.maximum(w14h, 1e-200)), 0.0)
        H = np.where(w14h > 0, np.maximum(H, 0), 0.0)
        return Tfun(eh, H, sh, False)

    def r34_lo(y):
        w = up(k34h * Fneg(eh, y, sh, True))
        w = np.where(np.isfinite(w), w, INF)
        r = np.where(w < 1e200, exp_lo(dn(-up(log_hi(up(1 + np.minimum(w, 1e200))) / sl))), 0.0)
        return np.maximum(el, r)

    def r34_hi(y):
        w = dn(k34l * Fneg(el, y, sl, False))
        return np.minimum(1, exp_hi(up(-dn(log_lo(dn(1 + np.maximum(w, 0))) / sh))))

    def c34(r34, r13, hi):
        """cos(phi), phi = angle 314, extreme over r14 in [r14l,r14h]"""
        if hi:
            A = np.maximum(up(up(r13 * r13) - dn(r34 * r34)), 0)
            return np.minimum(1, up(np.maximum(up(up(A / r14l) + r14l), up(up(A / r14h) + r14h)) / dn(2 * r13)))
        A = np.maximum(dn(dn(r13 * r13) - up(r34 * r34)), 0)
        inside = (up(np.sqrt(up(A))) >= r14l) & (dn(np.sqrt(A)) <= r14h)
        end = dn(np.minimum(dn(dn(A / r14l) + r14l), dn(dn(A / r14h) + r14h)) / (2 * r13))
        return np.where(inside, dn(dn(np.sqrt(A)) / r13), end)

    def excl_up(y):  # planarity fails for every y' >= y
        return c14f(eh, zl, y, True) < cadd(c13f(el, xl, t_lo(y), False), c34(r34_hi(y), r13l, False), False)

    def excl_dn(y):  # planarity fails for every y' <= y
        return (c14f(el, zz, y, False) > cadd(c13f(eh, xh, t_hi(y), True), c34(r34_lo(y), r13h, True), True)) & ~bad

    dead |= excl_up(yl) | excl_dn(yh)
    lo, hi = yl, yh
    for _ in range(iters):
        m = (lo + hi) / 2
        e = excl_up(m)
        hi, lo = np.where(e, m, hi), np.where(e, lo, m)
    yh = hi
    lo, hi = yl, yh
    for _ in range(iters):
        m = (lo + hi) / 2
        e = excl_dn(m)
        lo, hi = np.where(e, m, lo), np.where(e, hi, m)
    yl = lo
    tl, th = t_lo(yl), t_hi(yh)
    r34l, r34h = r34_lo(yh), r34_hi(yl)
    dead |= (tl > zh) | (r34l > r34h)
    r24l, r24h = np.maximum(dn(1 + dn(el * yl)), 1), up(1 + up(eh * yh))
    r23h, r23l = np.minimum(up(1 - dn(el * tl)), 1), np.maximum(np.maximum(dn(1 - up(eh * th)), el), 1e-6)
    r23bad = r23l <= 2e-6
    ctl, cth = c13f(el, xl, tl, False), c13f(eh, xh, th, True)
    cpl, cph = c34(r34h, r13l, False), c34(r34l, r13h, True)
    csl = np.maximum(np.where(bad, -1, c14f(el, zz, yh, False)), cadd(ctl, cpl, False))
    csh = np.minimum(c14f(eh, zl, yl, True), cadd(cth, cph, True))
    dead |= csl > csh
    (stl, sth), (spl, sph), (ssl, ssh) = sin_range(ctl, cth), sin_range(cpl, cph), sin_range(csl, csh)
    a4l, a4h = dn(r13l * stl) / 2, up(r13h * sth) / 2          # |A4|/eps
    a3l, a3h = dn(r14l * ssl) / 2, up(r14h * ssh) / 2          # A3/eps
    A2l, A2h = dn(dn(r13l * r14l) * spl) / 2, up(up(r13h * r14h) * sph) / 2
    d = dn(a4l - a3h)
    A1l = dn(A2l + dn(np.where(d > 0, el, eh) * d))
    d = up(a4h - a3l)
    A1h = up(A2h + up(np.where(d > 0, eh, el) * d))
    # the same area from the angle at body 3, cos = (r23^2+r34^2-r24^2)/(2 r23 r34), increasing in r23 and r34, decreasing in r24
    p34 = np.maximum(r34l, 1e-6)
    n3 = dn(dn(dn(r23l * r23l) + dn(p34 * p34)) - up(r24h * r24h))
    c3l = np.maximum(np.where((n3 < 0) & (r34l > 1e-6), dn(n3 / dn(2 * dn(r23l * p34))), -1), -1)
    n3 = up(up(up(r23h * r23h) + up(r34h * r34h)) - dn(r24l * r24l))
    m3 = np.where(n3 > 0, dn(2 * dn(r23h * r34h)), up(2 * up(r23h * r34h)))
    c3h = np.clip(up(n3 / m3), -1, 1)
    s3l, s3h = sin_range(c3l, c3h)
    A1l = np.maximum(A1l, dn(dn(r23l * r34l) * s3l) / 2)
    A1h = np.minimum(A1h, up(up(r23h * r34h) * s3h) / 2)
    und = ~((a4l > 1e-3) & (a3l > 1e-3) & (A2l > 1e-3) & (A1l > 1e-3)) | bad | r23bad
    A1l, A2l, a3l, a4l = [np.where(und, 1.0, v) for v in (A1l, A2l, a3l, a4l)]
    p13l, p13h = dn(Fpos(el, xl, sl, False) / sl), up(Fpos(eh, xh, sh, True) / sh)
    p24l, p24h = dn(Fpos(el, yl, sl, False) / sl), up(Fpos(eh, yh, sh, True) / sh)
    m14l = np.where(bad, 0, dn(Gpos(eh, zl, sh, False) / sh))
    m14h = np.where(bad, INF, up(Gpos(el, zh, sl, True) / sl))
    m23l = np.where(r23bad, 0, dn(Gpos(eh, tl, sh, False) / sh))
    m23h = up(Gpos(el, th, sl, True) / sl)
    g12l, g12h = dn(dn(1 - pow_b(eh, sh, True)) / sh), up(up(1 - pow_b(el, sl, False)) / sl)
    g34l, g34h = dn(dn(1 - pow_b(r34h, sh, True)) / sh), up(up(1 - pow_b(r34l, sl, False)) / sl)
    p13l, p24l, m14l, m23l, g12l, g34l = [np.maximum(v, 0) for v in (p13l, p24l, m14l, m23l, g12l, g34l)]
    # from here on only sums, products and quotients of nonnegative numbers and three differences, all rounded one by one
    R13, R14, R23, R24, R34 = [mulu(v, v) for v in (r13h, r14h, r23h, r24h, r34h)]
    q13, q14, q23, q24, q34 = [muld(v, v) for v in (r13l, r14l, r23l, r24l, r34l)]
    om = addd(muld(A1l, A2l, g12l), muld(a3l, a4l, q34, g34l), muld(A1l, a3l, q13, p13l), muld(A2l, a4l, q24, p24l),
              muld(A1l, a4l, q14, m14l), muld(A2l, a3l, q23, m23l))
    e2, f2 = mulu(eh, eh), muld(el, el)
    d12, d13, d14, d23, d24, d34 = [muld(p, q) for p, q in ((A1l, A2l), (A1l, a3l), (A1l, a4l), (A2l, a3l), (A2l, a4l), (a3l, a4l))]
    u12, u13, u14, u23, u24, u34 = [mulu(p, q) for p, q in ((A1h, A2h), (A1h, a3h), (A1h, a4h), (A2h, a3h), (A2h, a4h), (a3h, a4h))]
    pair = lambda p, q, d: divu(mulu(p, q), d)
    T = addu(
        mulu(A1h, A1h, R13, R14, addu(pair(g12h, p13h, d23), pair(g12h, m14h, d24), pair(p13h, m14h, d34))) / 4,
        mulu(A2h, A2h, R23, R24, addu(pair(g12h, m23h, d13), pair(g12h, p24h, d14), pair(m23h, p24h, d34))) / 4,
        mulu(a3h, a3h, R13, R23, R34, addu(pair(mulu(e2, p13h), m23h, d12), pair(p13h, g34h, d14), pair(m23h, g34h, d24))) / 4,
        mulu(a4h, a4h, R14, R24, R34, addu(pair(mulu(e2, m14h), p24h, d12), pair(m14h, g34h, d13), pair(p24h, g34h, d23))) / 4)
    Pu = lambda n, d: divu(n, 4 * muld(d, d))
    Pl = lambda n, d: divd(n, 4 * mulu(d, d))
    P12h, P12l = Pu(mulu(e2, R34), d12), Pl(muld(f2, q34), u12)
    P34h, P34l = Pu(1.0, d34), Pl(1.0, u34)
    P13h, P13l = Pu(R24, d13), Pl(q24, u13)
    P24h, P24l = Pu(R13, d24), Pl(q13, u24)
    P14h, P14l = Pu(R23, d14), Pl(q23, u14)
    P23h, P23l = Pu(R14, d23), Pl(q14, u23)
    dif = lambda p, m: np.maximum(up(p - m), 0)  # the three differences, p rounded up and m rounded down
    T = addu(T, mulu(A1h, A2h, a3h, a4h, addu(
        mulu(g12h, g34h, R34, dif(addu(P13h, P14h, P23h, P24h), addd(P12l, P34l))),
        mulu(p13h, p24h, R13, R24, dif(addu(P12h, P14h, P23h, P34h), addd(P13l, P24l))),
        mulu(m14h, m23h, R14, R23, dif(addu(P12h, P13h, P24h, P34h), addd(P14l, P23l))))))
    good = ~und & (T < om)
    rough = np.where(und | ~np.isfinite(T), INF, T / np.maximum(om, TINY))
    return dead, good, np.array([el, eh, xl, xh, zl, zh, yl, yh, sl, sh]), rough


# ====================================================================== stage 2: values with gradients
def imul(al, ah, bl, bh):
    p, q, r, s = al * bl, al * bh, ah * bl, ah * bh
    return dn(np.minimum(np.minimum(p, q), np.minimum(r, s))), up(np.maximum(np.maximum(p, q), np.maximum(r, s)))


class J:
    """interval value [l,h] of shape (N,) and gradient enclosure [a,b] of shape (5,N), or no gradient"""
    __slots__ = ("l", "h", "a", "b")

    def __init__(s, l, h, a=None, b=None):
        s.l, s.h, s.a, s.b = l, h, a, b

    def _chain(s, l, h, dl, dh):
        return J(l, h) if s.a is None else J(l, h, *imul(s.a, s.b, dl, dh))

    def __add__(s, o):
        if not isinstance(o, J):
            return J(dn(s.l + o), up(s.h + o), s.a, s.b)
        if s.a is None:
            return J(dn(s.l + o.l), up(s.h + o.h))
        return J(dn(s.l + o.l), up(s.h + o.h), dn(s.a + o.a), up(s.b + o.b))
    __radd__ = __add__

    def __neg__(s):
        return J(-s.h, -s.l) if s.a is None else J(-s.h, -s.l, -s.b, -s.a)

    def __sub__(s, o):
        return s + (-o)

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if not isinstance(o, J):
            return s._chain(*imul(s.l, s.h, o, o), o, o)
        l, h = imul(s.l, s.h, o.l, o.h)
        if s.a is None:
            return J(l, h)
        a, b = imul(s.a, s.b, o.l, o.h)
        c, d = imul(o.a, o.b, s.l, s.h)
        return J(l, h, dn(a + c), up(b + d))
    __rmul__ = __mul__

    def half(s):
        return J(s.l / 2, s.h / 2) if s.a is None else J(s.l / 2, s.h / 2, s.a / 2, s.b / 2)

    def sq(s):
        p, q = s.l * s.l, s.h * s.h
        l = np.where((s.l <= 0) & (s.h >= 0), 0.0, dn(np.minimum(p, q)))
        return s._chain(l, up(np.maximum(p, q)), 2 * s.l, 2 * s.h)

    def inv(s):  # positive argument
        l, h = dn(1 / s.h), up(1 / s.l)
        return s._chain(l, h, -up(h * h), -dn(l * l))

    def sqrt(s):  # positive argument
        l, h = dn(np.sqrt(s.l)), up(np.sqrt(s.h))
        return s._chain(l, h, dn(0.5 / h), up(0.5 / l))

    def log(s):  # positive argument
        return s._chain(log_lo(s.l), log_hi(s.h), dn(1 / s.h), up(1 / s.l))

    def exp(s):
        l, h = exp_lo(s.l), exp_hi(s.h)
        return s._chain(l, h, l, h)

    def guard(s, good, ok, a=0.5, b=1.0):
        """where the test failed, replace the value by a harmless one and clear the flag"""
        s.l, s.h = np.where(good, s.l, a), np.where(good, s.h, b)
        return ok & good


def model(v):
    """v = eps,x,y,z,s. Returns the validity flag, F = cos(psi)-cos(theta+phi), the parts of M2^2 and C, and a float centre."""
    e, x, y, z, s = v
    r13, r24, r14 = e * x + 1.0, e * y + 1.0, 1.0 - e * z
    ok = r14.guard(r14.l > 0, np.ones(e.l.shape, bool))
    ok = e.guard(e.l > 0, ok)
    ms = -s
    E12, E13, E24, E14 = [(ms * r.log()).exp() for r in (e, r13, r24, r14)]      # r^-s
    w12, w14, w13, w24 = E12 + -1.0, E14 + -1.0, 1.0 - E13, 1.0 - E24            # |w|
    good = (w12.l > 0) & (w14.l > 0) & (E13.l > 0) & (E24.l > 0) & (E12.h < 1e100) & (E14.h < 1e100)
    for w in (w12, w14, E13, E24, E12, E14):
        ok = w.guard(good, ok)
    P = w13 * w24
    E23, E34 = P * w14.inv() + 1.0, P * w12.inv() + 1.0
    good = (E23.l > 0.5) & (E34.l > 0.5) & (E23.h < 1e100) & (E34.h < 1e100)
    for w in (E23, E34):
        ok = w.guard(good, ok)
    si = s.inv()
    r23, r34 = (-(si * E23.log())).exp(), (-(si * E34.log())).exp()
    R12, R13, R24, R14, R23, R34 = [r.sq() for r in (e, r13, r24, r14, r23, r34)]
    c1 = ((R12 + R13 - R23) * (e * r13).inv()).half()       # cos(theta)
    c3 = ((R13 + R14 - R34) * (r13 * r14).inv()).half()     # cos(phi)
    c4 = ((R12 + R14 - R24) * (e * r14).inv()).half()       # cos(psi)
    sn = []
    for c in (c1, c3, c4):
        t = 1.0 - c.sq()
        ok = t.guard(t.l > 1e-12, ok)
        sn.append(t.sqrt())
    s1, s3, s4 = sn
    F = c4 - (c1 * c3 - s1 * s3)
    A4, A3, A2 = (e * r13 * s1).half(), (e * r14 * s4).half(), (r13 * r14 * s3).half()   # absolute areas
    A1 = A2 + A4 - A3
    q2x, q2y, q4x, q4y = e * c1, -(e * s1), r14 * c3, r14 * s3                            # q1 = 0, q3 = (r13,0)
    g = [1.0 - E12.inv(), 1.0 - E23.inv(), 1.0 - E34.inv(), 1.0 - E14.inv(), E13.inv() + -1.0, E24.inv() + -1.0]
    AA = [A1 * A2, A2 * A3, A3 * A4, A1 * A4, A1 * A3, A2 * A4]
    d = [a * r * h * si for a, r, h in zip(AA, (R12, R23, R34, R14, R13, R24), g)]
    nx = [q2x, q2x + r13, r13 + q4x, q4x, r13, q2x + q4x]
    ny = [q2y, q2y, q4y, q4y, None, q2y + q4y]
    mid = lambda t: (t.l + t.h) / 2
    W = sum(np.abs(mid(t)) for t in d) + 1e-300
    zx = sum(np.abs(mid(t)) * mid(u) for t, u in zip(d, nx)) / W
    zy = sum(np.abs(mid(t)) * mid(u) for t, u in zip(d, ny) if u is not None) / W
    mxx = A3 * R13 - A2 * q2x.sq() - A4 * q4x.sq()
    myy = -(A2 * q2y.sq()) - A4 * q4y.sq()
    mxy = -(A2 * q2x * q2y) - A4 * q4x * q4y
    return ok, F, (mxx.sq() + mxy.sq(), mxy.sq() + myy.sq(), mxy * (mxx + myy), d, nx, ny), (zx, zy)


def finish(parts, zc):
    """determinant and trace of M2^2 - C_z for the float centre zc"""
    Pxx, Pyy, Pxy, d, nx, ny = parts
    zx, zy = zc
    for t, u, w in zip(d, nx, ny):
        a = u + (-zx)
        if w is None:                      # second coordinate of n_e - z is exactly -zy
            Pxx, Pyy, Pxy = Pxx - t * a.sq(), Pyy - (t * zy) * zy, Pxy + (t * a) * zy
        else:
            b = w + (-zy)
            Pxx, Pyy, Pxy = Pxx - t * a.sq(), Pyy - t * b.sq(), Pxy - t * a * b
    return Pxx * Pyy - Pxy.sq(), Pxx + Pyy


def stage2(b, need=1.0):
    """centred form. Returns (excluded, proved, new y range, split scores, usable)"""
    el, eh, xl, xh, zl, zh, yl, yh, sl, sh = b
    N = el.size
    box = ((el, eh), (xl, xh), (yl, yh), (zl, zh), (sl, sh))
    I = np.zeros((5, 5, N))
    for i in range(5):
        I[i, i] = 1.0
    ok, F, parts, _ = model([J(l, h, I[i], I[i]) for i, (l, h) in enumerate(box)])
    c = [np.clip((l + h) / 2, l, h) for l, h in box]
    ok0, F0, parts0, zc = model([J(t, t) for t in c])
    D, Tr = finish(parts, zc)
    D0, Tr0 = finish(parts0, zc)
    ok = ok & ok0 & np.isfinite(D.a).all(0) & np.isfinite(D.b).all(0) & np.isfinite(F.a).all(0) & np.isfinite(F.b).all(0)
    ok &= np.isfinite(D0.l) & np.isfinite(Tr0.l) & np.isfinite(F0.l) & np.isfinite(F0.h) & np.isfinite(Tr.a).all(0) & np.isfinite(Tr.b).all(0)
    rad = np.stack([up(np.maximum(h - t, t - l)) for (l, h), t in zip(box, c)])
    mag = lambda a, q: np.maximum(np.abs(a), np.abs(q))
    # F = 0 and dF/dy < 0 on the box: contract y
    sF = addu(*(mulu(mag(F.a[i], F.b[i]), rad[i]) for i in (0, 1, 3, 4)))
    fl, fh = dn(F0.l - sF), up(F0.h + sF)
    use = ok & (F.b[2] < 0)
    gl, gh = np.where(use, -F.b[2], 1.0), np.where(use, -F.a[2], 1.0)
    dl = np.where(fl < 0, dn(fl / gl), dn(fl / gh))
    dh = np.where(fh > 0, up(fh / gl), up(fh / gh))
    y1 = np.where(use, np.maximum(yl, dn(c[2] + dl)), yl)
    y2 = np.where(use, np.minimum(yh, up(c[2] + dh)), yh)
    dead = use & (y1 > y2)
    fm = (F.a[2] + F.b[2]) / 2
    rad[2] = np.where(dead, 0, up(np.maximum(np.maximum(y2 - c[2], c[2] - y1), 0)))
    low, pen = [], None
    for G, G0 in ((D, D0), (Tr, Tr0)):
        mu = np.where(use, -(G.a[2] + G.b[2]) / 2 / np.where(use, fm, 1.0), 0.0)
        a, q = imul(F.a, F.b, mu, mu)
        a, q = dn(G.a + a), up(G.b + q)
        tot = addu(*(mulu(mag(a[i], q[i]), rad[i]) for i in range(5)))
        low.append(dn(dn(G0.l + imul(F0.l, F0.h, mu, mu)[0]) - tot))
        if pen is None:
            pen = (q - a) * rad / np.maximum(np.abs(G0.l), 1e-30)
    return dead, ok & ~dead & (low[0] > 0) & (low[1] > 0), y1, y2, pen, ok


# ====================================================================== branch and bound
def certify(s0, s1, max_boxes=20_000_000, seconds=1e9, start=None):
    """True if lambda_max(G) < 1 is proved for every normalised convex Dziobek shape with s in [s0,s1]."""
    t0 = time.time()
    st = [np.array([[0.0], [1.0]] * 4 + [[s0], [s1]]) if start is None else start]
    st[0] = np.asarray(st[0], float)
    N = 1 << 13
    cnt = dict(boxes=0, second=0, excluded=0, proved1=0, proved2=0)
    while st:
        if cnt["boxes"] > max_boxes or time.time() - t0 > seconds:
            return False, cnt, st
        b = st.pop()
        while st and b.shape[1] < N:
            b = np.concatenate([b, st.pop()], 1)
        if b.shape[1] > N:
            st.append(b[:, N:])
            b = b[:, :N]
        cnt["boxes"] += b.shape[1]
        dead, good, b, rough = stage1(b)
        cnt["excluded"] += int(dead.sum())
        cnt["proved1"] += int((good & ~dead).sum())
        k = ~(dead | good)
        b, rough = b[:, k], rough[k]
        if not b.shape[1]:
            continue
        score = np.stack([b[1] - b[0], b[3] - b[2], b[5] - b[4], (b[9] - b[8]) * 0.6 / b[8]])
        rel = np.flatnonzero((rough < 8) & (b[0] > 0.02) & (b[4] > 0))
        if rel.size:
            dead, good, y1, y2, pen, ok = stage2(b[:, rel])
            cnt["second"] += rel.size
            cnt["excluded"] += int(dead.sum())
            cnt["proved2"] += int(good.sum())
            b[6, rel], b[7, rel] = y1, y2
            sc = pen[[0, 1, 3, 4]]
            score[:, rel] = np.where(ok & np.isfinite(sc).all(0), sc, score[:, rel])
            keep = np.ones(b.shape[1], bool)
            keep[rel[dead | good]] = False
            b, score = b[:, keep], score[:, keep]
        j = score.argmax(0)
        lo, hi = b.copy(), b.copy()
        for i, q in enumerate((0, 2, 4, 8)):
            m = j == i
            mid = (b[q] + b[q + 1]) / 2
            lo[q + 1][m] = mid[m]
            hi[q][m] = mid[m]
        if b.shape[1]:
            st.append(np.concatenate([lo, hi], 1))
    return True, cnt, st


# ====================================================================== non-uniqueness for large exponents (section 8 of proof.md)
def meet(a, lo, hi):
    return J(np.maximum(a.l, lo), np.minimum(a.h, hi))


def trapezoids_unstable(M, a0, a1, max_boxes=2_000_000):
    """True if inequality (14) is proved for every trapezoid solution with masses (M,M,1,1) and a in [a0,a1]"""
    L = J(log_lo(np.array([float(M)])), log_hi(np.array([float(M)])))
    st, n = np.array([[dn(a0 + 2)], [up(a1 + 2)], [0.0], [1.0]]), 0
    while st.shape[1]:
        b, st = st[:, :4096], st[:, 4096:]
        n += b.shape[1]
        if n > max_boxes:
            return False, n
        s, de = J(b[0], b[1]), J(b[2], b[3])
        one = np.ones(b.shape[1])
        si, LL = s.inv(), J(L.l * one, L.h * one)
        t = J(0 * one, (LL * (s + -1.0).inv()).h)
        for _ in range(12):
            for _ in range(4):
                T = (LL + t).exp()
                lp, lm = (de * T + 1.0).log(), (de * T.inv() + 1.0).log()
                q = (lp - lm) * si
                t = meet(q, t.l, t.h)
                t.h = np.maximum(t.h, t.l)
            xy, l2 = (-((lp + lm) * si)).exp(), (-((de + 1.0).log() * si * 2.0)).exp()
            ld = (l2 + xy).log()
            dms = (-(ld * s).half()).exp()                    # d^-s
            q = 1.0 - dms
            empty = np.maximum(q.l, de.l) > np.minimum(q.h, de.h)
            de = J(np.where(empty, de.l, np.maximum(q.l, de.l)), np.where(empty, de.h, np.minimum(q.h, de.h)))
            if empty.any():
                break
        r = (t.half()).exp()
        g = (r - r.inv()).sq()                                 # (x-y)^2/(xy)
        den = g * ((s + 2.0) * ld).half().exp() + (g + 4.0) * ((s + 2.0) * l2.log()).half().exp()
        crit = dms + s.half() * (l2 * 4.0 - g * xy) * den.inv()
        k = ~(empty | (crit.h < 1))
        b = np.array([b[0], b[1], de.l, de.h])[:, k]
        lo, hi = b.copy(), b.copy()
        m = (b[1] - b[0]) * 0.05 > b[3] - b[2]
        ms, md = (b[0] + b[1]) / 2, (b[2] + b[3]) / 2
        lo[1], hi[0] = np.where(m, ms, b[1]), np.where(m, ms, b[0])
        lo[3], hi[2] = np.where(m, b[3], md), np.where(m, b[2], md)
        st = np.concatenate([st, lo, hi], 1)
    return True, n


def large_exponent_condition(M, a):
    """s >= 4 log M + 1 and (log M)^2 (exp(0.2879 s) - 2) > 9 s^3, with mpmath intervals"""
    from mpmath import iv
    iv.dps = 30
    s, L = iv.mpf(a) + 2, iv.log(iv.mpf(M))
    return bool((s - 4 * L - 1).a >= 0 and (L**2 * (iv.exp(s * 2879 / 10000) - 2) - 9 * s**3).a > 0)


# ====================================================================== explicit solutions (section 9 of proof.md)
def field(u, m, s, one):
    """the five equations and their derivative for q1=0, q2=(u0,0), q3=(u1,u2), q4=(u3,u4). Works for floats, mpf and iv numbers."""
    z = one * 0
    q = [(z, z), (u[0], z), (u[1], u[2]), (u[3], u[4])]
    f = [[z, z] for _ in range(4)]
    B = [[[[z, z], [z, z]] for _ in range(4)] for _ in range(4)]
    for i in range(4):
        for j in range(4):
            if i != j:
                d = (q[j][0] - q[i][0], q[j][1] - q[i][1])
                rho = d[0] * d[0] + d[1] * d[1]
                p = rho**(-s * one / 2)
                for a in range(2):
                    f[i][a] = f[i][a] + m[j] * (p - 1) * d[a]
                    for c in range(2):
                        v = m[j] * ((p - 1 if a == c else z) - s * p / rho * d[a] * d[c])
                        B[i][j][a][c] = v
                        B[i][i][a][c] = B[i][i][a][c] - v
    rows, cols = [(1, 0), (2, 0), (2, 1), (3, 0), (3, 1)], [(1, 0), (2, 0), (2, 1), (3, 0), (3, 1)]
    return [f[i][a] for i, a in rows], [[B[i][j][a][c] for j, c in cols] for i, a in rows]


def krawczyk(u, m, s):
    """Certified solution in a cube of radius 1e-25 around a refined start. Returns the interval vector or None."""
    from mpmath import mp, iv
    mp.dps = iv.dps = 40
    m = [mp.mpf(str(v)) for v in m]
    u = mp.matrix([mp.mpf(v) for v in u])
    for _ in range(12):
        f, D = field(list(u), m, s, mp.mpf(1))
        u = u - mp.lu_solve(mp.matrix(D), mp.matrix(f))
    if mp.norm(u) > 10:
        return None
    Y = mp.inverse(mp.matrix(field(list(u), m, s, mp.mpf(1))[1]))
    mi = [iv.mpf(v) for v in m]
    rad = mp.mpf(10)**-25
    E = iv.mpf([-rad, rad])
    X = [iv.mpf(v) + E for v in u]
    f = field([iv.mpf(v) for v in u], mi, s, iv.mpf(1))[0]
    D = field(X, mi, s, iv.mpf(1))[1]
    for i in range(5):
        v = -sum((iv.mpf(Y[i, k]) * f[k] for k in range(5)), iv.mpf(0))
        for j in range(5):
            v = v + ((1 if i == j else 0) - sum((iv.mpf(Y[i, k]) * D[k][j] for k in range(5)), iv.mpf(0))) * E
        if not (v.a > -rad and v.b < rad):
            return None
    return X


def explicit(starts, m, s):
    """number of certified, strictly convex, counterclockwise solutions with pairwise different (r13,r24), and these distances"""
    from mpmath import iv
    out = []
    for u in starts:
        X = krawczyk(u, m, s)
        if X is None:
            return 0, []
        z = iv.mpf(0)
        q = [(z, z), (X[0], z), (X[1], X[2]), (X[3], X[4])]
        ar = lambda i, j, k: (q[j][0] - q[i][0]) * (q[k][1] - q[i][1]) - (q[j][1] - q[i][1]) * (q[k][0] - q[i][0])
        if not all(ar(*t).a > 0 for t in ((0, 1, 2), (1, 2, 3), (2, 3, 0), (3, 0, 1))):
            return 0, []
        ds = lambda i, j: iv.sqrt((q[i][0] - q[j][0])**2 + (q[i][1] - q[j][1])**2)
        out.append((ds(0, 2), ds(1, 3)))
    ok = all(any(p.b < q.a or q.b < p.a for p, q in zip(out[i], out[j])) for i in range(len(out)) for j in range(i))
    return (len(out) if ok else 0), out


# ====================================================================== independent floating point tests of the reduction
def newton_solutions(m, s, rng, tries):
    """strictly convex counterclockwise solutions found by Newton's method from random convex starts, as distance vectors"""
    sols = []
    conv = 0
    for _ in range(tries):
        th = np.sort(rng.uniform(0, 2 * np.pi, 4))
        p = np.stack([np.cos(th), np.sin(th) * rng.uniform(0.3, 1)], 1)
        p = p - p[0]
        r = np.linalg.norm(p[1])
        if r < 0.05:
            continue
        c, sn = p[1] / r
        p = p @ np.array([[c, -sn], [sn, c]]) * rng.uniform(0.5, 1.2)
        u = np.array([p[1, 0], p[2, 0], p[2, 1], p[3, 0], p[3, 1]])
        for _ in range(60):
            f, D = field(list(u), m, s, 1.0)
            f, D = np.array(f), np.array(D)
            if not (np.isfinite(f).all() and np.isfinite(D).all()):
                break
            try:
                h = -np.linalg.solve(D, f)
            except np.linalg.LinAlgError:
                break
            u = u + h * min(1, 0.15 / (np.abs(h).max() + 1e-300))
            if np.abs(h).max() < 1e-13:
                break
        else:
            continue
        if not np.isfinite(u).all() or np.abs(field(list(u), m, s, 1.0)[0]).max() > 1e-9 * max(m):
            continue
        q = np.array([[0, 0], [u[0], 0], [u[1], u[2]], [u[3], u[4]]])
        A = areas(q)
        if min(A[0], -A[1], A[2], -A[3]) > 1e-9:
            conv += 1
            if not any(np.abs(q - o).max() < 1e-6 for o in sols):
                sols.append(q)
    return sols, conv


def areas(q):
    ar = lambda i, j, k: 0.5 * ((q[j][0] - q[i][0]) * (q[k][1] - q[i][1]) - (q[j][1] - q[i][1]) * (q[k][0] - q[i][0]))
    return np.array([ar(1, 2, 3), -ar(0, 2, 3), ar(0, 1, 3), -ar(0, 1, 2)])


EDGES = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))


def matrix_G(q, s):
    """G = M2^-1 C M2^-1 from the definition, scale lambda' = 1"""
    A = areas(q)
    M2 = sum(A[k] * np.outer(q[k], q[k]) for k in range(4))
    d = np.array([abs(A[i] * A[j]) * np.sum((q[i] - q[j])**2) * abs(1 - np.linalg.norm(q[i] - q[j])**s) / s for i, j in EDGES])
    n = np.array([q[i] + q[j] for i, j in EDGES])
    c = d @ n / d.sum()
    Mi = np.linalg.inv(M2)
    return Mi @ ((n - c).T * d @ (n - c)) @ Mi


def hessian_forms(q, m, s):
    """Q (second derivative of sum m_i m_j (r^-a/a + r^2/2), computed entry by entry) and K, both 8x8"""
    Q, K = np.zeros((8, 8)), np.zeros((8, 8))
    for i, j in EDGES:
        d = q[i] - q[j]
        r = np.linalg.norm(d)
        e = np.zeros((2, 8))
        e[:, 2 * i:2 * i + 2], e[:, 2 * j:2 * j + 2] = np.eye(2), -np.eye(2)
        H = (1 - r**-s) * np.eye(2) + s * r**(-s - 2) * np.outer(d, d)
        Q += m[i] * m[j] * e.T @ H @ e
        K += m[i] * m[j] * s * r**(-s - 2) * np.outer(e.T @ d, e.T @ d)
    return Q, K


def reduction_test(seed, cases, amax, tries):
    """largest error of the identities of sections 2 and 3, number of cases, and whether each case had exactly one convex solution"""
    rng = np.random.default_rng(seed)
    err, unique, found, low = 0.0, True, 0, 1.0
    for _ in range(cases):
        a = rng.uniform(0.02, amax)
        m = np.exp(rng.uniform(-2.5, 2.5, 4))
        s = a + 2
        sols, conv = newton_solutions(list(m / m.max()), s, rng, tries)
        m = m / m.max()
        found += conv
        unique &= len(sols) == 1
        for q in sols:
            Q, K = hessian_forms(q, m, s)
            A = areas(q)
            sig = m[0] * m[1] * (np.linalg.norm(q[0] - q[1])**-s - 1) / (A[0] * A[1])
            Lm = np.kron(A, np.eye(2))
            err = max(err, np.abs(Q - K + abs(sig) * Lm.T @ Lm).max() / np.abs(Q).max())
            w, V = np.linalg.eigh(K)
            V = V[:, 3:] / np.sqrt(w[3:])
            ev = np.sort(np.linalg.eigvalsh(V.T @ Q @ V))
            mu = np.sort(np.linalg.eigvalsh(matrix_G(q, s)))[::-1]
            err = max(err, np.abs(ev - np.array([1 - mu[0], 1 - mu[1], 1, 1, 1])).max())
            low = min(low, ev[0])
    return err, unique, found, low


def algebra_proof():
    """the polynomial identities of sections 1 to 3 and 9 of proof.md, proved by expansion over the integers. Returns their number, 0 if one fails."""
    from sympy import ZZ, ring
    R, *g = ring("x1:5,y1:5,u1:5,v1:5,m1:5", ZZ)
    q, v, m = [(g[i], g[4 + i]) for i in range(4)], [(g[8 + i], g[12 + i]) for i in range(4)], g[16:]
    sub, dot, det = lambda a, b: (a[0] - b[0], a[1] - b[1]), lambda a, b: a[0] * b[0] + a[1] * b[1], lambda a, b: a[0] * b[1] - a[1] * b[0]
    ar = lambda i, j, k: det(sub(q[j], q[i]), sub(q[k], q[i]))                       # twice the signed area
    A = [ar(1, 2, 3), -ar(0, 2, 3), ar(0, 1, 3), -ar(0, 1, 2)]
    z, L = R(0), [sum(A[l] * v[l][c] for l in range(4)) for c in (0, 1)]
    M2 = [[sum(A[l] * q[l][a] * q[l][b] for l in range(4)) for b in (0, 1)] for a in (0, 1)]
    ids = [sum(A), sum(A[l] * q[l][0] for l in range(4)), sum(A[l] * q[l][1] for l in range(4))]
    tau = {(i, j): A[i] * A[j] * dot(sub(q[i], q[j]), sub(v[i], v[j])) for i, j in EDGES}      # tau_ij dr_ij(v)
    ids.append(sum(A[i] * A[j] * dot(sub(v[i], v[j]), sub(v[i], v[j])) for i, j in EDGES) + dot(L, L))                      # for (5)
    ids.append(sum(tau.values()))                                                                                       # (6)
    ids += [sum(tau[i, j] * (q[i][c] + q[j][c]) for i, j in EDGES) + M2[c][0] * L[0] + M2[c][1] * L[1] for c in (0, 1)]
    for i, j in EDGES:                                                                                                  # Lemma 4a
        k, l = [p for p in range(4) if p not in (i, j)]
        b = sub(q[k], q[l])
        u, xi = (-b[1], b[0]), det(b, sub(q[i], q[l]))
        ids += [M2[c][0] * u[0] + M2[c][1] * u[1] - A[i] * xi * (q[i][c] - q[j][c]) for c in (0, 1)]
        ids += [xi**2 - A[j]**2, dot(u, u) - dot(b, b)]
    for (i, j), (k, l) in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):                                         # opposite edges
        n = [q[i][c] + q[j][c] - q[k][c] - q[l][c] for c in (0, 1)]
        D = lambda a, b: dot(sub(q[a], q[b]), sub(q[a], q[b]))
        ids.append(dot(n, n) - (D(i, k) + D(i, l) + D(j, k) + D(j, l) - D(i, j) - D(k, l)))
    for i, j in EDGES:                                                                                                  # section 9: pair terms cancel
        d = sub(q[j], q[i])
        ids += [m[i] * m[j] * d[c] + m[j] * m[i] * -d[c] for c in (0, 1)] + [m[i] * m[j] * (det(q[i], d) - det(q[j], d))]
    control = sum(tau[i, j] * (q[i][0] + q[j][0]) for i, j in EDGES) - M2[0][0] * L[0] - M2[0][1] * L[1]                      # wrong sign
    return len(ids) if all(e == z for e in ids) and control != z else 0


def flex_test(seed=11, n=40):
    """Lemma 8: second difference of V along the deformation, 60 digits, against the formula, and its minimum over tau against (14). Largest relative error."""
    from mpmath import mp, mpf
    mp.dps = 60
    rng = np.random.default_rng(seed)
    worst = mpf(0)
    for _ in range(n):
        s, M = mpf(rng.uniform(2.1, 40)), mpf(np.exp(rng.uniform(0.1, 10)))
        y = mpf(rng.uniform(0.3, 0.95))
        x, l = y * mpf(rng.uniform(1.001, 1.6)), mpf(rng.uniform(0.7, 1.1))
        k, rho, d = mp.sqrt(4 * l * l / (x - y)**2 - 1), (x + y) / (x - y), mp.sqrt(l * l + x * y)
        P, R, c = d**(-s - 2), l**(-s - 2), x * y * k
        best = P * rho * c / (P * rho**2 + R)
        bracket = lambda t: -(1 - d**-s) * x * y + s / 2 * (P * (c - rho * t)**2 + R * t * t)

        def V(f, t):
            e12, e34 = mp.mpc(x, 0), -y * mp.expj(f)
            w = e12 + e34
            al = -mpf(1) / 2 - t * f / abs(w)**2
            e23 = (al + mp.mpc(0, 1) * mp.sqrt(l * l + t * f - al**2 * abs(w)**2) / abs(w)) * w
            z = [mpf(0), e12, e12 + e23, e12 + e23 + e34]
            mm = (M, M, mpf(1), mpf(1))
            return sum(mm[i] * mm[j] * (abs(z[i] - z[j])**2 / 2 + abs(z[i] - z[j])**(2 - s) / (s - 2)) for i, j in EDGES)
        f = mpf(10)**-14
        for t in (mpf(0), mpf(rng.uniform(-1, 1)), best):
            num, ex = (V(f, t) + V(-f, t) - 2 * V(mpf(0), t)) / f**2, M * bracket(t)
            worst = max(worst, abs(num - ex) / (M * x * y * (1 + s * P * (c * c + (rho * t)**2) + s * R * t * t)))
        left = d**-s + s / 2 * x * y * k * k / (d**(s + 2) + rho**2 * l**(s + 2))
        worst = max(worst, abs(bracket(best) / (x * y) - (left - 1)) / (1 + left))
    return float(worst)


def enclosure_test(seed=7, n=1200):
    """every scalar enclosure of stage 1 and every operation of class J against mpmath with 50 digits. Returns the number of tested bounds, 0 if one fails."""
    from mpmath import mp, mpf
    mp.dps = 50
    rng = np.random.default_rng(seed)
    count = [0]

    def inside(lo, hi, true):
        for p, q, v in zip(np.atleast_1d(lo), np.atleast_1d(hi), true):
            if v is None:
                continue
            count[0] += 1
            if not ((p == -INF or mpf(float(p)) <= v) and (q == INF or v <= mpf(float(q)))):
                return False
        return True
    M = lambda *arrs: [[mpf(float(v)) for v in r] for r in zip(*arrs)]
    x = np.concatenate([rng.uniform(-690, 690, n), rng.uniform(-1, 1, n), rng.uniform(-1, 1, n) * 1e-12, [0.0, 690.0, -690.0, 700.0, -700.0, 1e9, -1e9]])
    ok = inside(exp_lo(x), exp_hi(x), [mp.exp(v) for v, in M(x)])
    y = np.concatenate([np.exp(rng.uniform(-660, 660, n)), rng.uniform(0.5, 2, n), 1 + rng.uniform(-1, 1, n) * 1e-12, [1.0, 1e-289, 1e289, 5e-291]])
    ok &= inside(log_lo(y), log_hi(y), [mp.log(v) for v, in M(y)])
    # eps from 0 to 1 with both branches, u from 0 to 1, s from 2 to 21
    e = np.concatenate([rng.random(n), 10**rng.uniform(-12, 0, n), EPS0 * (1 + rng.uniform(-1, 1, 200) * 1e-3), np.full(100, EPS0), np.zeros(100), np.ones(100)])
    k = e.size
    u = np.where(rng.random(k) < 0.15, rng.integers(0, 2, k), rng.random(k) * 10**(-4.0 * (rng.random(k) < 0.3) * rng.random(k)))
    s = np.where(rng.random(k) < 0.2, 2.0, rng.uniform(2, 21, k))
    pts = M(e, u, s)
    lim = lambda f: [(q * r if p == 0 else f(p, q, r)) for p, q, r in pts]
    ok &= inside(Fpos(e, u, s, False), Fpos(e, u, s, True), lim(lambda p, q, r: ((1 + p * q)**r - 1) / p))
    ok &= inside(Fneg(e, u, s, False), Fneg(e, u, s, True), lim(lambda p, q, r: (1 - (1 + p * q)**-r) / p))
    ok &= inside(Gpos(e, u, s, False), Gpos(e, u, s, True), lim(lambda p, q, r: (1 - (1 - p * q)**r) / p))
    ok &= inside(Gneg(e, u, s, False), Gneg(e, u, s, True), lim(lambda p, q, r: ((1 - p * q)**-r - 1) / p if p * q < 1 else None))
    H = u * 10**rng.uniform(-3, 6, k)
    ok &= inside(Tfun(e, H, s, False), Tfun(e, H, s, True), [(h / r if p == 0 else (1 - (1 + p * h)**(-1 / r)) / p) for p, h, r in M(e, H, s)])
    ok &= inside(pow_b(e, s, False), pow_b(e, s, True), [p**r if p > 0 else mpf(0) for p, q, r in pts])
    t = rng.random(k)
    # the lower bounds are cut at -1 only and the upper bounds at 1 only, so each side has its own reference value
    lowcut, highcut = (lambda v: None if v is None else max(v, mpf(-1))), (lambda v: None if v is None else min(v, mpf(1)))
    v13 = [((a + b) + p * (1 + a * a - b * b) / 2) / (1 + p * a) for p, a, b in M(e, u, t)]
    v14 = [(-(a + b) + p * (1 + a * a - b * b) / 2) / (1 - p * a) if p * a < mpf("0.999") else None for p, a, b in M(e, u, t)]
    free = np.full(k, INF)
    for f, v in ((c13f, v13), (c14f, v14)):
        ok &= inside(f(e, u, t, False), free, [lowcut(w) for w in v]) and inside(-free, f(e, u, t, True), [highcut(w) for w in v])
    a, b = 2 * u - 1, 2 * t - 1
    ok &= inside(sin_b(a, False), sin_b(a, True), [mp.sqrt(1 - p * p) for p, in M(a)])
    ok &= inside(cadd(a, b, False), cadd(a, b, True), [mp.cos(mp.acos(p) + mp.acos(q)) for p, q in M(a, b)])
    # class J on random intervals and random points in them
    l1, l2, w1, w2 = rng.uniform(-3, 3, k), rng.uniform(1e-3, 3, k), rng.random(k) * 10**rng.uniform(-9, 0, k), rng.random(k) * 10**rng.uniform(-9, 0, k)
    p1, p2 = np.clip(l1 + w1 * rng.random(k), l1, l1 + w1), np.clip(l2 + w2 * rng.random(k), l2, l2 + w2)
    I = np.zeros((5, 5, k))
    I[0, 0] = I[1, 1] = 1
    A, B = J(l1, l1 + w1, I[0], I[0]), J(l2, l2 + w2, I[1], I[1])
    P = M(p1, p2)
    for r, f, da, db in ((A + B, lambda a, b: a + b, lambda a, b: mpf(1), lambda a, b: mpf(1)), (A - B, lambda a, b: a - b, lambda a, b: mpf(1), lambda a, b: -mpf(1)),
                         (A * B, lambda a, b: a * b, lambda a, b: b, lambda a, b: a), (A.sq(), lambda a, b: a * a, lambda a, b: 2 * a, lambda a, b: mpf(0)),
                         (A.exp(), lambda a, b: mp.exp(a), lambda a, b: mp.exp(a), lambda a, b: mpf(0)), (B.inv(), lambda a, b: 1 / b, lambda a, b: mpf(0), lambda a, b: -1 / b**2),
                         (B.sqrt(), lambda a, b: mp.sqrt(b), lambda a, b: mpf(0), lambda a, b: 1 / (2 * mp.sqrt(b))), (B.log(), lambda a, b: mp.log(b), lambda a, b: mpf(0), lambda a, b: 1 / b)):
        ok &= inside(r.l, r.h, [f(*v) for v in P]) and inside(r.a[0], r.b[0], [da(*v) for v in P]) and inside(r.a[1], r.b[1], [db(*v) for v in P])
    return count[0] if ok else 0


def trapezoid(M, s):
    """float solution (12) of proof.md for masses (M,M,1,1), as positions"""
    lo, hi = 1e-12, 1 - 1e-12
    for _ in range(200):
        de = (lo + hi) / 2
        t = 0.0
        for _ in range(100):
            T = M * np.exp(t)
            t = np.log((1 + de * T) / (1 + de / T)) / s
        T = M * np.exp(t)
        x, y, l = (1 + de / T)**(-1 / s), (1 + de * T)**(-1 / s), (1 + de)**(-1 / s)
        lo, hi = (de, hi) if l * l + x * y > (1 - de)**(-2 / s) else (lo, de)
    h = np.sqrt(l * l - (x - y)**2 / 4)
    return np.array([[-x / 2, 0], [x / 2, 0], [y / 2, h], [-y / 2, h]])


# ====================================================================== claims
M0 = 7922
A_LOW, A_HIGH = "18.7679", "18.768"
SLABS = (4.0, 8.0, 14.0, 18.0, 20.0, 20.7, 20.767, 20.76790001)  # the last end is above 2 + 18.7679, whatever its rounding
STARTS30 = (
    (0.997238600255, 1.138327708742, 0.968583130305, 0.212647150023, 0.954965672733),
    (0.997238600255, 0.784591450231, 0.954965672733, -0.141089108487, 0.968583130305),
    (0.997229539409, 0.961536479244, 0.977921523361, 0.035693060165, 0.977921523361))

DIST30 = (("1.494638", "1.235938"), ("1.235938", "1.494638"), ("1.371453", "1.371453"))


def slab_box(q, s, w):
    """box of half width w around the shape q, relabelled so that 12 is shortest and r14 <= r23"""
    r = lambda i, j: np.linalg.norm(q[i] - q[j])
    k = int(np.argmin([r(0, 1), r(1, 2), r(2, 3), r(3, 0)]))
    q = np.roll(q, -k, axis=0)
    r12, r13, r24, r14, r23 = r(0, 1), r(0, 2), r(1, 3), r(0, 3), r(1, 2)
    if r14 > r23:
        r13, r24, r14 = r24, r13, r23
    c = [r12, (r13 - 1) / r12, (1 - r14) / r12, (r24 - 1) / r12, s]
    return np.array([[v] for t in c for v in (t - w, t + w)])


def main():
    t0 = time.time()
    res = []
    say = lambda n, ok, text: (res.append(ok), print("CLAIM %d: %s  %s  [%.0f s]" % (n, "PASS" if ok else "FAIL", text, time.time() - t0), flush=True))
    from fractions import Fraction
    assert Fraction(A_LOW) + 2 <= Fraction(SLABS[-1]) and Fraction(float(dn(float(A_HIGH) + 2))) <= Fraction(A_HIGH) + 2 and LN2HI * 2**33 == int(LN2HI * 2**33)

    enc = enclosure_test()
    print("ENCLOSURE TEST: %s  %d bounds compared with mpmath (50 digits)  [%.0f s]" % ("PASS" if enc else "FAIL", enc, time.time() - t0), flush=True)

    alg = algebra_proof()
    print("ALGEBRA: %s  %d polynomial identities behind (3) to (8) of proof.md proved by expansion over the integers  [%.0f s]"
          % ("PASS" if alg else "FAIL", alg, time.time() - t0), flush=True)
    flex = flex_test()
    print("DEFORMATION: %s  formula of Lemma 8 and criterion (14) against second differences of V in 60 digits, 40 random trapezoids, error %.1e  [%.0f s]"
          % ("PASS" if flex < 1e-9 else "FAIL", flex, time.time() - t0), flush=True)

    ok, cnt, _ = certify(2.0, 4.0)
    say(1, ok and enc > 0, "interval certificate: lambda_max(G) < 1 at every strictly convex Dziobek shape for all 0 <= a <= 2 (%d boxes)" % cnt["boxes"])

    err, uniq, found, low = reduction_test(3, 40, 2.0, 25)
    ok2 = err < 1e-6 and uniq and low > 0 and found > 100
    say(2, ok2 and res[0] and alg > 0, "the step from claim 1 to exactly one solution for 0 < a <= 2 is the written proof (proof.md, sections 1 to 3 and 7). "
        "Checked here: claim 1, the identities of that proof symbolically, and in floating point the Hessian "
        "identity and the eigenvalues 1,1,1,1-mu1,1-mu2 (error %.1e), and 40 random cases, each with exactly one convex solution "
        "among %d convergent convex Newton runs" % (err, found))

    ok, tot = True, 0
    for p, q in zip(SLABS, SLABS[1:]):
        r, cnt, _ = certify(p, q)
        ok &= r
        tot += cnt["boxes"]
        print("   s in [%g,%.6g]: %s, %d boxes  [%.0f s]" % (p, q, "certified" if r else "NOT certified", cnt["boxes"], time.time() - t0), flush=True)
    err, uniq, found, low = reduction_test(5, 25, 18.7, 25)
    say(3, ok and enc > 0 and alg > 0 and res[0] and uniq and err < 1e-6 and low > 0 and found > 50, "interval certificate: lambda_max(G) < 1 also for all 2 <= a <= %s "
        "(%d boxes). The step to uniqueness is the same written proof. Tested in floating point: 25 random cases with a < 18.7, each with exactly one convex solution "
        "among %d convergent convex Newton runs" % (A_LOW, tot, found))

    r1, n1 = trapezoids_unstable(M0, float(A_HIGH), 36.0)
    r2 = large_exponent_condition(M0, 36)
    say(4, r1 and r2 and enc > 0 and flex < 1e-9, "masses (%d,%d,1,1): inequality (14) holds at every trapezoid solution for all %s <= a <= 36 (%d boxes), and "
        "condition (E) holds at a = 36. By the written proof (section 8) there are at least three solutions for every a >= %s" % (M0, M0, A_HIGH, n1, A_HIGH))

    k, ds = explicit(STARTS30, (10, 10, 1, 1), 32)
    from mpmath import iv
    small = iv.mpf(1) / 10**6
    near = k == 3 and all((v - iv.mpf(w)).a > -small.a and (v - iv.mpf(w)).b < small.a for pr, tx in zip(ds, DIST30) for v, w in zip(pr, tx))
    say(5, near, "a = 30, masses (10,10,1,1): three certified strictly convex solutions, (r13,r24) = "
        + ", ".join("(%s,%s)" % tx for tx in DIST30) + ", each distance with an error below 0.000001, in the scale omega^2 = a sum m_i")

    # negative controls: wrong inputs that must fail
    s = 20.7685
    q = trapezoid(M0, s)
    lam = np.linalg.eigvalsh(matrix_G(q, s))[1]
    b = slab_box(q, s, 1e-7)
    d1, g1, *_ = stage1(b)
    d2, g2, *_ = stage2(b)
    n1 = lam > 1 and not (d1[0] or g1[0] or d2[0] or g2[0])
    q3 = trapezoid(M0, 20.767)
    b = slab_box(q3, 20.767, 1e-7)
    n1 &= np.linalg.eigvalsh(matrix_G(q3, 20.767))[1] < 1 and bool(stage2(b)[1][0])
    n2 = not certify(20.768, 20.769, max_boxes=600_000)[0]
    n3 = not trapezoids_unstable(M0, 18.7675, 18.7676, 20000)[0]
    n4 = krawczyk([1.0, 0.9, 0.8, 0.1, 0.9], (10, 10, 1, 1), 32) is None or explicit([STARTS30[0], STARTS30[0]], (10, 10, 1, 1), 32)[0] == 0
    print("NEGATIVE CONTROL: %s  degenerate trapezoid at a = 18.7685 (lambda %.6f) is not certified: %s, slab 18.768..18.769 is not certified: %s, "
          "(14) is not proved at a = 18.7675: %s, a repeated solution is not counted twice: %s  [%.0f s]"
          % ("PASS" if n1 and n2 and n3 and n4 else "FAIL", lam, n1, n2, n3, n4, time.time() - t0))
    res.append(n1 and n2 and n3 and n4)
    return 0 if all(res) else 1


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--slab":
        t0 = time.time()
        r, cnt, _ = certify(float(sys.argv[2]), float(sys.argv[3]), seconds=float(sys.argv[4]) if len(sys.argv) > 4 else 1e9)
        print("s in [%s,%s]" % tuple(sys.argv[2:4]), "CERTIFIED" if r else "NOT CERTIFIED", cnt, "%.1f s" % (time.time() - t0))
        sys.exit(0 if r else 1)
    sys.exit(main())
