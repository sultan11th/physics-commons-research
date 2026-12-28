"""Checker for the universal main field theorem. Run: python3 -I verify.py  (from inside out/)

Everything that enters the proof is either exact rational arithmetic or interval arithmetic
with outward rounding after every operation. The exclusion part reads the certificate
exclusion_tree.txt, a binary subdivision of the parameter box, and re-checks every leaf.
No search is done here. Names follow proof.md.
"""
import os, sys, time
from fractions import Fraction as Fr
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EPS, TINY = 2.0 ** -51, 1e-300


def up(x):
    """A float >= every real number that rounds to x (x + 2 ulp or more)."""
    return x + np.abs(x) * EPS + TINY


def dn(x):
    return x - np.abs(x) * EPS - TINY


class I:
    """Interval [l, h], entries are floats or numpy arrays. Every operation rounds outward."""
    __slots__ = ("l", "h")
    __array_ufunc__ = None

    def __init__(self, l, h=None):
        self.l = np.asarray(l, dtype=float)
        self.h = self.l if h is None else np.asarray(h, dtype=float)

    def __add__(a, b):
        b = iv(b)
        return I(dn(a.l + b.l), up(a.h + b.h))
    __radd__ = __add__

    def __neg__(a):
        return I(-a.h, -a.l)

    def __sub__(a, b):
        b = iv(b)
        return I(dn(a.l - b.h), up(a.h - b.l))

    def __rsub__(a, b):
        return iv(b) - a

    def __mul__(a, b):
        b = iv(b)
        p, q, r, s = a.l * b.l, a.l * b.h, a.h * b.l, a.h * b.h
        return I(dn(np.minimum(np.minimum(p, q), np.minimum(r, s))),
                 up(np.maximum(np.maximum(p, q), np.maximum(r, s))))
    __rmul__ = __mul__

    def inv(a):
        if not np.all((a.l > 0) | (a.h < 0)):
            raise ZeroDivisionError("interval contains zero")
        return I(dn(1.0 / a.h), up(1.0 / a.l))

    def __truediv__(a, b):
        return a * iv(b).inv()

    def __rtruediv__(a, b):
        return iv(b) * a.inv()

    def sq(a):
        m = np.maximum(np.abs(a.l), np.abs(a.h))
        k = np.where(a.l > 0, a.l, np.where(a.h < 0, -a.h, 0.0))
        return I(np.maximum(dn(k * k), 0.0), up(m * m))

    def sqrt(a):
        if not np.all(a.l >= 0):
            raise ValueError("sqrt of a negative interval")
        return I(np.maximum(dn(np.sqrt(a.l)), 0.0), up(np.sqrt(a.h)))

    def pos(a):
        """max(a, 0)"""
        return I(np.maximum(a.l, 0.0), np.maximum(a.h, 0.0))

    def cut(a, lo, hi):
        """Intersection with [lo, hi], used only where the quantity is known to lie there."""
        return I(np.maximum(a.l, lo), np.minimum(a.h, hi))

    def mag(a):
        return np.maximum(np.abs(a.l), np.abs(a.h))


def iv(x):
    return x if isinstance(x, I) else I(x)


def hull(a, b):
    a, b = iv(a), iv(b)
    return I(np.minimum(a.l, b.l), np.maximum(a.h, b.h))


def rat(p, q):
    return I(float(p)) / I(float(q))


def pick(c, a, b):
    """Entrywise a where c holds, else b."""
    a, b = iv(a), iv(b)
    return I(np.where(c, a.l, b.l), np.where(c, a.h, b.h))


LAM = rat(2, 3) / I(15.0).sqrt()
HLAM = rat(1, 2) * LAM
PI = I(3.141592653589793, 3.1415926535897936)   # 3.14159265358979323846 lies between them
DH = rat(2492, 10000)                            # upper bound for d_*, claim 1
DL = rat(13, 100)                                # lower bound for d_*, claim 1
THIRD = rat(1, 3)

# ----------------------------------------------------------------------------------------------
# the root map  F(a, lb, P) = min(1, positive root of 2 a f^3 - lb f^2 - 2 P),  a > 0, lb > 0, P >= 0
# ----------------------------------------------------------------------------------------------


