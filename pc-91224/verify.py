"""Checker for: the reference control X(x)Y(a)X(b)Y(a)X(x) is the unique global minimum-time common control.

Run: python3 -I verify.py      (needs barrier.json and certificate.json next to it, numpy and mpmath)

Claims 1 to 4 check the numerical hypotheses of the lemmas in proof.md with exact rational numbers or with intervals that
are rounded outward after every operation. The double precision part uses only + - * / and square roots (IEEE 754). Claim 5 is a set of tests, claim 6 a set of negative controls.
Notation as in proof.md: modes r=1 and 4/15, dark interval x=0.5529, M_r'=r(A0-uE)M_r, S=MM^T,
V(t)=(y^T P(t-D) y - const)/692523 with D=TH-2.392 and TH=2.3928978463.
"""
import json
import math
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path
import mpmath
import numpy as np

# ---------------------------------------------------------------------------------------------------------------
# Ball arithmetic and jets
# ---------------------------------------------------------------------------------------------------------------
EPS = 2.0**-52
TINY = 1e-300
TPAD = 4e-15        # padding of time and box radii, larger than all rounding errors of stored end points


class Ball:
    """Array of closed intervals [m-r, m+r]. Every operation is rounded outward."""
    __slots__ = ('m', 'r')
    __array_priority__ = 1000

    def __init__(s, m, r=None):
        s.m = np.asarray(m, float)
        s.r = np.zeros_like(s.m) if r is None else np.asarray(r, float)

    def __add__(a, b):
        b = ball(b)
        m = a.m + b.m
        return Ball(m, (a.r + b.r) * (1 + 4 * EPS) + EPS * np.abs(m) + TINY)
    __radd__ = __add__

    def __neg__(a):
        return Ball(-a.m, a.r)

    def __sub__(a, b):
        return a + (-ball(b))

    def __rsub__(a, b):
        return ball(b) + (-a)

    def __mul__(a, b):
        b = ball(b)
        m = a.m * b.m
        r = np.abs(a.m) * b.r + a.r * (np.abs(b.m) + b.r)
        return Ball(m, r * (1 + 8 * EPS) + EPS * np.abs(m) + TINY)
    __rmul__ = __mul__

    def mag(a):
        return (np.abs(a.m) + a.r) * (1 + 4 * EPS)

    def lo(a):
        x = a.m - a.r
        return x - 2 * EPS * np.abs(x) - EPS * a.r - TINY

    def hi(a):
        x = a.m + a.r
        return x + 2 * EPS * np.abs(x) + EPS * a.r + TINY

    def __getitem__(a, k):
        return Ball(a.m[k], a.r[k])


def ball(x):
    if isinstance(x, Ball):
        return x
    if isinstance(x, Fr):
        f = float(x)
        return Ball(f, abs(float(x - Fr(f))) * (1 + 8 * EPS) + TINY)
    return Ball(x)


# pi/2 = PIO2A + PIO2B + remainder. PIO2A has 33 bits. Checked with 50 digit intervals in trig_constants().
PIO2A = 6746518852 / 2.0**32
PIO2B = float.fromhex('0x1.0b4611a626331p-34')
SINC = [(-1.)**k / math.factorial(2 * k + 1) for k in range(1, 11)]
COSC = [(-1.)**k / math.factorial(2 * k) for k in range(1, 11)]
TRIG = 8 * EPS          # allowed error of sincos, the proved bound is 2 * EPS (section 10 of proof.md)


def sincos(x):
    """sine and cosine of doubles |x| <= 1e5 from + - * only, absolute error below 2*EPS (section 10 of proof.md)"""
    x = np.asarray(x, float)
    assert np.all(np.abs(x) <= 1e5)
    k = np.rint(x * (1 / (PIO2A + PIO2B)))
    y = (x - k * PIO2A) - k * PIO2B
    assert np.all(np.abs(y) < .7855)
    z = y * y
    s, c = SINC[-1], COSC[-1]
    for i in range(8, -1, -1):
        s = SINC[i] + z * s
        c = COSC[i] + z * c
    s, c = y * (1 + z * s), 1 + z * c
    q = k - 4 * np.floor(k / 4)
    return np.choose(q.astype(int), [s, c, -s, -c]), np.choose(q.astype(int), [c, -s, -c, s])


def trig_constants():
    """|pi/2 - PIO2A - PIO2B| < 2^-85, |PIO2B| < 2^-32, and PIO2A is a multiple of 2^-32 below 2 (interval arithmetic)"""
    iv = mpmath.iv
    iv.dps = 50
    d = iv.pi / 2 - iv.mpf(PIO2A) - iv.mpf(PIO2B)
    e = iv.mpf(2)**-85
    return bool(d.a > -e.a and d.b < e.a) and abs(PIO2B) < 2.0**-32 and (PIO2A * 2.0**32).is_integer() and 1 < PIO2A < 2


def bcos(a):
    return Ball(sincos(a.m)[1], np.minimum(a.r, 2.) * (1 + 4 * EPS) + TRIG)


def bsin(a):
    return Ball(sincos(a.m)[0], np.minimum(a.r, 2.) * (1 + 4 * EPS) + TRIG)


def bdiv_pos(a, b):
    """a / b for b > 0"""
    lo = b.lo()
    assert np.all(lo > 0)
    m = a.m / b.m
    r = (a.r + np.abs(m) * b.r) / lo
    return Ball(m, r * (1 + 16 * EPS) + 4 * EPS * np.abs(m) + TINY)


def bstack(L, axis=-1):
    L = [ball(x) for x in L]
    sh = np.broadcast_shapes(*[x.m.shape for x in L])
    return Ball(np.stack([np.broadcast_to(x.m, sh) for x in L], axis), np.stack([np.broadcast_to(x.r, sh) for x in L], axis))


def bmatmul(A, B):
    n = A.m.shape[-1]
    m = A.m @ B.m
    aa, bb = np.abs(A.m), np.abs(B.m)
    r = aa @ B.r + A.r @ (bb + B.r) + (n + 2) * EPS * (aa @ bb)
    return Ball(m, r * (1 + (2 * n + 8) * EPS) + TINY)


def bT(A):
    return Ball(np.swapaxes(A.m, -1, -2), np.swapaxes(A.r, -1, -2))


# ---- jets of order 2: value and gradient at the centre, second derivatives over the box |x_i-c_i|<=rho_i
def acc(d, k, x):
    d[k] = d[k] + x if k in d else x


class Jet:
    __slots__ = ('c', 'd', 'e', 'rho', '_v', '_g')

    def __init__(s, c, d, e, rho):
        s.c, s.d, s.e, s.rho, s._v, s._g = c, d, e, rho, None, None

    def g(s):
        """gradient over the box"""
        if s._g is None:
            rad = {}
            for (i, j), x in s.e.items():
                q = x.mag()
                rad[i] = rad.get(i, 0.) + q * s.rho[j]
                if i != j:
                    rad[j] = rad.get(j, 0.) + q * s.rho[i]
            s._g = {}
            for i in set(s.d) | set(rad):
                x = s.d.get(i, None)
                r = rad.get(i, 0.) * (1 + 32 * EPS)
                s._g[i] = Ball(0. * r, r) if x is None else Ball(x.m + 0. * r, x.r * (1 + 4 * EPS) + r)
        return s._g

    def v(s):
        """value over the box"""
        if s._v is None:
            q = 0.
            for i, x in s.d.items():
                q = q + x.mag() * s.rho[i]
            for (i, j), x in s.e.items():
                q = q + x.mag() * s.rho[i] * s.rho[j] * (.5 if i == j else 1.)
            s._v = Ball(s.c.m + 0. * q, s.c.r * (1 + 4 * EPS) + q * (1 + 64 * EPS))
        return s._v

    def __add__(a, b):
        if not isinstance(b, Jet):
            return Jet(a.c + b, a.d, a.e, a.rho)
        d, e = dict(a.d), dict(a.e)
        for i, x in b.d.items():
            acc(d, i, x)
        for i, x in b.e.items():
            acc(e, i, x)
        return Jet(a.c + b.c, d, e, a.rho)
    __radd__ = __add__

    def __neg__(a):
        return Jet(-a.c, {i: -x for i, x in a.d.items()}, {i: -x for i, x in a.e.items()}, a.rho)

    def __sub__(a, b):
        return a + (-b)

    def __rsub__(a, b):
        return (-a) + b

    def __mul__(a, b):
        if not isinstance(b, Jet):
            b = ball(b)
            return Jet(a.c * b, {i: x * b for i, x in a.d.items()}, {i: x * b for i, x in a.e.items()}, a.rho)
        d, e = {}, {}
        for i, x in a.d.items():
            acc(d, i, x * b.c)
        for i, x in b.d.items():
            acc(d, i, a.c * x)
        ag, bg = a.g(), b.g()
        if a.e:
            bv = b.v()
            for k, x in a.e.items():
                acc(e, k, x * bv)
        if b.e:
            av = a.v()
            for k, x in b.e.items():
                acc(e, k, av * x)
        for i, x in ag.items():
            for j, y in bg.items():
                acc(e, (i, j) if i <= j else (j, i), x * y * (2. if i == j else 1.))
        return Jet(a.c * b.c, d, e, a.rho)
    __rmul__ = __mul__


