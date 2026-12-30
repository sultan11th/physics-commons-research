# PROTOTYPE, plain floats, no directed rounding. 4 parameters (eps,x,z,s), y contracted by planarity.
# usage: p1.py eps0 eps1 s0 s1 seconds [level]
import sys, time
import numpy as np

sq = lambda a: a * a
TINY = 1e-300


def em(eps, u, s, sg):
    """((1+sg*eps*u)^s - 1)/(sg*eps), any sign of s"""
    e = np.maximum(eps, 1e-12)
    return np.where(eps > 1e-12, sg * np.expm1(s * np.log1p(sg * e * u)) / e, s * u)


def tof(eps, H, s):
    """(1-(1+eps H)^(-1/s))/eps"""
    e = np.maximum(eps, 1e-12)
    return np.where(eps > 1e-12, -np.expm1(-np.log1p(e * H) / s) / e, H / s)


def powr(r, s):
    return np.where(r > 0, np.exp(s * np.log(np.maximum(r, TINY))), 0.0)


def sinr(cl, ch):
    a = np.sqrt(np.maximum(0, 1 - cl * cl))
    b = np.sqrt(np.maximum(0, 1 - ch * ch))
    return np.minimum(a, b), np.where((cl <= 0) & (ch >= 0), 1.0, np.maximum(a, b))


def c13f(e, x, t):
    return np.clip(((x + t) + e * (1 + x * x - t * t) / 2) / (1 + e * x), -1, 1)


def c14f(e, z, y):
    return np.clip((-(z + y) + e * (1 + z * z - y * y) / 2) / (1 - e * z), -1, 1)


def r34f(e, wx, wy, s12, s):
    """(1+w34)^(-1/s), w34 = (eps wx)(eps wy)/(eps^-s12 - 1)"""
    es = powr(e, s12)
    w = np.where(e >= 1, 1e300, e * e * wx * wy * es / np.maximum(1 - es, 1e-300))
    return np.exp(-np.log1p(w) / s)


def cadd(c1, c2):
    """cos(acos c1 + acos c2), or -1 when the sum exceeds pi"""
    s1 = np.sqrt(np.maximum(0, 1 - c1 * c1))
    s2 = np.sqrt(np.maximum(0, 1 - c2 * c2))
    return np.where(s1 * c2 + c1 * s2 < 0, -1.0, c1 * c2 - s1 * s2)