def newton(a, lb, P):
    f = np.ones(np.broadcast(a, lb, P).shape)
    for _ in range(60):
        s = ((2 * a * f - lb) * f * f - 2 * P) / np.maximum((6 * a * f - 2 * lb) * f, 1e-30)
        f = np.maximum(f - np.where(2 * a - lb - 2 * P > 0, s, 0.0), 1e-9)
        if np.max(np.abs(s) * (2 * a - lb - 2 * P > 0)) < 1e-13:
            break
    return np.minimum(f, 1.0)


def cubic(g, a, lb, P):
    g = I(g)
    return (I(2.0) * I(a) * g - I(lb)) * g.sq() - I(2.0) * I(P)


def root_lo(a, lb, P, g=None):
    """Verified lower bound of F at the exact float arguments (sign of the cubic at the bound)."""
    f = newton(a, lb, P) if g is None else g
    c = np.where(f >= 1.0, 1.0, f * (1 - 1e-11))
    ok = cubic(c, a, lb, P).h <= 0
    c = np.where(ok, c, f * (1 - 1e-7))
    ok = cubic(c, a, lb, P).h <= 0
    fall = np.minimum(1.0, (I(lb) / (I(2.0) * I(a))).l)      # root >= lb/(2a) always
    return np.where(ok, c, fall)


def root_hi(a, lb, P, g=None):
    f = newton(a, lb, P) if g is None else g
    c = f * (1 + 1e-11)
    ok = (c < 1) & (cubic(c, a, lb, P).l >= 0)
    c = np.where(ok, c, f * (1 + 1e-7))
    ok = (c < 1) & (cubic(c, a, lb, P).l >= 0)
    return np.where(ok, c, 1.0)


def frange(t, u, z2, P, b):
    """Range of F(b^2 s^2 + z^2, lam b, P) for s in [t,u], z^2 in z2, P in P (P>=0), b in b.
    Lemma 9: F decreases in s and z^2, increases in P, is quasi-concave in b."""
    bl, bh = I(b.l), I(b.h)
    tt, uu = I(t).sq(), I(u).sq()
    lo = np.minimum(root_lo((bl.sq() * uu + I(z2.h)).h, (LAM * bl).l, P.l),
                    root_lo((bh.sq() * uu + I(z2.h)).h, (LAM * bh).l, P.l))
    a1, l1 = bl.sq() * tt + I(z2.l), LAM * bl
    a2, l2 = bh.sq() * tt + I(z2.l), LAM * bh
    g1, g2 = newton(a1.l, l1.h, P.h), newton(a2.l, l2.h, P.h)
    r1, r2 = root_hi(a1.l, l1.h, P.h, g1), root_hi(a2.l, l2.h, P.h, g2)
    r1lo = root_lo(a1.h, l1.l, P.h, g1)
    c2 = (I(4.0) * tt * I(r2) * bh).h < LAM.l                 # max over b at the right end
    c1 = (I(4.0) * tt * I(r1lo) * bl).l > LAM.h               # max over b at the left end
    hi = np.where(c2, r2, np.where(c1, r1, 1.0))
    rest = ~(c1 | c2) & (r2 < 1)
    if np.any(rest):
        hi = np.where(rest, root_hi(a1.l, l2.h, P.h), hi)
    return I(lo, np.maximum(hi, lo))


# ----------------------------------------------------------------------------------------------
# claim 1: a priori facts
# ----------------------------------------------------------------------------------------------


def witness_ratio(w, den, d):
    """Exact 135 A B(d) / D^2 for the step function with values w/den on equal bins."""
    n = len(w)
    h = Fr(1, n)
    f = [Fr(x, den) for x in w]
    X = [Fr(0)]
    for x in f:
        X.append(X[-1] + h / x)
    V = A = B = Fr(0)
    for j in range(n - 1, -1, -1):
        V += h * X[j] + h * h / f[j] / 2
        c = (V - d, -X[j], -1 / f[j] / 2)
        B += f[j] ** 2 * sum(c[a] * c[e] * h ** (a + e + 1) / (a + e + 1) for a in range(3) for e in range(3))
        A += f[j] ** 2 * h ** 3 * ((j + 1) ** 3 - j ** 3) / 3
    return 135 * A * B / (h * sum(f)) ** 2


WITNESS = [1000] * 70 + [997, 979, 957, 936, 913, 891, 868, 846, 823, 799, 776, 753, 729, 706, 682, 658, 635,
           610, 586, 562, 537, 511, 485, 458, 430, 400, 368, 331, 287, 221]