def jfun(a, f0, f1, f1v, f2v):
    """f(a): f0,f1 at the centre, f1v,f2v first and second derivative of f over the range of a"""
    d = {i: f1 * x for i, x in a.d.items()}
    e = {k: f1v * x for k, x in a.e.items()}
    g = a.g()
    K = sorted(g)
    for p, i in enumerate(K):
        for j in K[p:]:
            acc(e, (i, j), f2v * (g[i] * g[j]))
    return Jet(f0, d, e, a.rho)


def jcos(a):
    v = a.v()
    return jfun(a, bcos(a.c), -bsin(a.c), -bsin(v), -bcos(v))


def jsin(a):
    v = a.v()
    return jfun(a, bsin(a.c), bcos(a.c), bcos(v), -bsin(v))


def vals(x):
    return x.v() if isinstance(x, Jet) else ball(x)


# ---- problem data
RR = (Fr(1), Fr(4, 15))
XX = Fr(5529, 10000)
TH = Fr(23928978463, 10**10)
DD = TH - Fr(2392, 1000)
NORM = 692523
B1, B2 = Fr(1), Fr(17, 10)           # ends of the first two stages


def mat(u, r, h):
    if u == 0:
        return (1., h * ball(r), 0., 1.)
    a = h * ball(2 * r)
    c, s = jcos(a), jsin(a)
    return (c, s * .5, s * -2., c)


def mul(A, B):
    def dot(a, b, c, d):
        x, y = a * b if not (isinstance(a, float) and isinstance(b, float)) else ball(a * b), None
        y = c * d if not (isinstance(c, float) and isinstance(d, float)) else ball(c * d)
        return x + y if isinstance(x, Jet) else (y + x if isinstance(y, Jet) else x + y)
    return (dot(A[0], B[0], A[1], B[2]), dot(A[0], B[1], A[1], B[3]), dot(A[2], B[0], A[3], B[2]), dot(A[2], B[1], A[3], B[3]))


def cov(M):
    a, b, c, d = M
    return (a * a + b * b, a * c + b * d, c * c + d * d)


def pull(M, L):
    """M^T L M for symmetric L=(L11,L12,L22)"""
    a, b, c, d = M
    p, q, r = L
    e, f = p * a + q * c, p * b + q * d
    g, h = q * a + r * c, q * b + r * d
    return (e * a + g * c, e * b + g * d, f * b + h * d)


def knots():
    kn = [DD]
    for q in (357317, 1125364, 357317, 552900):
        for i in range(6):
            kn.append(kn[-1] + Fr(2392, 1000) * Fr(q, 2392898) / 6)
    return kn


BAR_KNOTS = knots()          # knots of P in the time t of the problem


class Barrier:
    def __init__(s, data):
        P = np.zeros((121, 7, 7))
        s.exact = data['P']
        for n, u in enumerate(data['P']):
            k = 0
            for j in range(7):
                for i in range(j + 1):
                    P[n, i, j] = P[n, j, i] = float(u[k])
                    assert int(P[n, i, j]) == u[k]
                    k += 1
        s.P = P
        s.kn = BAR_KNOTS
        s.knf = np.array([float(k) for k in s.kn])
        # largest entries of |P'| over all pieces, used for times within 1e-14 of a knot (section 10 of proof.md)
        s.slope = np.max([5 * np.abs(P[5 * h + i + 1] - P[5 * h + i]) / float(s.kn[h + 1] - s.kn[h]) for h in range(24) for i in range(5)], 0) * (1 + 1e-9)
        w = [1, 1, 0, 0, 1, 0, 0]
        s.Vend = sum(w[i] * w[j] * int(P[120, i, j]) for i in range(7) for j in range(7))

    def jets(s, tm, tr):
        """P(t)/NORM on the cells |t-tm|<=tr (cells lie inside single pieces): centre value, derivative ball"""
        k = np.clip(np.searchsorted(s.knf, tm, side='right') - 1, 0, 23)
        lo = bstack([ball(s.kn[i]) for i in range(24)])[k]
        ln = bstack([ball(s.kn[i + 1] - s.kn[i]) for i in range(24)])[k]
        x = bdiv_pos(Ball(tm) - lo, ln)
        C = s.P[np.stack([5 * k + i for i in range(6)], 0)]
        cur = [Ball(C[i]) for i in range(6)]
        X = x[:, None, None]
        Y = 1. - X
        D1 = [(cur[i + 1] - cur[i]) * 5. for i in range(5)]
        D2 = [(D1[i + 1] - D1[i]) * 4. for i in range(4)]
        D3 = [(D2[i + 1] - D2[i]) * 3. for i in range(3)]
        m3 = np.max([d.mag() for d in D3], 0)

        def cast(L):
            while len(L) > 1:
                L = [L[i] * Y + L[i + 1] * X for i in range(len(L) - 1)]
            return L[0]
        c, d, d2 = cast(cur), cast(D1), cast(D2)
        il = bdiv_pos(Ball(np.ones_like(tm)), ln)[:, None, None]
        nn = bdiv_pos(Ball(1.), Ball(float(NORM)))
        rad = Ball(np.zeros_like(m3), m3 * (il.mag() * np.asarray(tr)[:, None, None]) * 1.0001)
        c = Ball(c.m, c.r + 2e-14 * s.slope)
        c.m[:, 0, 0] -= s.Vend * 1.
        c.r[:, 0, 0] += abs(s.Vend) * 2 * EPS + np.abs(c.m[:, 0, 0]) * 2 * EPS
        return c * nn, d * il * nn, (d2 + rad) * il * il * nn


def yvec(S):
    y = [None]
    for k in range(2):
        a, b, c = S[k]
        y += [(a + c) * .5, (a - c) * .5, b]
    return y


class Sweep:
    """Kernels on cells (t, z1..zk). tm,tr: arrays (n,), zm,zr: arrays (n,k)."""

    def __init__(s, bar, tm, tr, zm, zr):
        s.bar, s.n, s.k = bar, len(tm), zm.shape[1]
        s.tm, s.tr, s.zm, s.zr = tm, tr, zm, zr
        s.rho = {0: tr[:, None]}          # variables: 0 = t, 1..3 = switches, 4 = position in a segment
        for i in range(s.k):
            s.rho[i + 1] = zr[:, i:i + 1]
        one = Ball(np.ones((s.n, 1)))
        s.t = Jet(Ball(tm[:, None]), {0: one}, {}, s.rho)
        s.z = [Jet(Ball(zm[:, i:i + 1]), {i + 1: one}, {}, s.rho) for i in range(s.k)]
        s.us = [4 if i % 2 == 0 else 0 for i in range(s.k + 1)]
        # forward matrices at the switches
        s.M = [[(ball(1.), ball(r * XX), ball(0.), ball(1.)) for r in RR]]
        ends = s.z + [s.t]
        prev = None
        s.arc = []
        for j in range(s.k + 1):
            h = ends[j] if prev is None else ends[j] - prev
            A = [mat(s.us[j], r, h) for r in RR]
            s.arc.append(A)
            s.M.append([mul(A[m], s.M[-1][m]) for m in range(2)])
            prev = ends[j]
        s.St = [cov(M) for M in s.M[-1]]
        Pc, Pd, Pe = bar.jets(tm, tr)
        s.P = [[Jet(Pc[:, i, j][:, None], {0: Pd[:, i, j][:, None]}, {(0, 0): Pe[:, i, j][:, None]}, s.rho) for j in range(7)] for i in range(7)]
        y = yvec(s.St)
        py = []
        for i in range(7):
            v = s.P[i][0]
            for j in range(1, 7):
                v = v + s.P[i][j] * y[j]
            py.append(v)
        s.py = py
        V = py[0]
        for i in range(1, 7):
            V = V + py[i] * y[i]
        s.V = V
        s.Lt = []
        for m in range(2):
            e, a, b = py[1 + 3 * m], py[2 + 3 * m], py[3 + 3 * m]
            s.Lt.append((e + a, b, e - a))
        # covectors at the switches, backwards
        s.L = [None] * (s.k + 2)
        s.L[s.k + 1] = s.Lt
        for j in range(s.k, -1, -1):
            s.L[j] = [pull(s.arc[j][m], s.L[j + 1][m]) for m in range(2)]

    def seg(s, j, a, b, N):
        """points s=a+th*(b-a), th in N cells of [0,1], inside arc j. a,b jets or Fractions. Returns S, Lam, M at s."""
        thm = (np.arange(N) + .5) / N
        rho = dict(s.rho)
        rho[4] = np.full((1, N), .5 / N * (1 + 4 * EPS) + 2 * EPS)

        def lift(q):
            if isinstance(q, Jet):
                return Jet(q.c, q.d, q.e, rho)
            return q

        def J(q):
            return q if isinstance(q, Jet) else Jet(ball(q) * Ball(np.ones((s.n, 1))), {}, {}, rho)
        a, b = lift(J(a)), lift(J(b))
        th = Jet(Ball(np.broadcast_to(thm, (s.n, N))), {4: Ball(np.ones((s.n, N)))}, {}, rho)
        x = a + (b - a) * th
        beg = lift(s.z[j - 1]) if j > 0 else None
        h0 = x if beg is None else x - beg
        h1 = lift(s.z[j] if j < s.k else s.t) - x
        out = []
        for m, r in enumerate(RR):
            M0 = tuple(lift(q) for q in s.M[j][m])
            M = mul(mat(s.us[j], r, h0), M0)
            La = pull(mat(s.us[j], r, h1), tuple(lift(q) for q in s.L[j + 1][m]))
            out.append((M, cov(M), La))
        return x, out