def step(b, iters=6):
    el, eh, xl, xh, zl, zh, yl, yh, sl, sh = b
    zh = np.where(el > 0, np.minimum(zh, (1 - el) / np.maximum(el, TINY)), zh)
    dead = zl > zh
    bad = 1 - eh * zh <= 1e-6
    zz = np.where(bad, 0.0, zh)
    r14l = np.maximum(np.where(bad, 1e-6, 1 - eh * zz), el)
    r14h = 1 - el * zl
    r13l, r13h = 1 + el * xl, 1 + eh * xh
    dead |= el > r14h
    # w/eps. For t the quotient w13/eps is decreasing in eps, for r34 the product w13 itself is increasing in eps.
    w13h, w13l = -em(el, xh, -sh, 1), -em(eh, xl, -sl, 1)
    w14l = -em(el, zl, -sl, -1)
    w14h = np.where(bad, 1e300, -em(eh, zz, -sh, -1))
    v13h, v13l = -em(eh, xh, -sh, 1), -em(el, xl, -sl, 1)

    def t_hi(y):
        H = np.minimum(w13h * -em(el, y, -sh, 1) / np.maximum(w14l, TINY), w14h)
        t = np.where(H < 1e200, tof(el, np.minimum(H, 1e200), sl), 1.0)
        return np.minimum(np.minimum(t, zh), 1)

    def t_lo(y):
        return tof(eh, w13l * -em(eh, y, -sl, 1) / w14h, sh)

    def r34_lo(y):
        return np.maximum(el, r34f(eh, v13h, -em(eh, y, -sh, 1), sl, sl))

    def r34_hi(y):
        return np.minimum(1, r34f(el, v13l, -em(el, y, -sl, 1), sh, sh))

    def c34(r34, r13, hi):
        A = np.maximum(r13 * r13 - r34 * r34, 0)
        f = lambda r: (A / r + r) / (2 * r13)
        a, c = f(r14l), f(r14h)
        if hi:
            return np.minimum(1, np.maximum(a, c))
        q = np.sqrt(A)
        return np.where((q >= r14l) & (q <= r14h), q / r13, np.minimum(a, c))

    def excl_up(y):  # every y' >= y is impossible
        return c14f(eh, zl, y) < cadd(c13f(el, xl, t_lo(y)), c34(r34_hi(y), r13l, False))

    def excl_dn(y):  # every y' <= y is impossible
        return (c14f(el, zz, y) > cadd(c13f(eh, xh, t_hi(y)), c34(r34_lo(y), r13h, True))) & ~bad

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
    r24l, r24h = 1 + el * yl, 1 + eh * yh
    r23h, r23l = 1 - el * tl, np.maximum(np.maximum(1 - eh * th, el), 1e-6)
    ctl, cth = c13f(el, xl, tl), c13f(eh, xh, th)
    cpl, cph = c34(r34h, r13l, False), c34(r34l, r13h, True)
    csl = np.maximum(np.where(bad, -1, c14f(el, zz, yh)), cadd(ctl, cpl))
    csh = np.minimum(c14f(eh, zl, yl), cadd(cth, cph))
    dead |= csl > csh
    (stl, sth), (spl, sph), (ssl, ssh) = sinr(ctl, cth), sinr(cpl, cph), sinr(csl, csh)
    a4l, a4h = r13l * stl / 2, r13h * sth / 2
    a3l, a3h = r14l * ssl / 2, r14h * ssh / 2
    A2l, A2h = r13l * r14l * spl / 2, r13h * r14h * sph / 2
    d = a4l - a3h
    A1l = A2l + np.where(d > 0, el, eh) * d
    d = a4h - a3l
    A1h = A2h + np.where(d > 0, eh, el) * d
    c3 = lambda p24, p34, p23: (p23 * p23 + p34 * p34 - p24 * p24) / (2 * p23 * p34)
    c3l = np.clip(c3(r24h, r34l, r23l), -1, 1)
    c3h = np.clip(np.max([c3(r24l, p, q) for p in (r34l, r34h) for q in (r23l, r23h)], axis=0), -1, 1)
    s3l, s3h = sinr(c3l, c3h)
    A1l = np.maximum(A1l, r23l * r34l * s3l / 2)
    A1h = np.minimum(A1h, r23h * r34h * s3h / 2)
    und = (a4l <= 0) | (a3l <= 0) | (A2l <= 0) | (A1l <= 0) | bad
    A1l, A2l, a3l, a4l = [np.where(und, 1.0, v) for v in (A1l, A2l, a3l, a4l)]
    p13l, p13h = em(el, xl, sl, 1) / sl, em(eh, xh, sh, 1) / sh
    p24l, p24h = em(el, yl, sl, 1) / sl, em(eh, yh, sh, 1) / sh
    m14l, m14h = em(eh, zl, sh, -1) / sh, em(el, zh, sl, -1) / sl
    m23l, m23h = em(eh, tl, sh, -1) / sh, em(el, th, sl, -1) / sl
    g12l, g12h = (1 - powr(eh, sh)) / sh, (1 - powr(el, sl)) / sl
    g34l, g34h = (1 - powr(r34h, sh)) / sh, (1 - powr(r34l, sl)) / sl
    R13, R14, R23, R24, R34 = [sq(v) for v in (r13h, r14h, r23h, r24h, r34h)]
    q13, q14, q23, q24, q34 = [sq(v) for v in (r13l, r14l, r23l, r24l, r34l)]
    om = (A1l * A2l * g12l + a3l * a4l * q34 * g34l + A1l * a3l * q13 * p13l + A2l * a4l * q24 * p24l
          + A1l * a4l * q14 * m14l + A2l * a3l * q23 * m23l)
    e2 = eh * eh
    T = A1h**2 * R13 * R14 / 4 * (g12h * p13h / (A2l * a3l) + g12h * m14h / (A2l * a4l) + p13h * m14h / (a3l * a4l))
    T = T + A2h**2 * R23 * R24 / 4 * (g12h * m23h / (A1l * a3l) + g12h * p24h / (A1l * a4l) + m23h * p24h / (a3l * a4l))
    T = T + a3h**2 * R13 * R23 * R34 / 4 * (e2 * p13h * m23h / (A1l * A2l) + p13h * g34h / (A1l * a4l) + m23h * g34h / (A2l * a4l))
    T = T + a4h**2 * R14 * R24 * R34 / 4 * (e2 * m14h * p24h / (A1l * A2l) + m14h * g34h / (A1l * a3l) + p24h * g34h / (A2l * a3l))
    P12h, P12l = e2 * R34 / (4 * sq(A1l * A2l)), el * el * q34 / (4 * sq(A1h * A2h))
    P34h, P34l = 1 / (4 * sq(a3l * a4l)), 1 / (4 * sq(a3h * a4h))
    P13h, P13l = R24 / (4 * sq(A1l * a3l)), q24 / (4 * sq(A1h * a3h))
    P24h, P24l = R13 / (4 * sq(A2l * a4l)), q13 / (4 * sq(A2h * a4h))
    P14h, P14l = R23 / (4 * sq(A1l * a4l)), q23 / (4 * sq(A1h * a4h))
    P23h, P23l = R14 / (4 * sq(A2l * a3l)), q14 / (4 * sq(A2h * a3h))
    T = T + A1h * A2h * a3h * a4h * (
        g12h * g34h * R34 * np.maximum(0, P13h + P14h + P23h + P24h - P12l - P34l)
        + p13h * p24h * R13 * R24 * np.maximum(0, P12h + P14h + P23h + P34h - P13l - P24l)
        + m14h * m23h * R14 * R23 * np.maximum(0, P12h + P13h + P24h + P34h - P14l - P23l))
    tr = np.where(und, np.inf, T / np.maximum(om, TINY))
    return dead, tr, np.array([el, eh, xl, xh, zl, zh, yl, yh, sl, sh])