def Gfun(D):
    """(pi/sqrt135)(1 + DH sqrt(D)/(1/3 - DH D)), an increasing function of D that bounds M D."""
    return PI / I(135.0).sqrt() * (1 + DH * D.sqrt() / (THIRD - DH * D))


def Amin(D):
    s = 1 - (1 - D).pos().sqrt()
    return s * s * s * (rat(4, 3) - s)


BOX_LO, BOX_HI = (0.25, 0.0, 0.14), (1.05, 0.5, 3.1)


def claim1(wit):
    r = witness_ratio(wit, 1000, Fr(2492, 10000))
    ok = r < 1
    low = THIRD - rat(3, 4) * PI / I(135.0).sqrt()
    ok &= bool(low.l > 0.13)
    D0 = 0.379
    ok &= bool(Gfun(I(D0)).h < rat(4, 9).l)                       # hence D > 0.379
    g = np.linspace(D0, 1.0, 2001)
    M = (Gfun(I(g[1:])) / I(g[:-1])).h.max()                      # M <= G(D)/D cell by cell
    ok &= bool((I(M) - DL).h < BOX_HI[0] and (rat(1, 2) - DH).l > BOX_LO[0])
    bup = (LAM * I(D0) / (2 * Amin(I(D0)))).h
    blo = ((THIRD - DH) * I(3.0).sqrt()).l
    ok &= bool(bup < BOX_HI[2] and blo > BOX_LO[2])
    s = "witness ratio<=%s, lower bound for d %s, M<=%s, b in [%s,%s]" % (
        upto(up(float(r)), 6), downto(low.l, 4), upto(M, 4), downto(blo, 4), upto(bup, 4))
    return ok, s


# ----------------------------------------------------------------------------------------------
# claim 2: exclusion outside the cube
# ----------------------------------------------------------------------------------------------
CENTER, RAD = (.26693926, .34958235, .37270626), .005
CUBE_LO, CUBE_HI = [c - RAD for c in CENTER], [c + RAD for c in CENTER]


def leaves(tree):
    """Decode the subdivision. x,y,z = halve z0,q,b. A = a priori, I = in the cube, digit k = 16*2^k steps."""
    st, out = [(BOX_LO, BOX_HI)], {}
    for c in tree:
        lo, hi = st.pop()                      # IndexError if the tree is too long
        if c in "xyz":
            k = "xyz".index(c)
            m = .5 * (lo[k] + hi[k])
            assert lo[k] < m < hi[k]
            st.append((lo[:k] + (m,) + lo[k + 1:], hi))
            st.append((lo, hi[:k] + (m,) + hi[k + 1:]))
        else:
            out.setdefault(c, []).append((lo, hi))
    assert not st, "tree does not cover the box"
    return {c: (np.array([x[0] for x in v]).T, np.array([x[1] for x in v]).T) for c, v in out.items()}


def excluded_apriori(lo, hi):
    """Lemma 7: relations between z0, q, b that hold for every minimizer."""
    z0 = I(lo[0], hi[0])
    Ml, Mh = I((z0 + DL).l), I((z0 + DH).h)
    D = np.ones(lo.shape[1])
    for _ in range(30):
        D = np.minimum(D, (Gfun(I(D)) / Ml).h)
    Dmin = (rat(4, 9) / Mh).l
    bad = (Mh.h < .5) | (Dmin > D)
    c = THIRD - DH * I(D)
    Dm = I(np.minimum(Dmin, 1.0))
    bad |= lo[2] > (LAM * Dm / (2 * Amin(Dm))).h
    bad |= hi[2] < (2 * c.sq() / (LAM * I(D))).l
    p = (rat(1, 2) - DH - 1 / (270 * c.sq())) / (8 * Mh.sq())
    bad |= (I(hi[1]) * I(hi[0])).h < p.l
    return bad


