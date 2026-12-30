"""Rigorous branch and bound for lambda_max(G) < 1 (outward rounded intervals, numpy)."""
import sys
import time
import numpy as np

U = 2.0**-52
TINY = 1e-290
INF = np.inf


# ---------- outward rounding ----------
def dn(a):
    return a - (np.abs(a) * U + TINY)


def up(a):
    return a + (np.abs(a) * U + TINY)


# ---------- exp and log with proved error, only + - * / and scaling by powers of 2 ----------
LN2HI, LN2LO = 0.693147180369123816490, 1.90821492927058770002e-10
COEF = [1.0]
for _k in range(1, 15):
    COEF.append(COEF[-1] / _k)
RX = 2e-14  # relative error allowance of fexp for |x| <= 700 (see proof.md)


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
    """approximate log for x in [1e-290,1e290] together with a verified absolute error bound"""
    y = np.log(x)
    d = np.abs(x * fexp(-y) - 1)
    return y, 2 * d + 6e-14


def log_lo(x):
    y, e = flog(np.maximum(x, 1e-290))
    return np.where(x < 1e-290, -INF, dn(y - e))


def log_hi(x):
    y, e = flog(np.maximum(x, 1e-290))
    return up(y + e)


# ---------- forward mode: value interval and gradient intervals ----------
def imul(al, ah, bl, bh):
    p, q, r, s = al * bl, al * bh, ah * bl, ah * bh
    return dn(np.minimum(np.minimum(p, q), np.minimum(r, s))), up(np.maximum(np.maximum(p, q), np.maximum(r, s)))


def scal(gl, gh, l, h):
    return imul(gl, gh, l, h)


class J:
    """interval value l,h (N,) and gradient a,b (5,N) or None"""
    __slots__ = ("l", "h", "a", "b")

    def __init__(s, l, h, a=None, b=None):
        s.l, s.h, s.a, s.b = l, h, a, b

    def _chain(s, l, h, dl, dh):
        if s.a is None:
            return J(l, h)
        return J(l, h, *imul(s.a, s.b, dl, dh))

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
        if not isinstance(o, J):  # nonnegative or negative float (array), exact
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

    def inv(s):  # s > 0
        l, h = dn(1 / s.h), up(1 / s.l)
        return s._chain(l, h, -up(h * h), -dn(l * l))

    def sqrt(s):  # s > 0
        l, h = dn(np.sqrt(s.l)), up(np.sqrt(s.h))
        return s._chain(l, h, dn(0.5 / h), up(0.5 / l))

    def log(s):
        return s._chain(log_lo(s.l), log_hi(s.h), dn(1 / s.h), up(1 / s.l))

    def exp(s):
        l, h = exp_lo(s.l), exp_hi(s.h)
        return s._chain(l, h, l, h)


def model(v):
    """v = eps,x,y,z,s as J. Returns validity, F, det(M2^2-C_z), tr(M2^2-C_z). z = centre is chosen inside."""
    e, x, y, z, s = v
    r13, r24, r14 = e * x + 1.0, e * y + 1.0, 1.0 - e * z
    ok = r14.l > 0
    r14.l = np.where(ok, r14.l, 0.5)
    r14.h = np.maximum(r14.l, r14.h)
    ms = -s
    E12, E13, E24, E14 = [(ms * r.log()).exp() for r in (e, r13, r24, r14)]
    w12, w14, w13, w24 = E12 + -1.0, E14 + -1.0, 1.0 - E13, 1.0 - E24
    good = (w12.l > 0) & (w14.l > 0) & (E13.l > 0) & (E24.l > 0) & (E12.h < 1e100)
    ok &= good
    for w in (w12, w14, E13, E24):
        w.l = np.where(good, w.l, 0.5)
        w.h = np.where(good, w.h, 1.0)
    P = w13 * w24
    E23, E34 = P * w14.inv() + 1.0, P * w12.inv() + 1.0
    good = (E23.l > 0.5) & (E34.l > 0.5) & (E23.h < 1e100) & (E34.h < 1e100)
    ok &= good
    for w in (E23, E34):
        w.l = np.where(good, w.l, 0.5)
        w.h = np.where(good, w.h, 1.0)
    is_ = s.inv()
    r23, r34 = (-(is_ * E23.log())).exp(), (-(is_ * E34.log())).exp()
    R12, R13, R24, R14, R23, R34 = [r.sq() for r in (e, r13, r24, r14, r23, r34)]
    c1 = ((R12 + R13 - R23) * (e * r13).inv()).half()
    c3 = ((R13 + R14 - R34) * (r13 * r14).inv()).half()
    c4 = ((R12 + R14 - R24) * (e * r14).inv()).half()
    sn = []
    for c in (c1, c3, c4):
        t = 1.0 - c.sq()
        good = t.l > 1e-12
        ok &= good
        t.l = np.where(good, t.l, 0.5)
        t.h = np.where(good, t.h, 1.0)
        sn.append(t.sqrt())
    s1, s3, s4 = sn
    F = c4 - (c1 * c3 - s1 * s3)
    A4, A3, A2 = (e * r13 * s1).half(), (e * r14 * s4).half(), (r13 * r14 * s3).half()
    A1 = A2 + A4 - A3
    qx = [None, e * c1, r13, r14 * c3]
    qy = [None, -(e * s1), None, r14 * s3]
    g = [(1.0 - E12.inv()), (1.0 - E23.inv()), (1.0 - E34.inv()), (1.0 - E14.inv()), (E13.inv() + -1.0), (E24.inv() + -1.0)]
    AA = [A1 * A2, A2 * A3, A3 * A4, A1 * A4, A1 * A3, A2 * A4]
    d = [a * r * h * is_ for a, r, h in zip(AA, (R12, R23, R34, R14, R13, R24), g)]
    nx = [qx[1], qx[1] + qx[2], qx[2] + qx[3], qx[3], qx[2], qx[1] + qx[3]]
    ny = [qy[1], qy[1], qy[3], qy[3], None, qy[1] + qy[3]]
    mid = lambda t: (t.l + t.h) / 2
    W = sum(np.abs(mid(t)) for t in d) + 1e-300
    zx = sum(np.abs(mid(t)) * mid(u) for t, u in zip(d, nx)) / W
    zy = sum(np.abs(mid(t)) * mid(u) for t, u in zip(d, ny) if u is not None) / W
    A3q = A3 * qx[2].sq()
    mxx = A3q - A2 * qx[1].sq() - A4 * qx[3].sq()
    myy = -(A2 * qy[1].sq()) - A4 * qy[3].sq()
    mxy = -(A2 * qx[1] * qy[1]) - A4 * qx[3] * qy[3]
    Pxx, Pyy, Pxy = mxx.sq() + mxy.sq(), mxy.sq() + myy.sq(), mxy * (mxx + myy)
    return ok, F, (Pxx, Pyy, Pxy, d, nx, ny), (zx, zy)