def split(b):
    w = np.stack([b[1] - b[0], b[3] - b[2], b[5] - b[4], (b[9] - b[8]) * 0.6 / b[8]])
    j = w.argmax(0)
    lo, hi = b.copy(), b.copy()
    for k, q in enumerate((0, 2, 4, 8)):
        m = j == k
        mid = (b[q] + b[q + 1]) / 2
        lo[q + 1][m] = mid[m]
        hi[q][m] = mid[m]
    return np.concatenate([lo, hi], 1)


def main():
    np.seterr(all="ignore")
    E0, E1, S0, S1, lim = map(float, sys.argv[1:6])
    lev = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
    st = [np.array([[E0], [E1], [0.0], [1.0], [0.0], [1.0], [0.0], [1.0], [S0], [S1]])]
    n = ex = pr = 0
    N = 1 << 14
    t0 = time.time()
    while st and time.time() - t0 < lim:
        b = st.pop()
        while st and b.shape[1] < N:
            b = np.concatenate([b, st.pop()], 1)
        if b.shape[1] > N:
            st.append(b[:, N:])
            b = b[:, :N]
        n += b.shape[1]
        d, tr, b = step(b)
        ok = tr < lev
        ex += int(d.sum())
        pr += int((ok & ~d).sum())
        b = b[:, ~(d | ok)]
        if b.shape[1]:
            st.append(split(b))
    left = sum(v.shape[1] for v in st)
    print(*sys.argv[1:], "DONE" if not st else "LEFT %d" % left, "boxes", n, "excl", ex, "proved", pr, "%.1fs" % (time.time() - t0), flush=True)
    if st:
        print(st[-1][:, :3].T.round(4))


if __name__ == "__main__":
    main()