def excluded_flow(lo, hi, n):
    """Lemma 10: enclose any minimizer with parameters in the boxes, True where a contradiction appears."""
    N = lo.shape[1]
    b, z, P = I(lo[2], hi[2]), I(lo[0], hi[0]), I(lo[1], hi[1]) * I(lo[0], hi[0])
    P = P.pos()
    w = q = A = B = D = I(np.zeros(N))
    bad, idx, live = np.zeros(N, bool), np.arange(N), np.ones(N, bool)
    h, H2 = I(1.0 / n), I(0.5 / n)             # n is a power of two, exact
    for i in range(n):
        t, u, v = i / n, (i + 1) / n, I((n - i - 1) / n)
        # ranges on the step
        zm = np.maximum(up(z.h * z.h), DH.sq().h)
        fl = np.minimum(1.0, np.minimum((LAM * I(b.l) / (2 * (I(b.l).sq() * I(u).sq() + I(zm)))).l,
                                        (LAM * I(b.h) / (2 * (I(b.h).sq() * I(u).sq() + I(zm)))).l))
        Pr = np.maximum(0.0, (I(P.l) + h * (I(np.minimum(q.l, 0.0)) - H2 * I(np.maximum(z.h, 0.0)))).l)
        Ps = I(np.minimum(Pr, P.h), P.h)
        for _ in range(2):
            zr = np.maximum(-DH.h, (I(z.l) + h * (I(np.minimum(w.l, 0.0)) - H2 / I(fl))).l)
            Z = I(np.minimum(zr, z.h), z.h)
            F = frange(t, u, Z.sq(), Ps, b)
            fl = np.maximum(fl, F.l)
        g, f2 = 1 / F, F.sq()
        G = f2 * Z
        # exact Taylor formula with integral remainder
        z, w = z + h * (w - H2 * g), w - h * g
        P, q = P + h * (q - H2 * G), q - h * G
        A = A + h * ((I(t).sq() + I(t) * u + I(u).sq()) / 3) * f2
        B = B + h * Z.sq() * f2
        D = D + h * F
        # known facts about minimizers, at time u
        x = (z.h < -DH.h) | (P.h < 0)
        Dm = (D + v).h
        x |= (I(b.l) * I(A.l)).l > (HLAM * I(Dm)).h
        x |= B.l > (I(b.h) * HLAM * I(Dm)).h
        z, P = I(np.maximum(z.l, -DH.h), z.h), I(np.maximum(P.l, 0.0), P.h)
        if i < n - 1:
            wl = np.maximum(w.l, ((v.sq() * .5 - DH - I(z.h)) / v).l)
            ql = np.maximum(q.l, (-(I(P.h) / v) - DH * v * .5).l)
            qh = np.minimum(np.minimum(q.h, 0.0), (I(np.maximum(z.h, 0.0)) * v * .5 - I(P.l) / v).h)
            x |= (wl > w.h) | (ql > qh)
            w, q = I(np.minimum(wl, w.h), w.h), I(np.minimum(ql, qh), qh)
        else:
            x |= (z.l > -DL.l) | (P.l > 0)
            x |= (I(b.h) * I(A.h)).h < (HLAM * I(D.l)).l
            x |= B.h < (I(b.l) * HLAM * I(D.l)).l
        x &= live
        bad[idx[x]] = True
        live = live & ~x
        if live.sum() == 0:
            break
        if i % 16 == 15 and live.mean() < .8:          # drop the finished boxes
            z, w, P, q, A, B, D, b = [I(s.l[live], s.h[live]) for s in (z, w, P, q, A, B, D, b)]
            idx, live = idx[live], np.ones(int(live.sum()), bool)
    return bad


def claim2(tree):
    lv = leaves(tree)
    ok, cnt, steps = True, {}, 0
    for c in sorted(lv):
        lo, hi = lv[c]
        cnt[c] = lo.shape[1]
        if c == "A":
            good = excluded_apriori(lo, hi)
        elif c == "I":
            good = np.all([(lo[j] >= CUBE_LO[j]) & (hi[j] <= CUBE_HI[j]) for j in range(3)], axis=0)
        else:
            n = 16 << int(c)
            steps += n * cnt[c]
            good = excluded_flow(lo, hi, n)
        ok &= bool(np.all(good))
    return ok, "%d leaves of the certificate, by kind %s, %d box steps" % (sum(cnt.values()), cnt, steps)


# ----------------------------------------------------------------------------------------------
# claim 3: injectivity of the residual map on the cube.  claim 4: shape data on the cube
# ----------------------------------------------------------------------------------------------
JINV0 = [[-1.443, 1.975, 1.237], [2.854, 1.04, 0.585], [-5.661, 6.701, -1.212]]   # any fixed matrix is allowed
CLAMP = 0.3