def chi_om(out):
    chi = om = None
    for (M, S, L), r in zip(out, RR):
        c = (L[2] * S[2] - L[0] * S[0]) * ball(2 * r * r)
        o = (L[1] * S[0] + L[2] * S[1]) * ball(-2 * r**3)
        chi = c if chi is None else chi + c
        om = o if om is None else om + o
    return chi, om


def zeta_hi(out, W):
    z = 0.
    for (M, S, L), r in zip(out, RR):
        s12 = S[1].v().mag()
        s11 = S[0].v().mag()
        r2, r3 = float(r * r) * (1 + 4 * EPS), float(r**3) * (1 + 4 * EPS)
        z = np.maximum(z, (r2 * (s12 + np.sqrt(1 + s12**2)) + W * r3 * s11) * (1 + 32 * EPS))
    return z


def zeta_lo(out, W):
    S = out[0][1]
    v = S[1].v()
    s12 = np.maximum(np.maximum(v.lo(), -v.hi()), 0)
    s11 = np.maximum(S[0].v().lo(), 0)
    return (s12 + np.sqrt(1 + s12**2) + W * s11) * (1 - 32 * EPS)


def kernel_vectors(out, w):
    """initial-frame vectors of X=Z*r^2 + w*(-E r^3): v = X.s0 (6 comps S11,S12,S22 per mode) and h = covector (g X)"""
    v, h = [], []
    for (M, S, L), r in zip(out, RR):
        a, b, c, d = [vals(q) for q in M]
        s11, s12, s22 = [vals(q) for q in S]
        l11, l12, l22 = [vals(q) for q in L]
        r2, r3 = ball(r * r), ball(r**3) * w
        # X = [[-r2,0],[-r3,r2]] acting on S : dS = X S + S X^T
        d11 = s11 * r2 * -2.
        d12 = -(s11 * r3)
        d22 = s22 * r2 * 2. - s12 * r3 * 2.
        # to the initial frame: M^{-1} dS M^{-T}, M^{-1}=[[d,-b],[-c,a]]
        e, f = d * d11 - b * d12, d * d12 - b * d22
        g, k = a * d12 - c * d11, a * d22 - c * d12
        v += [e * d - f * b, a * f - c * e, k * a - g * c]
        # covector: L X + X^T L
        q11 = l11 * r2 * -2. - l12 * r3 * 2.
        q12 = -(l22 * r3)
        q22 = l22 * r2 * 2.
        p = pull((a, b, c, d), (q11, q12, q22))
        h += [p[0], p[1] * 2., p[2]]
    return bstack(v), bstack(h)


def quad6(sw):
    """second derivative form in the initial frame: matrix QS (6x6) with V = ... + dS^T QS dS"""
    n = sw.n
    T = np.zeros((n, 6, 6))
    Tm, Tr = T.copy(), T.copy()
    for m in range(2):
        a, b, c, d = [vals(q)[:, 0] for q in sw.M[-1][m]]
        q = [a * a, a * b * 2., b * b]
        p = [c * c, c * d * 2., d * d]
        mm = [a * c, a * d + b * c, b * d]
        for j in range(3):
            for i, e in enumerate(((q[j] + p[j]) * .5, (q[j] - p[j]) * .5, mm[j])):
                Tm[:, 3 * m + i, 3 * m + j], Tr[:, 3 * m + i, 3 * m + j] = e.m, e.r
    TT = Ball(Tm, Tr)
    P6 = bstack([bstack([vals(sw.P[i][j])[:, 0] for j in range(1, 7)]) for i in range(1, 7)], -2)
    Q = bmatmul(bmatmul(bT(TT), P6), TT)
    return Q


# ---------------------------------------------------------------------------------------------------------------
# Constants of the rearrangement inequality (section 5 of proof.md)
# ---------------------------------------------------------------------------------------------------------------
SGN = [-1., 1., -1.]


def opnorm(A):
    """upper bound of the spectral norm of the symmetric matrices A (ball): (max row sum of A^8)^(1/8)"""
    sc = np.maximum(np.abs(A.m).max((-1, -2)), 1e-30)
    X = Ball(A.m / sc[:, None, None], A.r / sc[:, None, None] * (1 + 4 * EPS) + 2 * EPS)
    for _ in range(3):
        X = bmatmul(X, X)
    return np.sqrt(np.sqrt(np.sqrt(X.mag().sum(-1).max(-1) * (1 + 32 * EPS)))) * sc * (1 + 64 * EPS)


def segments(sw, k):
    """list of (arc, from z_i outward to e, stage)"""
    z, t = sw.z, sw.t
    if k == 1:
        return [(0, z[0], Fr(0), 0), (1, z[0], t, 0)]
    if k == 2:
        return [(0, z[0], Fr(0), 0), (1, z[0], B1, 0), (1, z[1], B1, 1), (2, z[1], t, 1)]
    return [(0, z[0], Fr(0), 0), (1, z[0], B1, 0), (1, z[1], B1, 1), (2, z[1], B2, 1), (2, z[2], B2, 2), (3, z[2], t, 2)]