def finish(parts, zc):
    """subtract C_z for the float centre zc and return det and trace of M2^2-C_z"""
    Pxx, Pyy, Pxy, d, nx, ny = parts
    zx, zy = zc
    for t, u, w in zip(d, nx, ny):
        a = u + (-zx)
        if w is None:
            Pxx, Pyy, Pxy = Pxx - t * a.sq(), Pyy - t * (zy * zy), Pxy + t * a * zy
        else:
            b = w + (-zy)
            Pxx, Pyy, Pxy = Pxx - t * a.sq(), Pyy - t * b.sq(), Pxy - t * a * b
    return Pxx * Pyy - Pxy.sq(), Pxx + Pyy


def stage2(b):
    """b (10,N): el eh xl xh zl zh yl yh sl sh. Returns dead, proved, new y range, split scores (4,N)."""
    el, eh, xl, xh, zl, zh, yl, yh, sl, sh = b
    N = el.size
    lohi = ((el, eh), (xl, xh), (yl, yh), (zl, zh), (sl, sh))
    I = np.zeros((5, 5, N))
    for i in range(5):
        I[i, i] = 1.0
    v = [J(l, h, I[i], I[i]) for i, (l, h) in enumerate(lohi)]
    ok, F, parts, zc = model(v)
    c = [np.clip((l + h) / 2, l, h) for l, h in lohi]
    ok0, F0, parts0, zc0 = model([J(t, t) for t in c])
    ok = ok & ok0
    # second identity in the centre: products like zy*zy are rounded once, covered by using an interval for it
    D, Tr = finish(parts, zc0)
    D0, Tr0 = finish(parts0, zc0)
    rad = np.stack([up(np.maximum(h - t, t - l)) for (l, h), t in zip(lohi, c)])
    mag = lambda a, q: np.maximum(np.abs(a), np.abs(q))
    # contract y with F = 0
    sF = sum(up(mag(F.a[i], F.b[i]) * rad[i]) for i in (0, 1, 3, 4))
    sF = up(up(sF) * (1 + 8 * U))
    fl, fh = dn(F0.l - sF), up(F0.h + sF)
    fy_neg = F.b[2] < 0  # F decreasing in y
    use = ok & fy_neg
    gl, gh = np.where(use, dn(-F.b[2]), 1.0), np.where(use, up(-F.a[2]), 1.0)  # |F_y| in [gl,gh]
    # y - yc = F(at yc)/|F_y| in [fl,fh]/[gl,gh]
    dl = np.where(fl < 0, dn(fl / gl), dn(fl / gh))
    dh = np.where(fh > 0, up(fh / gl), up(fh / gh))
    y1, y2 = np.where(use, np.maximum(yl, dn(c[2] + dl)), yl), np.where(use, np.minimum(yh, up(c[2] + dh)), yh)
    dead = y1 > y2
    # centred form with multiplier mu that cancels the y derivative
    fm = (F.a[2] + F.b[2]) / 2
    ry = np.where(dead, 0, up(np.maximum(np.maximum(y2 - c[2], c[2] - y1), 0)))
    rad[2] = ry
    out = []
    pen = None
    for G, G0 in ((D, D0), (Tr, Tr0)):
        gm = (G.a[2] + G.b[2]) / 2
        mu = np.where(use, -gm / np.where(use, fm, 1.0), 0.0)
        a, q = imul(F.a, F.b, mu, mu)
        a, q = dn(G.a + a), up(G.b + q)
        t = up(mag(a, q) * rad)
        tot = up(t.sum(0) * (1 + 8 * U))
        lo, _ = imul(F0.l, F0.h, mu, mu)
        out.append(dn(dn(G0.l + lo) - tot))
        if pen is None:
            pen = (q - a) * rad / np.maximum(np.abs(G0.l), 1e-30)
    proved = ok & (out[0] > 0) & (out[1] > 0)
    return dead & ok, proved, y1, y2, pen, ok, out[0] / np.maximum(np.abs(D0.l), 1e-30)