def step_ranges(t, u, h, z, w, P, q, b):
    """Ranges on [t,u] for the clamped system of section 7 (|z| cut at CLAMP inside F, P replaced by max(P,0))."""
    cl = I(-CLAMP, CLAMP)
    f0 = np.minimum((LAM * b / (2 * (b.sq() * I(u).sq() + I(CLAMP).sq()))).l, 1.0)
    hh = I(np.zeros_like(h.l), h.h)
    zd = I(-(1 / I(f0)).h, -1.0)
    Z = z + hh * (w + hh * zd * .5)
    F = I(f0, np.ones_like(f0))
    for _ in range(2):
        zc = I(np.maximum(Z.l, -CLAMP), np.minimum(np.maximum(Z.h, -CLAMP), CLAMP))
        Ps = P + hh * (q - hh * F.sq() * zc * .5)
        F = frange(t, u, zc.sq(), Ps.pos(), b)
        Z = z + hh * (w - hh * (1 / F) * .5)
    ok = np.all(np.abs(Z.l) < CLAMP) and np.all(np.abs(Z.h) < CLAMP)
    return F, Z, Ps, bool(ok)


def variational(cl, ch, n):
    """Lemma 12. cl, ch: arrays (3, N) of parameter boxes (z0,q,b). Returns the enclosure of J (3x3 list of
    intervals), and shape data."""
    N = cl.shape[1]
    p = [I(cl[j], ch[j]) for j in range(3)]
    zero, one = I(np.zeros(N)), I(np.ones(N))
    b, z, w, P, q = p[2], p[0], zero, p[0] * p[1], zero
    A = B = zero
    U = [[one, zero, p[1], zero], [zero, zero, p[0], zero], [zero, zero, zero, zero]]
    dA, dB, dD = [zero] * 3, [zero] * 3, [zero] * 3
    h = I(1.0 / n)
    ok, notcap_first, amono, pmax = True, 1.0, np.inf, -np.inf
    for i in range(n):
        t, u = i / n, (i + 1) / n
        T = I(t, u)
        F, Z, Ps, good = step_ranges(t, u, h, z, w, P, q, b)
        ok &= good
        Pp = Ps.pos()
        g, f2 = 1 / F, F.sq()
        g2, G = g.sq(), f2 * Z
        S = 2 * (b.sq() * T.sq() + Z.sq()) - LAM * b - 2 * Pp
        cap, free = S.h <= 0, (S.l > 0) & (Ps.l >= 0)
        if not np.all(cap) or notcap_first < 1:              # from the first such step on, for all boxes
            notcap_first = min(notcap_first, t)
            amono = min(amono, float((2 * b.sq() * T + 2 * Z * hull(w, w - h * g)).l.min()))
            pmax = max(pmax, float(hull(q, q - h * G).h.max()))
        # partial derivatives of F on the free branch, G_f = lam b f + 6 P/f
        iGf = 1 / (LAM * b * F + 6 * Pp * g)
        f3 = f2 * F
        c = [-4 * Z * f3 * iGf, 2 * iGf, (LAM * f2 - 4 * b * T.sq() * f3) * iGf]
        c = [pick(cap, zero, pick(free, x, hull(x, 0.0))) for x in c]
        for k in range(3):
            x = U[k]
            r = (np.maximum.reduce([y.mag() for y in x]) + 1) * (80.0 / n)
            dz, dP = I(x[0].l - r, x[0].h + r), I(x[2].l - r, x[2].h + r)
            hh = I(0.0, h.h)
            for it in range(3):
                df = c[0] * dz + c[1] * dP + (c[2] if k == 2 else 0.0)
                ddz = g2 * df
                ddP = -(2 * F * Z * df + f2 * dz)
                nz = x[0] + hh * (x[1] + hh * ddz * .5)
                nP = x[2] + hh * (x[3] + hh * ddP * .5)
                if it == 0:                                 # strict inclusion, first exit argument
                    ok &= bool(np.all((nz.l > dz.l) & (nz.h < dz.h) & (nP.l > dP.l) & (nP.h < dP.h)))
                dz, dP = nz, nP
            df = c[0] * dz + c[1] * dP + (c[2] if k == 2 else 0.0)
            ddz, ddP = g2 * df, -(2 * F * Z * df + f2 * dz)
            dA[k] = dA[k] + h * (2 * T.sq() * F * df)
            dB[k] = dB[k] + h * (2 * Z * f2 * dz + 2 * Z.sq() * F * df)
            dD[k] = dD[k] + h * df
            U[k] = [x[0] + h * (x[1] + h * ddz * .5), x[1] + h * ddz,
                    x[2] + h * (x[3] + h * ddP * .5), x[3] + h * ddP]
        A, B = A + h * T.sq() * f2, B + h * Z.sq() * f2
        z, w = z + h * (w - h * g * .5), w - h * g
        P, q = P + h * (q - h * G * .5), q - h * G
    J = [[U[k][2] for k in range(3)],
         [b * dA[k] - HLAM * dD[k] + (A if k == 2 else 0.0) for k in range(3)],
         [dB[k] / b - HLAM * dD[k] - (B / b.sq() if k == 2 else 0.0) for k in range(3)]]
    return J, dict(ok=ok, first=notcap_first, amono=amono, pmax=pmax)