def margin(bar, tm, tr, zm, zr, lev, N=24, NK=10, at=None):
    """Lower bound of f(b)=c*b-K*b^2/2-(1+b)*b^3*(g/3+4q) at b=lev (or b=at<=lev), and a lower bound of V_bb, on every cell.
    The constants c,K,g,q hold for all b<=lev. If at is a list, the smallest value of f over its points is returned."""
    k = zm.shape[1]
    sw = Sweep(bar, tm, tr, zm, zr)
    W = np.sqrt(2 * lev) * (1 + 1e-12)
    Wc = W[:, None]
    c = np.full(sw.n, np.inf)
    V6, H6, V0, H0, ZL = [], [], [], [], []
    for q, (j, a, b, st) in enumerate(segments(sw, k)):
        x, out = sw.seg(j, a, b, N)
        chi, om = chi_om(out)
        zt = zeta_hi(out, Wc)
        h = (chi.v() * SGN[st]).lo()
        o = om.v().lo()
        # w is monotone away from z: w(s) * int_z^s 2 zeta <= lev
        ln = (b - a if isinstance(b, Jet) else a * -1. + b) if q % 2 else (a - b)
        ln = np.maximum(ln.v().lo(), 0.)
        zl = zeta_lo(out, 0.)
        cum = (np.cumsum(zl, 1) - zl) * (2. / N) * ln * (1 - 1e-9)
        wt = np.minimum(Wc, lev[:, None] / np.maximum(cum, 1e-12) * (1 + 1e-12))
        h = h - wt * np.maximum(-o, 0.) * (1 + 1e-12)
        num = np.cumsum(h - 1e-9 * np.abs(h), 1)
        den = np.cumsum(2 * zt, 1) * (1 + 1e-9)
        ratio = (num / den).min(1)
        c = np.minimum(c, np.where(ratio > 0, ratio * (1 - 1e-9), -np.inf))      # den is an upper bound, so only c > 0 is certified
        x, out = sw.seg(j, a, b, NK)
        zl = zeta_lo(out, Wc)
        v0, h0 = kernel_vectors(out, 0.)
        v1, h1 = kernel_vectors(out, Ball(SGN[st] * W[:, None]))
        back = q % 2 == 0           # outward from z towards smaller times
        idx = np.arange(NK)[::-1] if back else np.arange(NK)
        for lst, e in ((V0, v0), (H0, h0), (V6, v1), (H6, h1), (ZL, zl)):
            lst.append(e[:, idx])
    # segments are in time order: [0,z1],[z1,b1],[b1,z2],...

    def cat(L):
        return Ball(np.concatenate([q.m for q in L], 1), np.concatenate([q.r for q in L], 1))
    ZL = np.concatenate(ZL, 1)
    Q = quad6(sw)
    n = ZL.shape[1]
    mask = np.tril(np.ones((n, n)))     # row = later time s, column = earlier or equal cell s'
    K = np.zeros(sw.n)
    vs = [cat(V0), cat(V6)]
    hs = [cat(H0), cat(H6)]
    for a in range(2):
        A = bmatmul(vs[a], Q) * 2.
        A = A + hs[a]
        for b in range(2):
            kk = bmatmul(A, bT(vs[b])).mag() * mask
            K = np.maximum(K, (kk / (4 * ZL[:, :, None] * ZL[:, None, :])).max((1, 2)) * (1 + 1e-12))
    # multipliers of the determinant identities, any numbers are allowed
    iw = np.array([1, 2**-.5, 1, 1, 2**-.5, 1])
    IW = Ball(iw, 2 * EPS * iw)
    QW = Q * IW[:, None] * IW[None, :]
    J = np.zeros((2, 6, 6))
    for m in range(2):
        J[m, 3 * m, 3 * m + 2] = J[m, 3 * m + 2, 3 * m] = .5
        J[m, 3 * m + 1, 3 * m + 1] = -.5
    lam = -np.stack([(QW.m * J[m]).sum((1, 2)) / (J[m]**2).sum() for m in range(2)], 1)
    QH = QW + Ball(lam[:, 0, None, None]) * J[0] + Ball(lam[:, 1, None, None]) * J[1]
    q = opnorm(QH)
    g2 = 0.
    for m in range(2):
        p = pull(tuple(sw.M[0][m]), tuple(vals(u)[:, 0] for u in sw.L[0][m]))
        a, b, d = p[0] + lam[:, m], p[1], p[2] + lam[:, m]
        g2 = g2 + a.mag()**2 + 2 * b.mag()**2 + d.mag()**2
    g = np.sqrt(g2) * (1 + 1e-12)
    f = np.full(sw.n, np.inf)
    for b in ([lev] if at is None else at if isinstance(at, list) else [at]):
        e = c * b - (K * b * b / 2 + (1 + b) * b * b * b * (g / 3 + 4 * q)) * (1 + 1e-12)
        f = np.minimum(f, e - 1e-12 * np.abs(c * b) - 1e-12)
    return f, sw.V.v().lo()[:, 0]


def split(cells, bad):
    """bisect the bad cells along their longest side"""
    lo, hi = cells[0][bad], cells[1][bad]
    j = (hi - lo).argmax(1)
    r = np.arange(len(lo))
    mid = (lo[r, j] + hi[r, j]) / 2
    h2, l2 = hi.copy(), lo.copy()
    h2[r, j] = mid
    l2[r, j] = mid
    return np.concatenate([lo, l2]), np.concatenate([h2, hi])


def mr(lo, hi):
    """centres and radii, rounded outward"""
    m = (lo + hi) / 2
    return m, np.maximum(hi - m, m - lo) * (1 + 4 * EPS) + TPAD


def prove_level(bar, lo, hi, lev, B, maxit=14, chunk=400, cap=60000, low=None):
    """cells (t,z..) as boxes: proves f(lev)>0 and f(lev)+V_bb>0, where V_bb>=-B is known. With low (a number below lev)
    the same is proved for f(low), with the same constants and in the same cell, so for every b in [low,lev] (f is concave)."""
    tot = 0
    for it in range(maxit):
        ok = np.zeros(len(lo), bool)
        for i in range(0, len(lo), chunk):
            m, r = mr(lo[i:i + chunk], hi[i:i + chunk])
            f, v = margin(bar, m[:, 0], r[:, 0], m[:, 1:], r[:, 1:], lev[i:i + chunk], at=None if low is None else [low, lev[i:i + chunk]])
            ok[i:i + chunk] = (f > 0) & (f + np.maximum(v, -B[i:i + chunk]) > 1e-12)
        tot += len(lo)
        if ok.all():
            return True, tot
        bad = np.where(~ok)[0]
        if tot > cap:
            break
        lo, hi = split((lo, hi), bad)
        lev, B = np.concatenate([lev[bad], lev[bad]]), np.concatenate([B[bad], B[bad]])
    return False, tot


def prove_out(bar, t, lo, hi, maxit=18, chunk=4000, cap=400000):
    """boxes in z at the times t: proves V_bb>0"""
    tot = 0
    for it in range(maxit):
        ok = np.zeros(len(lo), bool)
        for i in range(0, len(lo), chunk):
            m, r = mr(lo[i:i + chunk], hi[i:i + chunk])
            ok[i:i + chunk] = Sweep(bar, t[i:i + chunk], np.full(len(m), TPAD), m, r).V.v().lo()[:, 0] > 0
        tot += len(lo)
        if ok.all():
            return True, tot
        bad = np.where(~ok)[0]
        if tot > cap:
            break
        lo, hi = split((lo, hi), bad)
        t = np.concatenate([t[bad], t[bad]])
    return False, tot


def slabs(lo, hi, l2, h2):
    """boxes covering [lo,hi] minus [l2,h2]"""
    out = []
    lo, hi = np.array(lo, float), np.array(hi, float)
    for i in range(len(lo)):
        if l2[i] > lo[i]:
            h = hi.copy()
            h[i] = l2[i]
            out.append((lo.copy(), h))
            lo[i] = l2[i]
        if h2[i] < hi[i]:
            q = lo.copy()
            q[i] = h2[i]
            out.append((q, hi.copy()))
            hi[i] = h2[i]
    return out


def initial(lo, hi, h):
    """cut the box [lo,hi] into cells of side at most h"""
    lo, hi = np.asarray(lo, float), np.asarray(hi, float)
    n = np.maximum(1, np.ceil((hi - lo) / h - 1e-9)).astype(int)
    ax = [np.linspace(lo[i], hi[i], n[i] + 1) for i in range(len(lo))]
    for i, a in enumerate(ax):
        a[0], a[-1] = lo[i], hi[i]
    A = np.stack([q.ravel() for q in np.meshgrid(*[a[:-1] for a in ax], indexing='ij')], 1)
    B = np.stack([q.ravel() for q in np.meshgrid(*[a[1:] for a in ax], indexing='ij')], 1)
    return A, B


# ---------------------------------------------------------------------------------------------------------------
# Claim 1: the barrier certificate in exact integers
# ---------------------------------------------------------------------------------------------------------------
def sym(u):
    M = [[0] * 7 for _ in range(7)]
    k = 0
    for j in range(7):
        for i in range(j + 1):
            M[i][j] = M[j][i] = int(u[k])
            k += 1
    return M


def posdef(A):
    """Exact Gauss elimination in rationals: all pivots positive."""
    A = [[Fr(x) for x in row] for row in A]
    for k in range(7):
        if A[k][k] <= 0:
            return False
        for i in range(k + 1, 7):
            f = A[i][k] / A[k][k]
            if f:
                for j in range(k, 7):
                    A[i][j] -= f * A[k][j]
    return True


def ydot(u):
    """matrix G with y' = G y, y=(1,E1,A1,B1,E2,A2,B2), derived from S11'=2rS12, S12'=r(S22-uS11), S22'=-2ruS12"""
    G = [[Fr(0)] * 7 for _ in range(7)]
    for m, r in enumerate(RR):
        e, a, b = 1 + 3 * m, 2 + 3 * m, 3 + 3 * m
        # S11=E+A, S22=E-A, S12=B
        G[e][b] = r * (1 - u)
        G[a][b] = r * (1 + u)
        G[b][e] = r * (1 - u)
        G[b][a] = -r * (1 + u)
    return G