def dominated(J):
    """Entrywise bound H of |J0inv J - 1| over all boxes."""
    H = np.zeros((3, 3))
    for i in range(3):
        for k in range(3):
            s = sum((I(JINV0[i][j]) * J[j][k] for j in range(3)), I(0.0)) - (1.0 if i == k else 0.0)
            H[i, k] = float(np.max(s.mag()))
    return H


def contracts(H):
    """Look for v > 0 with H v < v, checked with upward rounding. Returns v or None."""
    v = np.ones(3)
    for _ in range(200):
        v = H @ v + 1e-3 * v.max()
        v /= v.max()
    Hv = [up(up(up(H[i, 0] * v[0]) + up(H[i, 1] * v[1])) + up(H[i, 2] * v[2])) for i in range(3)]
    return (v, max(Hv[i] / v[i] for i in range(3))) if all(Hv[i] < v[i] for i in range(3)) else (None, None)


def cube_grid(m):
    e = [np.linspace(CUBE_LO[j], CUBE_HI[j], m + 1) for j in range(3)]
    for j in range(3):
        e[j][0], e[j][-1] = CUBE_LO[j], CUBE_HI[j]
    g = np.indices((m, m, m)).reshape(3, -1)
    return (np.array([e[j][g[j]] for j in range(3)]), np.array([e[j][g[j] + 1] for j in range(3)]))


# ----------------------------------------------------------------------------------------------
# claim 5: second order enclosure of one small box, constants
# ----------------------------------------------------------------------------------------------


def flow2(p, n):
    """p = (z0,q,b) intervals of length-one arrays. Second order version of the same step."""
    b, z, P = p[2], p[0], p[0] * p[1]
    w = q = A = B = D = I(np.zeros(1))
    h = I(1.0 / n)
    h2, h3 = h.sq() * .5, h.sq() * h / 6
    ok = True
    for i in range(n):
        t, u = i / n, (i + 1) / n
        T, ti = I(t, u), I(t)
        F, Z, Ps, good = step_ranges(t, u, h, z, w, P, q, b)
        ok &= good
        Pp = Ps.pos()
        g, f2 = 1 / F, F.sq()
        W, Q = hull(w, w - h * g), hull(q, q - h * f2 * Z)
        S = 2 * (b.sq() * T.sq() + Z.sq()) - LAM * b - 2 * Pp
        cap, free = S.h <= 0, S.l > 0
        Qp = pick(Ps.l >= 0, Q, hull(Q, 0.0))                       # derivative of max(P,0): P' or 0
        Fs = (2 * Qp - 2 * (2 * b.sq() * T + 2 * Z * W) * f2 * F) / (LAM * b * F + 6 * Pp * g)
        Fs = pick(cap, 0.0, pick(free, Fs, hull(Fs, 0.0)))          # f' on the step
        f = frange(t, t, z.sq(), P.pos(), b)                        # f at the left node
        fi, f2i = 1 / f, f.sq()
        gs = -(Fs * g.sq())                                         # (1/f)'
        f2s = 2 * F * Fs                                            # (f^2)'
        Gs = f2s * Z + f2 * W                                       # (f^2 z)'
        G = f2i * z
        A = A + h * ti.sq() * f2i + h2 * (T.sq() * f2s + 2 * T * f2)
        B = B + h * z.sq() * f2i + h2 * (Z.sq() * f2s + 2 * Z * W * f2)
        D = D + h * f + h2 * Fs
        z, w = z + h * w - h2 * fi - h3 * gs, w - h * fi - h2 * gs
        P, q = P + h * q - h2 * G - h3 * Gs, q - h * G - h2 * Gs
    r = [P, b * A - HLAM * D, B / b - HLAM * D]
    return r, dict(ok=ok, d=-z, D=D, f1=LAM / (2 * (b + z.sq() / b)))


def upto(x, k):
    """Decimal string with k digits that is >= x."""
    return "%.*f" % (k, (Fr(float(x)) * 10 ** k).__ceil__() / 10 ** k)


def downto(x, k):
    """Decimal string with k digits that is <= x."""
    return "%.*f" % (k, (Fr(float(x)) * 10 ** k).__floor__() / 10 ** k)


def show(x, k):
    """Decimal enclosure, rounded outward to k digits."""
    lo, hi = Fr(float(np.min(x.l))), Fr(float(np.max(x.h)))
    a, b = (lo * 10 ** k).__floor__(), (hi * 10 ** k).__ceil__()
    return "[%.*f, %.*f]" % (k, a / 10 ** k, k, b / 10 ** k)


def localize(H, r):
    """Lemma 13. H bounds |J0inv J - 1| for the segment from the centre to the root. Returns X with
    |root - centre| <= X, or None."""
    y = np.array([float(sum((I(JINV0[i][j]) * r[j] for j in range(3)), I(0.0)).mag()[0]) for i in range(3)])
    X = np.linalg.solve(np.eye(3) - H, y) * (1 + 1e-6) + 1e-15
    good = all(up(y[i] + up(up(up(H[i, 0] * X[0]) + up(H[i, 1] * X[1])) + up(H[i, 2] * X[2]))) <= X[i] for i in range(3))
    return X if good and np.all(X > 0) and contracts(H)[0] is not None else None


def constants(H, n):
    r, i1 = flow2([I(np.array([x])) for x in CENTER], n)
    X = localize(H, r)                                       # first with H of the whole cube
    if X is None:
        return False, None
    c = np.array(CENTER)[:, None]
    J, i3 = variational(dn(c - up(X[:, None])), up(c + up(X[:, None])), 1024)
    H2 = dominated(J)                                        # then with H of the small box around the centre
    X = localize(H2, r)
    if X is None:
        return False, None
    p = [I(np.array([CENTER[j]])) + I(-X[j], X[j]) for j in range(3)]
    _, i2 = flow2(p, n)
    z0, q, b = p
    S0 = 2 * z0.sq() - LAM * b - 2 * q * z0
    e = 2 * b.sq() - z0
    t2 = ((e.sq() - rat(5, 3) * S0).sqrt() - e) * rat(6, 5)
    ok = i1["ok"] and i2["ok"] and i3["ok"]
    return ok, dict(z0=z0, P0=q * z0, b=b, d=i2["d"], D=i2["D"], f1=i2["f1"], t=t2.sqrt(), S0=S0)


# ----------------------------------------------------------------------------------------------
# tests of the arithmetic and negative controls
# ----------------------------------------------------------------------------------------------