def check_barrier(data):
    P = [sym(u) for u in data['P']]
    mult = data['multipliers']
    if len(P) != 121 or len(mult) != 288:
        return False, 0, 0
    y0 = [Fr(1)]
    for r in RR:
        s12 = r * XX
        s11 = 1 + s12**2
        y0 += [(s11 + 1) / 2, (s11 - 1) / 2, s12]
    w = [1, 1, 0, 0, 1, 0, 0]
    gap = sum(y0[i] * y0[j] * P[0][i][j] for i in range(7) for j in range(7)) - sum(w[i] * w[j] * P[120][i][j] for i in range(7) for j in range(7))
    n = 0
    for iu, u in enumerate((0, 4)):
        G = ydot(u)
        for h in range(24):
            ln = Fr(2392, 1000) * Fr((357317, 1125364, 357317, 552900)[h // 6], 2392898) / 6
            C = P[5 * h:5 * h + 6]
            for i in range(6):
                c, d = mult[(iu * 24 + h) * 6 + i]
                A = [[Fr(0)] * 7 for _ in range(7)]
                for j in range(7):
                    for k in range(7):
                        q = Fr(0)
                        if i < 5:
                            q += (5 - i) * (C[i + 1][j][k] - C[i][j][k])
                        if i > 0:
                            q += i * (C[i][j][k] - C[i - 1][j][k])
                        q /= ln
                        for s in range(7):
                            if G[s][j]:
                                q += G[s][j] * C[i][s][k]
                            if G[s][k]:
                                q += C[i][j][s] * G[s][k]
                        A[j][k] = q
                for z, (l1, l2) in enumerate(((-c - d, 0), (c, 1), (-c, 2), (-c, 3), (d, 4), (-d, 5), (-d, 6))):
                    A[l2][l2] += l1
                n += posdef(A)
    return n == 288 and gap > 0, n, gap


# ---------------------------------------------------------------------------------------------------------------
# Claim 2: the sweep in time
# ---------------------------------------------------------------------------------------------------------------
def structure(S):
    """the logic that glues the time cells (section 6 of proof.md). Only comparisons of stored numbers."""
    C, G = S['cells'], S['groups']
    D0, e = float(DD), 2e-15
    ok = C[0]['k'] == 1 and C[0]['a'] == D0 and C[0]['lo'][0] <= 0 and C[-1]['b'] == S['TE'] and C[-1]['k'] == 3
    kn = [float(k) for k in BAR_KNOTS]
    for i, c in enumerate(C):
        k, g = c['k'], G[c['g']]
        ok &= len(c['lo']) == len(c['hi']) == len(c['core_lo']) == len(c['core_hi']) == k and 0 < c['a'] < c['b']
        ok &= not any(c['a'] + 3e-15 < q < c['b'] - 3e-15 for q in kn)        # one polynomial piece per cell
        ok &= g['k'] == k and D0 <= g['t'] <= c['a'] and g['b'] >= 0
        ok &= all(x <= y for x, y in zip(c['core_lo'], c['core_hi']))
        if i + 1 == len(C):
            break
        d = C[i + 1]
        ok &= d['a'] == c['b']
        tau = d['b'] - d['a']
        if d['k'] == k:
            ok &= d['lev'] <= c['lev']
            ok &= all(x <= y for x, y in zip(d['lo'], c['core_lo'])) and all(x >= y for x, y in zip(d['hi'][:-1], c['core_hi'][:-1]))
            ok &= d['hi'][-1] >= min(c['core_hi'][-1] + tau, d['b']) - e
        else:
            q = S['changes'][k - 1]
            ok &= d['k'] == k + 1 and q['t'] == c['b'] and q['k'] == k and c['core_hi'][-1] < float((B1, B2)[k - 1]) - 1e-3 and c['b'] > float((B1, B2)[k - 1])
            ok &= all(x <= y for x, y in zip(d['lo'][:k - 1], c['core_lo'][:k - 1])) and d['lo'][k - 1] <= c['core_lo'][k - 1] - q['shift']
            ok &= all(x >= y for x, y in zip(d['hi'][:k], c['core_hi'])) and d['lo'][k] <= c['b'] - q['shift'] and d['hi'][k] >= d['b'] - e
    ok &= C[0]['hi'][0] >= C[0]['b'] - e
    return bool(ok)


def check_groups(bar, S):
    ok, tot = True, 0
    for j, g in enumerate(S['groups']):
        mine = [c for c in S['cells'] if c['g'] == j]
        if not mine:
            continue
        lo = np.minimum(np.min([c['lo'] for c in mine], 0), g['t'])
        hi = np.minimum(np.max([c['hi'] for c in mine], 0), g['t'])
        A, H = initial(lo, hi, .002)
        good = False
        for it in range(16):
            m, r = mr(A, H)
            v = Sweep(bar, np.full(len(m), g['t']), np.full(len(m), TPAD), m, r).V.v().lo()[:, 0]
            tot += len(m)
            bad = np.where(v < -g['b'])[0]
            if len(bad) == 0:
                good = True
                break
            A, H = split((A, H), bad)
        ok &= good
    return ok, tot


def check_level_cells(bar, S, idx=None, maxit=14):
    """all time cells with the same number of stages are treated in one batch"""
    ok, tot = True, 0
    for k in (1, 2, 3):
        L = []
        for i, c in enumerate(S['cells']):
            if c['k'] == k and (idx is None or i in idx):
                A, H = initial([c['a']] + c['lo'], [c['b']] + c['hi'], .004)
                L.append((A, H, np.full(len(A), c['lev']), np.full(len(A), S['groups'][c['g']]['b'])))
        if L:
            q, n = prove_level(bar, *[np.concatenate(x) for x in zip(*L)], maxit=maxit)
            ok &= q
            tot += n
    return ok, tot


def check_slabs(bar, S, idx=None):
    ok, tot = True, 0
    for k in (1, 2, 3):
        L = []
        for i, c in enumerate(S['cells']):
            if c['k'] == k and (idx is None or i in idx):
                for a, b in slabs(c['lo'], c['hi'], c['core_lo'], c['core_hi']):
                    A, H = initial(a, b, .002)
                    L.append((np.full(len(A), c['b']), A, H))
        if L:
            q, n = prove_out(bar, *[np.concatenate(x) for x in zip(*L)])
            ok &= q
            tot += n
    return ok, tot


def level_point(bar, c, low, b):
    """f(x) > -V_bb for all x in [low, lev] at the single time c['b'] on the core box"""
    A, H = initial([c['b']] + c['core_lo'], [c['b']] + c['core_hi'], .002)
    return prove_level(bar, A, H, np.full(len(A), c['lev']), np.full(len(A), b), low=low)


def const(x, sw):
    return Jet(Ball(x[:, None]), {}, {}, sw.rho)


def change_bound(bar, c, q, L, Ln):
    """Section 7 of proof.md. Bounds of the shift m/4 and of the new beta when the number of stages grows from k to k+1."""
    k, t, Bs = q['k'], q['t'], (B1, B2)[q['k'] - 1]
    A, H = initial(c['core_lo'], c['core_hi'], .0005)
    m, r = mr(A, H)
    n, j, N = len(m), k - 1, 60
    T, TR = np.full(n, t), np.full(n, TPAD)
    sw = Sweep(bar, T, TR, m, r)
    x, out = sw.seg(k, sw.z[j], Bs, N)
    ln = (float(Bs) - H[:, j])[:, None] * (1 - 1e-12)
    I = (2 * zeta_lo(out, 0.) * ln / N).sum(1) * (1 - 1e-9)
    mass = (q['beta0'] / I).max() * (1 + 1e-9)
    d = mass / 4
    W, Wn = np.sqrt(2 * L), np.sqrt(2 * Ln) * (1 + 1e-12)
    m2, r2 = mr(np.column_stack([A[:, :j], A[:, j] - d * 1.01]), H)
    sw = Sweep(bar, T, TR, m2, r2)
    a0, a1 = m2[:, j] - r2[:, j] - 1e-12, m2[:, j] + r2[:, j] + 1e-12
    up, dn = [], []
    for arc in (k - 1, k):
        x, out = sw.seg(arc, const(a0, sw), const(a1, sw), 2)
        up.append(zeta_hi(out, Wn).max(1))
        dn.append(zeta_lo(out, W).min(1))
    rho = max(1., float(Wn / W) * (1 + 1e-9), (np.max(up, 0) / np.min(dn, 0)).max())
    x, out = sw.seg(k, const(a1, sw), Bs, 200)
    rho = max(rho, (zeta_hi(out, Wn) / zeta_lo(out, W)).max()) * (1 + 1e-9)
    s2 = Sweep(bar, T, TR, np.column_stack([m2, T - d / 2]), np.column_stack([r2, np.full(n, d / 2 * 1.02)]))
    zm = 0.
    for arc, a in ((k, float(Bs)), (k + 1, t - d * 1.01)):
        x, out = s2.seg(arc, const(np.full(n, a), s2), const(T, s2), 20)
        zm = max(zm, zeta_hi(out, Wn).max())
    return d, (rho * q['beta0'] + mass * (t - float(Bs)) * 2 * zm) * (1 + 1e-9)


def claim2(bar, S, log):
    C, G = S['cells'], S['groups']
    ok = structure(S) and trig_constants()
    log('  constants of the sine routine, gluing conditions of the %d time cells: %s' % (len(C), ok))
    # start: beta at t=D is at most 2*zeta_max*(4D)*D
    z0 = Sweep(bar, np.array([float(DD) / 2]), np.array([float(DD) / 2 + TPAD]), np.array([[float(DD) / 2]]), np.array([[float(DD) / 2 + TPAD]]))
    b0 = 0.
    for arc in (0, 1):
        x, out = z0.seg(arc, const(np.zeros(1), z0), const(np.array([float(DD)]), z0), 4)
        b0 = max(b0, 8 * float(DD)**2 * zeta_hi(out, 1.).max() * (1 + 1e-9))
    q = b0 < 2.1e-5 * (1 - 1e-9) and 2.1e-5 * (1 + 1e-9) < C[0]['lev']
    ok &= q
    log('  start: beta at t=D is below 2.1e-05: %s' % q)
    q, n = check_groups(bar, S)
    ok &= q
    log('  lower bounds of V on %d reference times (%d cells): %s' % (len(G), n, q))
    q, n = check_level_cells(bar, S)
    ok &= q
    log('  beta never reaches the level (%d cells): %s' % (n, q))
    q, n = check_slabs(bar, S)
    ok &= q
    log('  switch times stay in the boxes (%d cells): %s' % (n, q))
    for c, d in zip(C[:-1], C[1:]):
        b = G[c['g']]['b']
        if d['k'] != c['k']:
            e = S['changes'][c['k'] - 1]
            q1, n = level_point(bar, c, e['beta0'] * (1 - 1e-9), b)
            sh, bn = change_bound(bar, c, e, c['lev'], d['lev'])
            q = q1 and sh <= e['shift'] and bn < d['lev']
            ok &= q
            log('  change from %d to %d stages at t=%.4f: beta0 %.4f, shift <= %.6f, new beta <= %.6f < %.4f: %s' % (c['k'], c['k'] + 1, c['b'], e['beta0'], up(sh, 6), up(bn, 6), d['lev'], q))
        elif d['lev'] < c['lev']:
            q, n = level_point(bar, c, d['lev'] * (1 - 1e-9), b)
            ok &= q
            log('  level lowered to %.4f at t=%.4f: %s' % (d['lev'], c['b'], q))
    c = C[-1]
    q, n = level_point(bar, c, S['beta_end'] * (1 - 1e-9), G[c['g']]['b'])
    ok &= q
    log('  at t=%.1f beta < %.5f and z in %s: %s' % (c['b'], S['beta_end'], ' x '.join('[%.5f, %.5f]' % (dn(a, 5), up(b, 5)) for a, b in zip(c['core_lo'], c['core_hi'])), q))
    return bool(ok)


def up(x, d):
    return math.ceil(x * 10**d + 1e-9) / 10**d


def dn(x, d):
    return math.floor(x * 10**d - 1e-9) / 10**d


# ---------------------------------------------------------------------------------------------------------------
# Claim 3: three zeros of the switching function and no fourth
# ---------------------------------------------------------------------------------------------------------------
def gvec(p, q):
    return [p * p - q * q, p * q * 2.]


def three_zeros(bar, lo, hi, beta, delta=.04, parts=4):
    """phi(t) = det[g(e1),g(e2),g(e3),g(t)] with |e_i-z_i| <= omega. Returns the lower bounds of sign*phi and sign*phi'."""
    om = math.sqrt(beta / 4) * (1 + 1e-9)
    A, H = initial(lo, hi, (np.array(hi) - np.array(lo)).max() / parts * (1 + 1e-9))
    I = np.array([(i, a, b, c) for i in range(len(A)) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)])
    n = len(I)
    m, r = mr(A[I[:, 0]], H[I[:, 0]])
    sw = Sweep(bar, np.full(n, float(TH)), np.full(n, TPAD), m, r)
    one = Ball(np.ones((n, 1)))
    ke = (beta / 2 + beta * beta / 4) * (1 + 1e-9)       # |kappa - 1| <= e^(beta/2) - 1 <= beta/2 + beta^2/4
    D, O = Ball(1., ke), Ball(0., ke)
    gz = []
    for i in range(3):
        sg = I[:, i + 1].astype(float)
        sw.rho[5 + i] = np.full((n, 1), om / 2 * (1 + 1e-12) + 1e-15)
        off = Jet(Ball((sg * om / 2)[:, None]), {5 + i: one}, {}, sw.rho)
        rows = []
        for u in (0, 4):
            Ms = [mul(mat(u, rr, off), sw.M[i + 1][q]) for q, rr in enumerate(RR)]
            rows.append([(M[0] * D + M[1] * O, M[0] * O + M[1] * D) for M in Ms])
        four = np.where(sg < 0, sw.us[i] == 4, sw.us[i] == 0)[:, None] * 1.
        g = []
        for q in range(2):
            p = [rows[1][q][e] * Ball(four) + rows[0][q][e] * Ball(1 - four) for e in range(2)]
            g += gvec(*p)
        gz.append(g)
    a, b, c = gz

    def m2(x, y, i, j):
        return x[i] * y[j] - x[j] * y[i]
    Nn = []
    for i in range(4):
        i0, i1, i2 = [q for q in range(4) if q != i]
        d = a[i0] * m2(b, c, i1, i2) - a[i1] * m2(b, c, i0, i2) + a[i2] * m2(b, c, i0, i1)
        Nn.append(d if i % 2 == 0 else -d)
    W = math.sqrt(2 * beta) * (1 + 1e-9)
    z, res = sw.z, []
    segs = [(0, Fr(0), z[0] - delta, 0, 1, 40), (0, z[0] - delta, z[0], 1, -1, 3), (1, z[0], z[0] + delta, 1, -1, 3), (1, z[0] + delta, z[1] - delta, 0, -1, 80),
            (1, z[1] - delta, z[1], 1, 1, 3), (2, z[1], z[1] + delta, 1, 1, 3), (2, z[1] + delta, z[2] - delta, 0, 1, 40), (2, z[2] - delta, z[2], 1, -1, 3),
            (3, z[2], z[2] + delta, 1, -1, 3), (3, z[2] + delta, sw.t, 0, -1, 50)]
    for arc, p, q, der, sg, N in segs:
        x, out = sw.seg(arc, p, q, N)
        NJ = [Jet(e.c, e.d, e.e, x.rho) for e in Nn]
        gg = []
        for (M, _, _), rr in zip(out, RR):
            p0, q0 = M[0] * D + M[1] * O, M[0] * O + M[1] * D
            if not der:
                gg += gvec(p0, q0)
            else:
                U = Ball(0., W * float(rr) * (1 + 1e-12))
                s0, s1 = M[2] + M[0] * U, M[3] + M[1] * U
                p1, q1 = s0 * D + s1 * O, s0 * O + s1 * D
                k2 = ball(2 * rr)
                gg += [(p0 * p1 - q0 * q1) * k2, (p0 * q1 + q0 * p1) * k2]
        f = NJ[0] * gg[0] + NJ[1] * gg[1] + NJ[2] * gg[2] + NJ[3] * gg[3]
        res.append((der, float((f.v() * float(sg)).lo().min())))
    return om, n, res


def claim3(bar, S, log):
    c = S['cells'][-1]
    om, n, res = three_zeros(bar, c['core_lo'], c['core_hi'], S['beta_end'])
    gap = all(c['core_hi'][i] + om < e and c['core_lo'][i] - om > b for i, (b, e) in enumerate(((0, 1.), (1., 1.7), (1.7, c['b']))))
    p = min(v for d, v in res if d == 0)
    q = min(v for d, v in res if d == 1)
    ok = p > 0.003 * (1 + 1e-9) and q > 0.4 * (1 + 1e-9) and om < .04 * (1 - 1e-9) and gap      # slack for the decimals
    log('  %d cells, omega <= %.5f, |phi| > 0.003 off the switches, |phi\'| > 0.4 near them (found %.4f, %.3f): %s' % (n, up(om, 5), dn(p, 4), dn(q, 3), ok))
    return bool(ok)


# ---------------------------------------------------------------------------------------------------------------
# Claim 4: one solution with three switches, and it is the reference
# ---------------------------------------------------------------------------------------------------------------
def jacobian_test(bar, lo, hi):
    """interval Jacobian of ((S11-S22)/2, S12) for both modes in (z1,z2,z3,T): bound of |1-CJ| in the row sum norm"""
    m, r = mr(np.append(lo, 2.392)[None], np.append(hi, float(TH))[None])
    sw = Sweep(bar, m[:, 3], r[:, 3], m[:, :3], r[:, :3])
    J, Jr = np.zeros((4, 4)), np.zeros((4, 4))
    for q in range(2):
        s = sw.St[q]
        for i, f in enumerate(((s[0] - s[2]) * .5, s[1])):
            g = f.g()
            for j in range(4):
                J[2 * q + i, j], Jr[2 * q + i, j] = g[(j + 1) % 4].m[0, 0], g[(j + 1) % 4].r[0, 0]
    E = bmatmul(Ball(np.linalg.inv(J)), Ball(J, Jr))
    return float(((np.abs(E.m - np.eye(4)) * (1 + 4 * EPS) + E.r).sum(1)).max() * (1 + 32 * EPS))


def reference():
    """Krawczyk test for the two palindrome equations m12+m21=0. Returns interval enclosures of a, b, T*."""
    iv, mp = mpmath.iv, mpmath.mp
    iv.dps = mp.dps = 50

    def f(a, b, ctx, der=False):
        out, dd = [], []
        for r in RR:
            q = ctx.mpf(r.numerator) / r.denominator
            X = ctx.matrix([[1, q * ctx.mpf(5529) / 10000], [0, 1]])

            def Y(t):
                c, s = ctx.cos(2 * q * t), ctx.sin(2 * q * t)
                return ctx.matrix([[c, s / 2], [-2 * s, c]])
            Zb = ctx.matrix([[1, q * b], [0, 1]])
            GY, GX = ctx.matrix([[0, q], [-4 * q, 0]]), ctx.matrix([[0, q], [0, 0]])
            L, Rr = X * Y(a), Y(a) * X
            M = L * Zb * Rr
            out.append(M[0, 1] + M[1, 0])
            if der:
                Da = X * GY * Y(a) * Zb * Rr + L * Zb * GY * Rr
                Db = L * GX * Rr
                dd.append([Da[0, 1] + Da[1, 0], Db[0, 1] + Db[1, 0]])
        return (out, dd) if der else out
    c = mp.findroot(lambda a, b: f(a, b, mp), (mp.mpf('.357316692864'), mp.mpf('1.125364460527')))
    rad = mp.mpf(10)**-25
    box = [iv.mpf([c[i] - rad, c[i] + rad]) for i in range(2)]
    pt = [iv.mpf(c[i]) for i in range(2)]
    F0 = f(pt[0], pt[1], iv)
    _, J = f(box[0], box[1], iv, True)
    Jm = mp.matrix([[mp.mpf(J[i][j].mid) for j in range(2)] for i in range(2)])
    Ci = Jm**-1
    ok = True
    for i in range(2):
        k = pt[i] - sum(iv.mpf(Ci[i, j]) * F0[j] for j in range(2))
        for j in range(2):
            e = (1 if i == j else 0) - sum(iv.mpf(Ci[i, l]) * J[l][j] for l in range(2))
            k += e * (box[j] - pt[j])
        ok &= bool(k.a > box[i].a and k.b < box[i].b)
    a, b = box
    for v, w in ((a, '0.357316692864'), (b, '1.125364460527')):
        d = v - iv.mpf(w)
        ok &= bool(d.a > -iv.mpf('1e-11').a and d.b < iv.mpf('1e-11').a)
    return ok, a, b, 2 * a + b + iv.mpf(5529) / 10000


def claim4(bar, S, log):
    c, X = S['cells'][-1], S['final_box']
    ok, tot = True, 0
    for a, b in slabs(c['core_lo'], c['core_hi'], X[0], X[1]):
        A, H = initial(a, b, .001)
        q, n = prove_out(bar, np.full(len(A), 2.392), A, H)
        ok &= q
        tot += n
    log('  V(2.392) > 0 outside the final box %s (%d cells): %s' % (' x '.join('[%.5f, %.5f]' % (dn(u, 5), up(v, 5)) for u, v in zip(*X)), tot, ok))
    e = jacobian_test(bar, X[0], X[1])
    q = e < .5 and up(e, 3) <= .5
    ok &= q
    log('  preconditioned interval Jacobian |1-CJ| <= %.3f < 0.5: %s' % (up(e, 3), q))
    k, a, b, T = reference()
    iv = mpmath.iv
    q = k and all(lo < v.a and v.b < hi for v, lo, hi in zip((a, a + b, 2 * a + b), X[0], X[1])) and T.a > iv.mpf(2392) / 1000 and T.b < iv.mpf(TH.numerator) / TH.denominator
    q = bool(q) and bool(T.a > iv.mpf('2.39289784625628').b and T.b < iv.mpf('2.39289784625629').a)
    ok &= q
    log('  reference solution exists in the box and within 1e-11 of the values of the question, T* in [2.39289784625628, 2.39289784625629]: %s' % q)
    return bool(ok)


# ---------------------------------------------------------------------------------------------------------------
# Claim 5: tests of the arithmetic and of the inequality with separate code
# ---------------------------------------------------------------------------------------------------------------
def arithmetic_test(rng, n=400):
    mp = mpmath.mp
    mp.dps = 50
    ok = True

    def inside(B, vals):
        return all(abs(mp.mpf(float(m)) - v) <= mp.mpf(float(r)) for m, r, v in zip(np.ravel(B.m), np.ravel(B.r), vals))

    def pick(B):
        th = rng.choice([-1., 1., 0., .5], B.m.shape)
        return [mp.mpf(float(m)) + mp.mpf(float(t)) * mp.mpf(float(r)) for m, r, t in zip(B.m, B.r, th)]
    for sc in (1e-9, 1e-3, 1., 1e5):
        A = Ball(rng.normal(size=n) * sc, np.abs(rng.normal(size=n)) * sc * 10.**rng.integers(-16, 0, n))
        B = Ball(rng.normal(size=n), np.abs(rng.normal(size=n)) * 10.**rng.integers(-16, 0, n))
        a, b = pick(A), pick(B)
        ok &= inside(A + B, [x + y for x, y in zip(a, b)]) and inside(A - B, [x - y for x, y in zip(a, b)]) and inside(A * B, [x * y for x, y in zip(a, b)])
        P = Ball(np.abs(B.m) + B.r * 1.5 + 1e-3, B.r)
        p = pick(P)
        ok &= inside(bdiv_pos(A, P), [x / y for x, y in zip(a, p)])
        ok &= all(mp.mpf(float(l)) <= x <= mp.mpf(float(h)) and abs(x) <= mp.mpf(float(g)) for l, h, g, x in zip(A.lo(), A.hi(), A.mag(), a))
    worst = 0
    for sc in (1e-12, 1e-3, 1., 12., 1e3):
        A = Ball(rng.normal(size=n) * sc, np.abs(rng.normal(size=n)) * 10.**rng.integers(-17, 1, n))
        a = pick(A)
        ok &= inside(bcos(A), [mp.cos(x) for x in a]) and inside(bsin(A), [mp.sin(x) for x in a])
        S, C = sincos(A.m)
        worst = max([worst] + [max(abs(mp.sin(mp.mpf(float(x))) - mp.mpf(float(u))), abs(mp.cos(mp.mpf(float(x))) - mp.mpf(float(v)))) for x, u, v in zip(A.m, S, C)])
    A = Ball(rng.normal(size=(20, 6, 6)), np.abs(rng.normal(size=(20, 6, 6))) * 1e-9)
    B = Ball(rng.normal(size=(20, 6, 6)), np.abs(rng.normal(size=(20, 6, 6))) * 1e-9)
    Cc = bmatmul(A, B)
    for t in range(20):
        M = mp.matrix((A.m[t] + A.r[t]).tolist()) * mp.matrix((B.m[t] - B.r[t]).tolist())
        ok &= all(abs(M[i, j] - mp.mpf(float(Cc.m[t, i, j]))) <= Cc.r[t, i, j] * (1 + 1e-6) for i in range(6) for j in range(6))
        s = A.m[t] + A.m[t].T
        ok &= bool(opnorm(Ball(s[None]))[0] >= np.abs(np.linalg.eigvalsh(s)).max())
    return bool(ok and worst < 2 * EPS), float(worst / EPS)


def random_controls(bar, S, rng, n=300):
    """Test of Lemma 7. For a random time cell: draw switches z in the small box, perturb the bang-bang control on 240 or more
    steps with equal mass on every stage, integrate both controls with separate code (Vof, step), compute beta, and compare
    V(u) - V(bang-bang) with the lower bound f(beta) of the checker at the point (t, z). Skipped: draws with u outside [0,4]
    or beta outside [1e-7, level). Returns the number used, the smallest (gain - f)/f and the largest gain."""
    P = [np.array(sym(u), float) for u in bar.exact]
    kn = [float(k) for k in bar.kn]

    def Vof(M, t):
        k = min(max(sum(t >= q for q in kn) - 1, 0), 23)
        x = (t - kn[k]) / (kn[k + 1] - kn[k])
        Q = sum(math.comb(5, i) * x**i * (1 - x)**(5 - i) * P[5 * k + i] for i in range(6))
        y = [1.]
        for A in M:
            s = A @ A.T
            y += [(s[0, 0] + s[1, 1]) / 2, (s[0, 0] - s[1, 1]) / 2, s[0, 1]]
        y = np.array(y)
        return (y @ Q @ y - P[120][0, 0] - 2 * P[120][0, 1] - 2 * P[120][0, 4] - P[120][1, 1] - 2 * P[120][1, 4] - P[120][4, 4]) / NORM

    def step(r, u, h):
        if u <= 0:
            return np.array([[1, r * h], [0, 1.]])
        q = math.sqrt(u)
        c, s = math.cos(q * r * h), math.sin(q * r * h)
        return np.array([[c, s / q], [-q * s, c]])
    worst, used, gain = np.inf, 0, 0.
    cells = [c for c in S['cells']]
    for it in range(n):
        c = cells[rng.integers(len(cells))]
        k, t = c['k'], c['b']
        z = np.array([rng.uniform(a, min(b, t)) for a, b in zip(c['core_lo'], c['core_hi'])])
        ends = [0.] + [1., 1.7][:k - 1] + [t]
        # equal mass perturbation: move mass from one side of the switch to the other
        nodes = np.unique(np.concatenate([np.linspace(0, t, 241), z, ends]))
        mid, h = (nodes[1:] + nodes[:-1]) / 2, np.diff(nodes)
        ub = np.where((mid < z[0]) | ((k > 1) & (mid > (z[1] if k > 1 else 9)) & (mid < (z[2] if k > 2 else 9))), 4., 0.)
        u = ub.copy()
        for i in range(k):
            L, Rr = (mid > ends[i]) & (mid < z[i]), (mid > z[i]) & (mid < ends[i + 1])
            wl, wr = rng.random(len(mid)) * L * (rng.random(len(mid)) < .2), rng.random(len(mid)) * Rr * (rng.random(len(mid)) < .2)
            near = np.exp(-np.abs(mid - z[i]) / .01) * 4
            wl, wr = (wl + near * L * rng.random()) * h, (wr + near * Rr * rng.random()) * h
            if wl.sum() == 0 or wr.sum() == 0:
                continue
            amt = 10**rng.uniform(-4.5, -1.9)
            dl, dr = amt * wl / wl.sum() / h, amt * wr / wr.sum() / h
            sc = min(1., 4 / max(dl.max(), dr.max()))
            u += (1 if ub[L][0] == 0 else -1) * sc * dl - (1 if ub[L][0] == 0 else -1) * sc * dr
        if u.min() < -1e-12 or u.max() > 4 + 1e-12:
            continue
        u = np.clip(u, 0, 4)
        M = [np.array([[1, float(r) * .5529], [0, 1.]]) for r in RR]
        Mb = [q.copy() for q in M]
        Ut, beta, lev = 0., 0., c['lev']
        W = math.sqrt(2 * lev)
        for j in range(len(h)):
            # zeta at the middle of the step, with operator norms computed by singular values
            Bm = np.stack([step(float(r), ub[j], h[j] / 2) @ B for r, B in zip(RR, Mb)])
            F = np.stack([np.array([[q[1, 1], -q[0, 1]], [-q[1, 0], q[0, 0]]]) for q in Bm])
            sv = np.linalg.svd(np.concatenate([F @ np.diag([-1., 1.]) @ Bm, F @ np.array([[0, 0], [1., 0]]) @ Bm]), compute_uv=False)[:, 0]
            zt = [float(r)**2 * sv[i] + W * float(r)**3 * sv[2 + i] for i, r in enumerate(RR)]
            Un = Ut + (u[j] - ub[j]) * h[j]
            beta += 2 * max(zt) * abs(Ut + Un) / 2 * h[j]
            Ut = Un
            M = [step(float(r), u[j], h[j]) @ A for r, A in zip(RR, M)]
            Mb = [step(float(r), ub[j], h[j]) @ A for r, A in zip(RR, Mb)]
        if beta >= lev or beta < 1e-7:
            continue
        o = np.ones(1)
        f, v = margin(bar, t * o, 0 * o, z[None], 0 * z[None], lev * o, at=np.array([beta]))
        d = Vof(M, t) - Vof(Mb, t)
        used += 1
        worst = min(worst, (d - f[0]) / max(f[0], 1e-9))
        gain = max(gain, d)
    return used, worst, gain


def main():
    T0 = time.time()
    log = lambda s: print(s, flush=True)
    here = Path(__file__).resolve().parent
    data = json.loads((here / 'barrier.json').read_text())
    S = json.loads((here / 'certificate.json').read_text())
    bar = Barrier(data)
    res = []

    def claim(i, ok, text):
        res.append(ok)
        log('CLAIM %d: %s %s [%.0f s]' % (i, 'PASS' if ok else 'FAIL', text, time.time() - T0))
    ok, n, gap = check_barrier(data)
    claim(1, ok, 'exact barrier certificate: %d of 288 matrices positive definite, endpoint gap positive (with section 3 this gives T_min > 2.392)' % n)
    claim(2, claim2(bar, S, log), 'interval sweep: hypotheses of the confinement theorem (section 6) hold on all time cells')
    claim(3, claim3(bar, S, log), 'intervals: the switching function has its three forced zeros and no other one (hypotheses of section 8)')
    claim(4, claim4(bar, S, log), 'intervals: one recovery with three switches in the box, and it is the reference')
    rng = np.random.default_rng(20261227)
    q1, e = arithmetic_test(rng)
    log('  ball arithmetic contains 50 digit mpmath values, sine and cosine errors at most %.2f EPS (proved 2, allowed 8): %s' % (up(e, 2), q1))
    used, worst, gain = random_controls(bar, S, rng)
    q2 = used >= 100 and worst > -1e-6
    log('  %d random controls with separate integration, smallest relative excess over the lower bound %.3f, largest gain %.3f: %s' % (used, worst, gain, q2))
    claim(5, q1 and q2, 'tests (not part of the proof): arithmetic against mpmath, rearrangement bound against random controls')
    # negative controls
    bad = json.loads(json.dumps(data))
    bad['P'][60][5] += 10**9
    n1 = not check_barrier(bad)[0]
    late = [i for i, c in enumerate(S['cells']) if c['k'] == 2 and c['a'] < 1.3][-2:]
    S2 = json.loads(json.dumps(S))
    for i in late:
        S2['cells'][i]['lev'] = 1e-5
    n2 = not check_level_cells(bar, S2, late, 5)[0]
    c = S['cells'][-1]
    A, H = initial(c['core_lo'], c['core_hi'], .01)
    n3 = not prove_out(bar, np.full(len(A), c['b']), A, H, maxit=8)[0]
    n4 = min(v for d, v in three_zeros(bar, c['core_lo'], c['core_hi'], .02)[2]) < 0
    n5 = jacobian_test(bar, [x - .1 for x in S['final_box'][0]], [x + .1 for x in S['final_box'][1]]) > 1
    S3 = json.loads(json.dumps(S))
    S3['cells'][100]['core_lo'][0] -= .01
    n6 = not structure(S3)
    log('  rejected: damaged barrier %s, level too low %s, box with the reference declared empty %s, zero windows too wide %s, box too large for uniqueness %s, broken gluing %s' % (n1, n2, n3, n4, n5, n6))
    claim(6, all((n1, n2, n3, n4, n5, n6)), 'negative controls: six wrong inputs are rejected')
    log('ALL CLAIMS PASS' if all(res) else 'SOME CLAIM FAILS')
    return 0 if all(res) else 1


if __name__ == '__main__':
    sys.exit(main())