def arithmetic_test():
    """Random test of I and of the root map against exact rationals."""
    rng = np.random.default_rng(1)
    ok = True
    for _ in range(3000):
        s = 10.0 ** rng.integers(-12, 6, 4) * rng.normal(size=4)
        x, y = I(min(s[0], s[1]), max(s[0], s[1])), I(min(s[2], s[3]), max(s[2], s[3]))
        k = [Fr(int(v), 1000) for v in rng.integers(0, 1001, 2)]
        a = Fr(float(x.l)) + k[0] * (Fr(float(x.h)) - Fr(float(x.l)))
        c = Fr(float(y.l)) + k[1] * (Fr(float(y.h)) - Fr(float(y.l)))
        tests = [(x + y, a + c), (x - y, a - c), (x * y, a * c), (x.sq(), a * a), (-x, -a)]
        if c != 0 and (y.l > 0 or y.h < 0):
            tests.append((x / y, a / c))
        for r, e in tests:
            ok &= Fr(float(r.l)) <= e <= Fr(float(r.h))
        r = I(abs(x.l)).sqrt()
        ok &= Fr(float(r.l)) ** 2 <= Fr(float(abs(x.l))) <= Fr(float(r.h)) ** 2
    m = 4000
    bl = rng.uniform(.14, 3, m); bh = bl + rng.uniform(0, .3, m) * rng.integers(0, 2, m)
    t = rng.integers(0, 64, m) / 64.0
    zl = rng.uniform(-.25, .9, m); zh = zl + rng.uniform(0, .05, m)
    Pl = rng.uniform(0, .3, m) * rng.integers(0, 2, m); Ph = Pl + rng.uniform(0, .02, m)
    e = frange(t, t + 1 / 64, I(zl, zh).sq(), I(Pl, Ph), I(bl, bh))
    for _ in range(20):
        r = rng.uniform(0, 1, (4, m)) * (rng.uniform(0, 1, (4, m)) < .7)
        s, z, P, b = t + r[0] / 64, zl + r[1] * (zh - zl), Pl + r[2] * (Ph - Pl), bl + r[3] * (bh - bl)
        f = newton(b * b * s * s + z * z, 2 / (3 * 15 ** .5) * b, P)
        ok &= bool(np.all((f >= e.l * (1 - 1e-9)) & (f <= e.h * (1 + 1e-9))))
    return ok


def main():
    t0 = time.time()
    res = {}

    def say(n, ok, s):
        res[n] = bool(ok)
        print("CLAIM %d: %s  %s  (%.1f s)" % (n, "PASS" if ok else "FAIL", s, time.time() - t0), flush=True)

    ar = arithmetic_test()
    print("arithmetic test: %s" % ("PASS" if ar else "FAIL"))
    ok, s = claim1(WITNESS)
    say(1, ok, "a priori facts. " + s)
    tree = open(os.path.join(HERE, "exclusion_tree.txt")).read().strip()
    ok, s = claim2(tree)
    say(2, ok, "every minimizer has (z0,P0/z0,b) in the cube of radius 0.005. " + s)
    lo, hi = cube_grid(10)
    J, info = variational(lo, hi, 1024)
    H = dominated(J)
    v, rho = contracts(H)
    say(3, info["ok"] and v is not None,
        "residual map injective on the cube, max (Hv)_i/v_i <= %s" % (upto(up(rho), 4) if v is not None else "none"))
    cz, cq, cb = [I(CUBE_LO[j], CUBE_HI[j]) for j in range(3)]
    S0 = 2 * cz.sq() - LAM * cb - 2 * cq * cz
    ok = info["ok"] and S0.h < 0 and info["first"] > .5 and info["amono"] > 0 and info["pmax"] < 0
    say(4, ok, "shape on the cube. S(0)<=%s, cap surely active up to t=%s, afterwards (b^2t^2+z^2)'>=%s and P'<=%s"
        % (upto(S0.h, 4), downto(info["first"], 4), downto(info["amono"], 4), upto(info["pmax"], 4)))
    ok, k = constants(H, 2048)
    ok = ok and k["d"].h[0] < .2492 and k["d"].l[0] > .13 and k["S0"].h[0] < 0
    say(5, ok, "constants. " + ("" if k is None else "d_* in %s, b_* in %s, t_* in %s, f_*(1) in %s, D in %s, z0 in %s, P0 in %s"
        % tuple(show(k[a], 6) for a in ("d", "b", "t", "f1", "D", "z0", "P0"))))
    # negative controls, each of them must be rejected
    bad = {}
    bad["flat profile as witness"] = claim1([1000] * 100)[0]
    clo, chi = [np.array([[x] for x in s]) for s in (CUBE_LO, CUBE_HI)]
    bad["cube passed off as an excluded leaf"] = bool(np.any(excluded_flow(clo, chi, 512) | excluded_apriori(clo, chi)))
    try:
        bad["truncated tree"] = bool(leaves(tree[:-1]))
    except AssertionError:
        bad["truncated tree"] = False
    J1, _ = variational(clo, chi, 256)
    bad["cube without subdivision"] = contracts(dominated(J1))[0] is not None
    for a, x in bad.items():
        print("negative control, %s: %s" % (a, "ACCEPTED (error)" if x else "rejected as it must be"))
    good = ar and all(res.values()) and not any(bad.values())
    say(6, good, "all parts together: exactly one minimizer, equal to 1 on [0,t_*] and strictly decreasing after t_*")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
