import sys, time, math
from fractions import Fraction as Fr
import numpy as np

INF = np.inf
def dn(x): return np.nextafter(x, -INF)
def up(x): return np.nextafter(x, INF)

class IV:
    """closed real intervals (arrays of end points), every operation rounded outward"""
    __slots__ = ('lo', 'hi')
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, float); s.hi = s.lo if hi is None else np.asarray(hi, float)
    def __add__(s, o):
        o = iv(o); return IV(dn(s.lo + o.lo), up(s.hi + o.hi))
    __radd__ = __add__
    def __neg__(s): return IV(-s.hi, -s.lo)
    def __sub__(s, o):
        o = iv(o); return IV(dn(s.lo - o.hi), up(s.hi - o.lo))
    def __rsub__(s, o): return iv(o) - s
    def __mul__(s, o):
        o = iv(o)
        a = s.lo * o.lo; b = s.lo * o.hi; c = s.hi * o.lo; d = s.hi * o.hi
        return IV(dn(np.minimum(np.minimum(a, b), np.minimum(c, d))), up(np.maximum(np.maximum(a, b), np.maximum(c, d))))
    __rmul__ = __mul__
    def sq(s):
        a = s.lo * s.lo; b = s.hi * s.hi
        lo = np.where((s.lo <= 0) & (s.hi >= 0), 0.0, np.maximum(dn(np.minimum(a, b)), 0.0))
        return IV(lo, up(np.maximum(a, b)))
    def inv(s):
        if np.any((s.lo <= 0) & (s.hi >= 0)): raise ZeroDivisionError
        return IV(dn(1.0 / s.hi), up(1.0 / s.lo))
    def __truediv__(s, o): return s * iv(o).inv()
    def __rtruediv__(s, o): return iv(o) * s.inv()
    def mag(s): return np.maximum(np.abs(s.lo), np.abs(s.hi))
    def mig(s): return np.where((s.lo <= 0) & (s.hi >= 0), 0.0, np.minimum(np.abs(s.lo), np.abs(s.hi)))
    def __getitem__(s, i): return IV(s.lo[i], s.hi[i])
    def pad(s, e): return IV(dn(s.lo - e), up(s.hi + e))
    def meet(s, o): return IV(np.maximum(s.lo, o.lo), np.minimum(s.hi, o.hi))

def iv(x): return x if isinstance(x, IV) else IV(x)
def rat(q):
    """interval around a rational number"""
    q = Fr(q); f = float(q)
    return IV(f) if Fr(f) == q else IV(np.nextafter(f, -INF), np.nextafter(f, INF))
def pm(e): return IV(-e, e)
def ipow(x, n):
    r = None
    while n:
        if n & 1: r = x if r is None else r * x
        n >>= 1
        if n: x = x * x
    return r

PI = IV(np.pi, np.nextafter(np.pi, 4))                    # np.pi < pi < next float
IPI = 1 / PI
_g = 0.5772156649015329
GAM = IV(np.nextafter(_g, 0), np.nextafter(_g, 1))

# ---------- elementary functions, no trust in the library values ----------
_ef = [rat(Fr(1, math.factorial(n))) for n in range(60)]
_LN2 = None
def _exp_pt(x):
    """enclosure of exp at floats |x| < 700"""
    x = np.asarray(x, float)
    if np.any(np.abs(x) > 600): raise ValueError
    n = np.ceil(np.log2(np.abs(x).max() + 1)) + 2
    y = IV(x) * 2.0 ** -n; r = IV(np.zeros_like(x))        # |y| <= 1/4, scaling is exact or absorbed by rounding
    for j in range(16, -1, -1): r = r * y + _ef[j]
    r = r.pad(1e-24)                                       # tail < 2*(1/4)^17/17! < 1e-24
    for _ in range(int(n)): r = r.sq()
    return r
def iexp(x):
    x = iv(x); return IV(_exp_pt(x.lo).lo, _exp_pt(x.hi).hi)
def _log_pt(x):
    """log x = y + log(1+e), e = x/exp(y) - 1, and e/(1+e) <= log(1+e) <= e"""
    x = np.asarray(x, float); y = np.log(x)
    e = IV(x) / _exp_pt(y) - 1.0
    return IV(y) + IV((e / (e + 1.0)).lo, e.hi)
def ilog(x):
    x = iv(x)
    if np.any(x.lo <= 0): raise ValueError
    return IV(_log_pt(x.lo).lo, _log_pt(x.hi).hi)
def _cs_pt(x):
    """cos and sin at floats |x| <= 10, Taylor to degree 59"""
    if np.any(np.abs(x) > 10): raise ValueError
    X = IV(np.asarray(x, float)); s = X * X; c = IV(np.zeros_like(X.lo)); d = c
    for j in range(29, -1, -1):
        c = c * s + _ef[2 * j] * (-1.0) ** j; d = d * s + _ef[2 * j + 1] * (-1.0) ** j
    return c.pad(1e-20), (d * X).pad(1e-20)                # 10^60/60! < 2e-22
def icossin(x):
    x = iv(x); mid = 0.5 * (x.lo + x.hi); rad = np.maximum(up(x.hi - mid), up(mid - x.lo))
    c, s = _cs_pt(mid); one = IV(-1.0, 1.0)
    return c.pad(rad).meet(one), s.pad(rad).meet(one)
def iarg(X, Y):
    """argument of X+iY for boxes off the negative real axis: theta = t + arctan(q), |arctan q| <= |q|"""
    t = np.arctan2(0.5 * (Y.lo + Y.hi), 0.5 * (X.lo + X.hi)); c, s = _cs_pt(t)
    re = X * c + Y * s; im = Y * c - X * s
    if np.any(re.lo <= 0): raise ValueError
    return IV(t).pad((im / re).mag())

# ---------- complex intervals ----------
class CV:
    __slots__ = ('r', 'i')
    def __init__(s, r, i): s.r = iv(r); s.i = iv(i)
    def __add__(s, o):
        if isinstance(o, CV): return CV(s.r + o.r, s.i + o.i)
        return CV(s.r + o, s.i)
    __radd__ = __add__
    def __neg__(s): return CV(-s.r, -s.i)
    def __sub__(s, o): return s + (-o)
    def __mul__(s, o):
        if isinstance(o, CV): return CV(s.r * o.r - s.i * o.i, s.r * o.i + s.i * o.r)
        return CV(s.r * o, s.i * o)
    __rmul__ = __mul__
    def inv(s):
        q = s.r.sq() + s.i.sq(); return CV(s.r / q, -s.i / q)
    def absup(s): return up(np.sqrt((s.r.sq() + s.i.sq()).hi))
    def absdn(s): return dn(np.sqrt((s.r.sq() + s.i.sq()).lo))
def clog(z): return CV(0.5 * ilog(z.r.sq() + z.i.sq()), iarg(z.r, z.i))

# truncated Taylor series in one parameter (lists of coefficients, complex or real)
def smul(a, b, n=4):
    r = []
    for k in range(n):
        t = None
        for i in range(k + 1):
            if i < len(a) and k - i < len(b) and a[i] is not None and b[k - i] is not None:
                q = a[i] * b[k - i]; t = q if t is None else t + q
        r.append(t)
    return r
def sadd(a, b): return [y if x is None else x if y is None else x + y for x, y in zip(a, b)]
def sdiv(a, b, n=4):
    i0 = b[0].inv(); r = []
    for k in range(n):
        t = a[k]
        for j in range(1, k + 1):
            if b[j] is not None and r[k - j] is not None:
                q = -(b[j] * r[k - j]); t = q if t is None else t + q
        r.append(None if t is None else t * i0)
    return r

# ---------- the quintic t^5 + a t - kap and the functions L_0..L_4 ----------
# chart 1: a = m, kap = 1+m, real root 1.   chart 2: a = 1-k^4, kap = k, real root k.
def chart_series(ch, p):
    if ch == 1: return [p, iv(1.0), None, None], [p + 1.0, iv(1.0), None, None]
    p2 = p.sq(); return [1.0 - p2.sq(), p2 * p * (-4.0), p2 * (-6.0), p * (-4.0)], [p, iv(1.0), None, None]
def roots_box(ch, lo, hi):
    """for each parameter interval: discs (centre, radius) around the two roots in the upper half plane.
    A polynomial of degree 5 has a root within 5|D/D'| of any point.  The five discs are checked to be disjoint."""
    mid = 0.5 * (lo + hi); P = IV(lo, hi); a, kap = (x[0] for x in chart_series(ch, P))
    am = mid if ch == 1 else 1 - mid ** 4; km = 1 + mid if ch == 1 else mid
    out = []
    for z0 in (0.4 + 1.0j if ch == 1 else 0.75 + 0.75j, -0.75 + 0.75j):
        z = np.full(mid.shape, z0, complex)
        for _ in range(60): z = z - (z ** 5 + am * z - km) / (5 * z ** 4 + am)
        Z = CV(z.real, z.imag); Z4 = (Z * Z) * (Z * Z)
        D = Z4 * Z + Z * a + (-kap); D1 = Z4 * 5.0 + a
        if np.any(D1.absdn() <= 0): raise ArithmeticError('root discs')
        rad = up(up(5 * D.absup()) / D1.absdn()); out.append((z, rad))
    (z1, r1), (z2, r2) = out
    ok = (z1.real - r1 > 0.05) & (z1.imag - r1 > 0.4) & (z2.real + r2 < -0.05) & (z2.imag - r2 > 0.4)
    # upper discs, lower discs and the real root are then pairwise disjoint
    if not np.all(ok): raise ArithmeticError('root discs')
    return [CV(IV(z.real).pad(r), IV(z.imag).pad(r)) for z, r in out]
def klogk(k, j):
    """k^j log k on intervals inside [0,1], j >= 1; k log k lies in [-1/e, 0]"""
    lo = np.where(k.lo > 0, k.lo, 0.5); L = ilog(IV(lo, np.maximum(k.hi, lo)))
    q = k * L
    q = IV(np.where(k.lo > 0, q.lo, -0.3679), np.where(k.lo > 0, q.hi, 0.0))
    return q if j == 1 else ipow(k, j - 1) * q
def L_series(ch, lo, hi):
    """Taylor coefficients 0..3 in the parameter of L_0..L_4, valid at every point of the intervals; also z1, w1"""
    P = IV(lo, hi); a, kap = chart_series(ch, P); L = []; first = None
    for z0 in roots_box(ch, lo, hi):
        z = [z0]; z4 = (z0 * z0) * (z0 * z0); Dinv = (z4 * 5.0 + a[0]).inv()
        for j in range(1, 4):
            zz = z + [None] * (4 - len(z)); z2 = smul(zz, zz); q = smul(smul(z2, z2), zz)
            q = sadd(q, smul(zz, a)); t = q[j]
            if kap[j] is not None: t = t + (-kap[j])
            z.append(-(t * Dinv))
        z2 = smul(z, z); z4 = smul(z2, z2); den = [x * 5.0 if y is None else x * 5.0 + y for x, y in zip(z4, a)]
        w = sdiv(smul(z4, z), den)
        dz = [z[1], z[2] * 2.0, z[3] * 3.0]; q = sdiv(dz + [None], z, 3)
        el = [clog(-z[0]), q[0], q[1] * 0.5, q[2] * rat(Fr(1, 3))]
        if first is None: first = (z[0], w[0])
        t = smul(w, el)
        for n in range(5):
            r = [x.r * 2.0 for x in t]
            if len(L) <= n: L.append(r)
            else: L[n] = sadd(L[n], r)
            t = smul(t, z)
    if ch == 2:                                            # real root: k^5 log k /(1+4k^4) * k^n
        k = P; s = [klogk(k, 5), klogk(k, 4) * 5.0 + ipow(k, 4), klogk(k, 3) * 10.0 + ipow(k, 3) * 4.5,
                    klogk(k, 2) * 10.0 + k.sq() * rat(Fr(47, 6))]
        k2 = k.sq(); den = [k2.sq() * 4.0 + 1.0, k2 * k * 16.0, k2 * 24.0, k * 16.0]
        t = sdiv(s, den)
        for n in range(5): L[n] = sadd(L[n], t); t = smul(t, [k, iv(1.0), None, None])
    return L, first

class Table:
    """L_n and two derivatives at the centres, and a bound of |L_n'''|/6 on the whole parameter range"""
    def __init__(s, ch, top, n):
        s.ch = ch; s.n = n; e = np.linspace(0, top, n + 1); s.lo0, s.w = 0.0, top / n
        s.c = 0.5 * (e[1:] + e[:-1]); L, _ = L_series(ch, s.c, s.c); s.v = [[x for x in Ln[:3]] for Ln in L]
        L, _ = L_series(ch, e[:-1], e[1:]); s.m3 = [Ln[3].mag().max() for Ln in L]
        s.top = top
        # sup over the range of |X| + |X'| + |X''|/2, weighted by 2^-n (used for the tails of the series)
        s.M = max(up((Ln[0].mag() + Ln[1].mag() + Ln[2].mag()).max() * 1.0001) * 2.0 ** -n for n, Ln in enumerate(L))
        s.raw = L
    def __call__(s, p):
        """enclosures of L_n, L_n', L_n'' over the interval p"""
        # the true parameter is in [0, top]; an end below 0 can only come from outward rounding at 0 and is cut off
        if np.any(p.hi > s.top) or np.any(p.lo < -1e-300) or np.any(p.hi < 0): raise ValueError('parameter outside the table')
        p = IV(np.maximum(p.lo, 0.0), p.hi)
        i = np.clip((0.5 * (p.lo + p.hi) / s.w).astype(int), 0, s.n - 1); c = s.c[i]
        t = p - c; tt = t.sq(); mt = t.mag(); out = []
        for v, m3 in zip(s.v, s.m3):
            a0, a1, a2 = v[0][i], v[1][i], v[2][i]; r = IV(m3) * mt; r2 = r * mt; r3 = r2 * mt
            out.append((a0 + a1 * t + a2 * tt + pm(r3.hi), a1 + 2.0 * (a2 * t) + pm(up(3 * r2.hi)), 2.0 * a2 + pm(up(6 * r.hi))))
        return out

# ---------- jets: value, d/dp, d/dx, d^2/dp^2 (None means identically zero) ----------
class Jet:
    __slots__ = ('c',)
    second = True                                          # switch for the last component
    def __init__(s, v, p=None, x=None, pp=None): s.c = (v, p, x, pp)
    def __add__(s, o):
        if not isinstance(o, Jet): return Jet(s.c[0] + o, *s.c[1:])
        return Jet(*[_a(x, y) for x, y in zip(s.c, o.c)])
    __radd__ = __add__
    def __neg__(s): return Jet(*[None if x is None else -x for x in s.c])
    def __sub__(s, o): return s + (-o)
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        if not isinstance(o, Jet): return Jet(*[None if x is None else x * o for x in s.c])
        f, fp, fx, fpp = s.c; g, gp, gx, gpp = o.c; pp = None
        if Jet.second:
            q = _m(fp, gp); pp = _a(_a(_m(f, gpp), _m(fpp, g)), None if q is None else q * 2.0)
        return Jet(f * g, _a(_m(f, gp), _m(fp, g)), _a(_m(f, gx), _m(fx, g)), pp)
    __rmul__ = __mul__
    def sq(s):
        f, fp, fx, fpp = s.c; t = f * 2.0; pp = None
        if Jet.second: pp = _a(_m(t, fpp), None if fp is None else fp.sq() * 2.0)
        return Jet(f.sq(), _m(t, fp), _m(t, fx), pp)
def _a(x, y): return y if x is None else x if y is None else x + y
def _m(x, y): return None if x is None or y is None else x * y

HN = [Fr(0)]
for _n in range(1, 80): HN.append(HN[-1] + Fr(1, _n))
def fac(n): return Fr(math.factorial(n))
def _coef():
    """rows i = 0,1,2 for F_i and row 3 for S = 2(F_0-F_1)+F_2/2: (log coefficient, harmonic coefficient)"""
    C = {}
    for n in range(3, 80):
        q = [1 / fac(n - i) for i in range(3)]; h = [HN[n - i] / fac(n - i) for i in range(3)]
        q.append(2 * (q[0] - q[1]) + q[2] / 2); h.append(2 * (h[0] - h[1]) + h[2] / 2); C[n] = [(rat(a), rat(b), a == 0) for a, b in zip(q, h)]
    return C
COEF = _coef()
def horner(co, s, tail):
    r = Jet(co[-1])
    for q in reversed(co[:-1]): r = r * s + q
    v = r.c; return Jet(*[None if t is None else t.pad(tail) for t in v])
_U2 = [rat(Fr((-1) ** j, 2) / fac(2 * j)) for j in range(1, 17)]
_V2 = [rat(Fr((-1) ** (j + 1), 2) / fac(2 * j)) for j in range(2, 18)]
_UV = [rat(Fr((-1) ** j, 2) / fac(2 * j + 1)) for j in range(1, 17)]
_TT = [rat(Fr((-1) ** j, 4 ** j) * (1 / fac(2 * j + 1) - 1 / fac(2 * j))) for j in range(1, 17)]
TRIGPAD = 1e-15                                            # tails of these series and their derivatives for s <= 16

SERPAD = 1e-14
MBOUND = 12.0                                              # checked against both tables in main()
def terms_needed(xmax):
    """number of terms such that sum_{n>=NT} 200 M 2^n x^(n-6) (n+2)^2/(n-2)! < SERPAD/2 (see proof.md, Lemma 6)"""
    if xmax > 4.0: raise ValueError
    t = [200 * MBOUND * 2.0 ** n * xmax ** (n - 6) * (n + 2) ** 2 / math.factorial(n - 2) for n in range(6, 79)]
    for n in range(8, 70):
        if sum(t[n - 6:]) < SERPAD / 2: return n
    raise ValueError
def kernel(L, a, kap, alpha, lam, rho, x, NT, tail):
    """normalised F_0, F_1, F_2, S.  L: jets of L_0..L_4, a, kap: jets of the coefficients of the quintic"""
    P = [None, None, None, -a, kap]; L = list(L)
    for n in range(5, NT):
        t = None
        if P[n - 5] is not None: t = kap * P[n - 5]
        if P[n - 4] is not None: q = -(a * P[n - 4]); t = q if t is None else t + q
        P.append(t); L.append(kap * L[n - 5] - a * L[n - 4])
    F = [None] * 4; lg = {}
    for n in range(NT - 1, 3, -1):                         # Horner in x
        if n % 2: base = None if P[n] is None else rho * P[n] * (0.5 * (-1) ** ((n + 1) // 2))
        else:
            s = IPI * float((-1) ** (n // 2)); g1 = None if P[n] is None else lam * P[n] * s
            g3 = L[n] * s if P[n] is None else (P[n] * GAM + L[n]) * s
            g3 = -(rho * g3); g2 = None if P[n] is None else rho * P[n] * s
        for i in range(4):
            q, h, zero = COEF[n][i]; t = None
            if n % 2:
                if base is not None: t = base * q
            else:
                t = None if zero else g3 * q
                if g1 is not None and not zero: t = t + g1 * q
                if g2 is not None: v = g2 * h; t = v if t is None else t + v
            if F[i] is None: F[i] = t
            else:
                F[i] = F[i] * x
                if t is not None: F[i] = F[i] + t
    for i in range(4):
        F[i] = Jet(*[iv(pm(tail)) if c is None else c.pad(tail) for c in F[i].c]) + alpha * (COEF[3][i][0] * (-0.5))
    return F
def forms(A, B, c2, kr, F, x, rho, dN):
    """the four normalised quadratic forms; c2 = c^2, kr = real root (None for 1), dN = x*N"""
    F0, F1, F2, S = F; x2 = x.sq(); y = x if kr is None else x * kr; s = y.sq()
    U2 = horner(_U2, s, TRIGPAD); V2 = horner(_V2, s, TRIGPAD); UV = horner(_UV, s, TRIGPAD); T = horner(_TT, s, TRIGPAD)
    u2 = s * U2 + 1.0; v2 = s * V2 + 0.25; uv = s * UV + 0.5
    App = A * 2.0 + x2 * B * 0.5 + x2 * dN * F0; q = B + dN * F1
    Rp = App * F2 - rho * q.sq(); Rm = B * S + dN * (F0 * F2 - F1.sq())
    k2 = None if kr is None else kr.sq()
    if kr is None:
        Lp = F2 * u2 + rho * (q * uv * 2.0 + App * v2); y2 = x2
    else:
        Lp = F2 * u2 + rho * k2 * (q * uv * 2.0 + App * v2 * k2); y2 = x2 * k2.sq()
    Lm = -(S * 0.5) + s * (F1 * UV * 2.0 - F2 * V2 - F0 * U2) - rho * B * y2 * T.sq() * 0.5
    c4 = c2 * 4.0
    if kr is not None: c4 = c4 * k2
    Z = Rp * Rm + c4 * Lp * Lm
    return Z, q, App, T

_VV = [rat(Fr((-1) ** j, 2 * 4 ** j) / fac(2 * j + 1)) for j in range(0, 16)]      # sin(d/2)/d
_CC = [rat(Fr((-1) ** j, 4 ** j) / fac(2 * j)) for j in range(0, 16)]              # cos(d/2)

# ---------- chart 1 (unscaled, real root 1): coordinates b = m/d and d, or versions stretched for d -> 0 ----------
def chart1(T, m, d, alpha, lam, rho, dN, xmax, dark=False):
    """m, d, ... are jets.  Returns the jet of Z/(d^4 N^2), and the dark tests over d and d^3 N"""
    v = T(m.c[0]); L = []
    mb, md = m.c[1], m.c[2]                                # m is linear in p, so L_pp = L'' m_p^2
    for l0, l1, l2 in v: L.append(Jet(l0, _m(l1, mb), _m(l1, md), _m(l2, mb.sq()) if (Jet.second and mb is not None) else None))
    F = kernel(L, m, m + 1.0, alpha, lam, rho, d, terms_needed(xmax), SERPAD)
    A = L[0] * (-IPI); B = L[2] * IPI
    c = (m.c[0] + 5.0).inv(); c2 = c.sq(); d1 = c2 * c * (-2.0)
    cj = Jet(c2, _m(d1, mb), _m(d1, md), _m(c2.sq() * 6.0, mb.sq()) if (Jet.second and mb is not None) else None)
    Z, q, App, TT = forms(A, B, cj, None, F, d, rho, dN)
    if not dark: return Z
    s = d.sq(); V = horner(_VV, s, TRIGPAD); u = horner(_CC, s, TRIGPAD)
    return Z, -(App * V + q * u), F[1] * u - F[2] * V - rho * B * TT
def W_bd(T, b, d, dark=False):
    """Z/d^6 as a function of b = m/d and d"""
    one = iv(np.ones_like(b.lo)); D = Jet(d, None, one); B = Jet(b, one); m = B * D; m = Jet(m.c[0], d, b)
    h = -ilog(d); lam = Jet(h, None, -d.inv())
    return chart1(T, m, D, B, lam, Jet(one), D * D, float(d.hi.max()), dark)
def W_md(T, m, d):
    """Z/d^4 as a function of m and d"""
    one = iv(np.ones_like(m.lo)); D = Jet(d, None, one); M = Jet(m, one); h = -ilog(d)
    return chart1(T, M, D, M, Jet(d * h, None, h - 1.0), D, D, float(d.hi.max()))
def W_tiny(T, be, nu, eta, dark=False):
    """Z/(d^6 H^2), H = log(1/d)+3, be = m/(dH), nu = 1/H, eta = dH: jet in be"""
    one = iv(np.ones_like(be.lo)); d = eta * nu; m = Jet(eta * be, eta)
    return chart1(T, m, Jet(d), Jet(be, one), Jet(1.0 - 3.0 * nu), Jet(nu), Jet(d * eta), 0.2, dark)
def V_tiny(T, m, ze, nu, d1):
    """Z/(d^4 m^2), ze = dH/m, nu = 1/H, d <= d1"""
    r = ze * nu; d = m * r; d = IV(d.lo, np.minimum(d.hi, d1)); one = iv(np.ones_like(m.lo))
    return chart1(T, Jet(m), Jet(d), Jet(one), Jet(ze * (1.0 - 3.0 * nu)), Jet(r), Jet(d * m), 0.2)

# ---------- chart 2: k = (1+m)^(-1/4), x = d/k, a = 1-k^4 ----------
def chart2(T, k, x, lam, rho, dN, xmax):
    """jet (d/dk, d/dx) of Z/x^4 in scaled units (Z times k^8), x is a jet"""
    one = iv(np.ones_like(k.lo)); K = Jet(k, one); L = [Jet(l0, l1) for l0, l1, _ in T(k)]
    k2 = k.sq(); k3 = k2 * k; k4 = k2.sq(); a = Jet(1.0 - k4, k3 * (-4.0))
    q = (k4 * 4.0 + 1.0).inv(); c = k4 * k * q; c1 = k4 * (k4 * 4.0 + 5.0) * q.sq()    # c = k^5/(1+4k^4)
    F = kernel(L, a, K, a, lam, rho, x, terms_needed(xmax), SERPAD)
    return forms(L[0] * (-IPI), L[2] * IPI, Jet(c.sq(), 2.0 * (c * c1)), K, F, x, rho, dN)[0]
def V_kx(T, k, x):
    one = iv(np.ones_like(k.lo)); X = Jet(x, None, one); h = -ilog(x)
    return chart2(T, k, X, Jet(x * h, None, h - 1.0), X, X, float(x.hi.max()))
def V_kx_tiny(T, k, x, tau):
    """x in [0,x0] and tau = x log(1/x) treated as independent"""
    X = Jet(x); return chart2(T, k, X, Jet(tau), X, X, 0.2)

# ---------- boxes ----------
def mean_low(f, p, x, sign=1.0):
    """lower bound of sign*f on boxes p times x: natural enclosure and first order form about the midpoint.
    f(p, x) returns a jet"""
    J = f(p, x); lo = (J.c[0] * sign).lo
    pc = 0.5 * (p.lo + p.hi); xc = 0.5 * (x.lo + x.hi)
    rp = up(np.maximum(p.hi - pc, pc - p.lo)); rx = up(np.maximum(x.hi - xc, xc - x.lo))
    C = f(IV(pc), IV(xc)).c[0] * sign; gp = 0.0 if J.c[1] is None else J.c[1].mag(); gx = 0.0 if J.c[2] is None else J.c[2].mag()
    lo2 = dn(C.lo - up(up(gp * rp) + up(gx * rx)))
    return np.maximum(lo, lo2), up(gp * rp), up(gx * rx)

def expand(root, tree):
    """leaf boxes of a subdivision tree.  tree: one string per level, one digit per box of that level:
    0 leaf, 1 halve the first variable, 2 halve the second variable, 3 box outside the region"""
    B = np.array([root], float); leaves = []; dropped = []
    for lev in tree:
        t = np.frombuffer(lev.encode(), np.uint8) - 48
        if len(t) != len(B): raise ValueError('tree does not match')
        if np.any(t > 3): raise ValueError('unknown digit in the tree')
        leaves.append(B[t == 0]); dropped.append(B[t == 3]); nxt = []
        for ax in (1, 2):
            S = B[t == ax]
            if len(S):
                a, b = 2 * ax - 2, 2 * ax - 1; mid = 0.5 * (S[:, a] + S[:, b]); L = S.copy(); R = S.copy(); L[:, b] = mid; R[:, a] = mid; nxt += [L, R]
        B = np.concatenate(nxt) if nxt else np.zeros((0, 4))
    if len(B): raise ValueError('tree not closed')
    return np.concatenate(leaves), np.concatenate(dropped)

def W0_tiny(T, nu, eta):
    """Z/(d^6 H) at m = 0 (the logarithm cancels in S, so S is summed with x log(1/x) <= eta)"""
    z = iv(np.zeros_like(nu.lo)); d = eta * nu; one = iv(np.ones_like(nu.lo)); NT = terms_needed(0.2)
    L = [Jet(v[0]) for v in T(z)]; m = Jet(z); kap = Jet(one)
    F = kernel(L, m, kap, Jet(z), Jet(1.0 - 3.0 * nu), Jet(nu), Jet(d), NT, SERPAD)
    X = [z, z, z, z, one]; Y = [q.c[0] for q in L]
    for n in range(5, NT): X.append(X[n - 5]); Y.append(Y[n - 5])
    S = X[4] * IPI * COEF[4][3][1]; xl = eta * (1.0 - 3.0 * nu)                    # xl = d log(1/d)
    for n in range(5, NT):
        q, h, _ = COEF[n][3]
        if n % 2: S = S + ipow(d, n - 4) * X[n] * q * (0.5 * (-1) ** ((n + 1) // 2))
        else:
            s = IPI * float((-1) ** (n // 2))
            S = S + s * (xl * ipow(d, n - 5) * X[n] * q + ipow(d, n - 4) * (X[n] * h - (X[n] * GAM + Y[n]) * q))
    S = S.pad(SERPAD); F0, F1, F2 = (f.c[0] for f in F[:3]); d2 = d.sq(); one = Jet(one)
    f = lambda co: horner(co, Jet(d2), TRIGPAD).c[0]
    U2, V2, UV, TT = f(_U2), f(_V2), f(_UV), f(_TT); A = Y[0] * (-IPI); B = Y[2] * IPI; dN = d * eta
    App = A * 2.0 + d2 * B * 0.5 + d2 * dN * F0; q = B + dN * F1
    Rp = App * F2 - nu * q.sq(); Rm = B * S + eta.sq() * (F0 * F2 - F1.sq())
    Lp = F2 * (d2 * U2 + 1.0) + nu * (q * (d2 * UV + 0.5) * 2.0 + App * (d2 * V2 + 0.25))
    Lm = -(S * 0.5) + d * eta * (F1 * UV * 2.0 - F2 * V2 - F0 * U2) - B * d2 * TT.sq() * 0.5
    return Rp * Rm + rat(Fr(4, 25)) * Lp * Lm

# ---------- large x: K = -c sin(kx) + Re(2i w1 exp(i z1 x)) + I(x) ----------
TG = np.concatenate([np.arange(0, 256) / 128.0, 2 + np.arange(0, 65) / 16.0])     # nodes from 0 to 6
def tail_moments(k, a, x):
    """enclosures of (1/pi) int k t^(5+j) e^(-tx) / ((t^5+at)^2+k^2) dt, j = 0,1,2, for boxes k, x (x >= 1)"""
    t = IV(TG[None, :]); t0 = t[:, :-1]; t1 = t[:, 1:]; K = IV(k.lo[:, None], k.hi[:, None]); A = IV(a.lo[:, None], a.hi[:, None])
    g = lambda t: t * (ipow(t, 4) + A)
    low = lambda t: IV(g(t).lo); hig = lambda t: IV(g(t).hi)
    e = iexp(-(t * x.lo[:, None])), iexp(-(t * x.hi[:, None])); w = t1 - t0; out = []
    d0 = low(t0).sq() + K.sq(); d1 = hig(t1).sq() + K.sq()
    # upper bound of k/(u^2+k^2) is also 1/(2u)
    u0 = np.where(TG[None, :-1] > 0, 0.5, 0) * (1 / IV(np.where(low(t0).lo > 0, low(t0).lo, 1.0))).hi
    with np.errstate(divide='ignore', invalid='ignore'):
        r = np.where(d0.lo > 0, up(K.hi / np.where(d0.lo > 0, d0.lo, 1.0)), INF)
    r = np.where(u0 > 0, np.minimum(r, up(u0)), r)
    zero = ~np.isfinite(r)
    for j in range(3):
        p1 = ipow(t1, 5 + j).hi; p0 = ipow(t0, 5 + j).lo
        gu = up(np.where(zero, 0.0, r) * p1)
        # first cell with k = 0: k t^5/((at)^2+k^2) <= t^4/(2a)
        if np.any(zero):
            ok = A.lo > 0.1; q = up((ipow(t1, 4 + j) / (2.0 * IV(np.where(ok, A.lo, 1.0)))).hi); gu = np.where(zero, np.where(ok, q, 1e6), gu)
        gl = np.maximum(dn(K.lo * p0), 0) ; gl = np.maximum(dn(gl / d1.hi), 0)
        hi = up(up(gu * w.hi) * e[0].hi[:, :-1]); lo = np.maximum(dn(dn(gl * w.lo) * e[1].lo[:, 1:]), 0)
        # sums of n positive terms: relative error below n*2^-52
        n = hi.shape[1]; H = hi.sum(1) * (1 + n * 2.0 ** -50); Lw = lo.sum(1) * (1 - n * 2.0 ** -50)
        # rest t > 6: k t^(5+j)/t^10 <= 6^(j-5), int e^(-tx) = e^(-6x)/x
        rest = up(e[0].hi[:, -1] * 6.0 ** (j - 5) * 1.001)
        out.append(IV(np.maximum(Lw, 0), up(H + rest)) * IPI)
    return out
def tail_det(T, k, x, far=False):
    """lower bound data: enclosure of -det(M + E adj(M) U / Delta) where Z = Delta * that; Delta > 0 is returned too"""
    k2 = k.sq(); k4 = k2.sq(); a = 1.0 - k4; a = IV(np.maximum(a.lo, 0), a.hi); cs = k4 * k / (k4 * 4.0 + 1.0)                  # scaled c
    L = T(k); A = L[0][0] * (-IPI); B = L[2][0] * IPI; C = cs * k; De = C.sq() - A * B
    if np.any(De.lo <= 0): return None, De
    z1 = roots_box(2, k.lo, k.hi)[0]; q = (z1 * z1) * (z1 * z1); w1 = (q * z1) * ((q * 5.0 + a).inv())
    I0, I1, I2 = tail_moments(k, a, x)
    if far:                                                # every x >= x.lo: moments decrease, the exponential is bounded by its modulus
        one = IV(np.full_like(k.lo, -1.0), np.ones_like(k.lo)); r = 2.0 * iexp(-(z1.i * x.lo)) * IV(w1.absup()); m = IV(z1.absup())
        g = [one * r, one * r * m, one * r * m * m]; I0, I1, I2 = (IV(np.zeros_like(i.hi), i.hi) for i in (I0, I1, I2)); sn = cn = one
    else:
        r = 2.0 * iexp(-(z1.i * x)); c, s = icossin(z1.r * x); e = CV(-(s * r), c * r) * w1; iz = CV(-z1.i, z1.r)
        g = [e.r, (e * iz).r, (e * iz * iz).r]; cn, sn = icossin(k * x)
    e0 = g[0] + I0; e1 = g[1] - I1; e2 = g[2] + I2
    U = [[e0 - 2.0 * (cs * sn), 2.0 * (C * cn) - e1], [2.0 * (C * cn) - e1, e2 + 2.0 * (C * k * sn)]]
    E = [[e0, e1], [e1, e2]]; J = [[B, -C], [-C, A]]
    mm = lambda X, Y: [[X[i][0] * Y[0][j] + X[i][1] * Y[1][j] for j in (0, 1)] for i in (0, 1)]
    Q = mm(mm(E, J), U); iD = De.inv(); M = [[A, C], [C, B]]
    S = [[M[i][j] + Q[i][j] * iD for j in (0, 1)] for i in (0, 1)]
    return S[0][1] * S[1][0] - S[0][0] * S[1][1], De

# ---------- the regions ----------
NT1 = NT2 = 4096
MMAX = float(rat(Fr('0.0394')).lo)                         # at most the decimal 0.0394: no reflector has m >= MMAX
D1, DF0, DF1 = 0.001, 0.107, 0.11                          # tiny spacing below D1, fold interval [DF0, DF1]
SL = [D1 * 1.2 ** j for j in range(26)]; SL = [q for q in SL if q < 0.1] + [DF0, DF1]
BMAX = [math.floor(65 * (math.log(1 / q) + 3)) / 100 + 0.01 for q in SL[:-1]]      # right end of the strip in b = m/d
BT = 0.65                                                  # the same for d <= D1 in units of H = log(1/d)+3
X0, KS, XS, XF = 0.01, 0.841, 4.0, 10.0
XP = [X0, 0.1, 0.5, 1.5, 3.0, XS]; XT = [XS, 6.0, XF]; NNU = 4
H1 = -ilog(iv(D1)) + 3.0; NU1 = float((1 / H1).hi); ETA1 = float((D1 * H1).hi); ZE1 = float((1 / iv(BT)).hi)
TAU0 = float((-(X0 * ilog(iv(X0)))).hi)
def col(B, j): return IV(B[:, 2 * j], B[:, 2 * j + 1])
def con(B, lo, hi): return IV(np.full(len(B), lo), np.full(len(B), hi))
def size(B, f=1.0): return B[:, 1] - B[:, 0], (B[:, 3] - B[:, 2]) * f

class Regions:
    """name -> (root box, test, drop).  test(B) returns (certified, weight1, weight2, number to report)"""
    def __init__(s, T1, T2):
        s.T1, s.T2 = T1, T2; R = s.R = {}
        R['strip tiny'] = ((0, BT, 0, NU1), s.t_strip_tiny, None)
        for j in range(len(SL) - 1):
            R['strip %d' % j] = ((0, BMAX[j], SL[j], SL[j + 1]), s.t_strip, None)
            R['outer %d' % j] = ((BMAX[j], 1 / SL[j], SL[j], SL[j + 1]), s.t_outer, None)
        for j in range(NNU): R['outer tiny %d' % j] = ((0, 1, 0, ZE1), lambda B, j=j: s.t_outer_tiny(B, j), lambda B: dn(B[:, 0] * B[:, 2]) > ETA1)
        R['fold'] = ((0, BMAX[-1], DF0, DF1), s.t_fold, None)
        R['large m'] = ((MMAX, 0.41, D1, DF1), s.t_md, None)
        R['scaled tiny'] = ((0, KS, 0, TAU0), s.t_kx_tiny, None)
        for j in range(len(XP) - 1): R['scaled %d' % j] = ((0, 1, XP[j], XP[j + 1]), s.t_kx, lambda B: (B[:, 0] >= KS) & (up(B[:, 1] * B[:, 3]) < DF1))
        for j in range(len(XT) - 1): R['far %d' % j] = ((0, 1, XT[j], XT[j + 1]), s.t_tail, None)
        R['infinity'] = ((0, 1, 0, 1), s.t_inf, None)
    def t_strip(s, B):
        Jet.second = True; J, a, b = W_bd(s.T1, col(B, 0), col(B, 1), True); c = J.c[3].lo
        return ((c > 0) & (a.c[0].lo > 0) & (b.c[0].hi < 0), *size(B, 80), c)
    def t_strip_tiny(s, B):
        Jet.second = True; J, a, b = W_tiny(s.T1, col(B, 0), col(B, 1), con(B, 0, ETA1), True); c = J.c[3].lo
        return ((c > 0) & (a.c[0].lo > 0) & (b.c[0].hi < 0), *size(B, 8), c)
    def _pos(s, f, B):
        Jet.second = False; lo, a, b = mean_low(f, col(B, 0), col(B, 1)); return lo > 0, a, b, lo
    def t_outer(s, B): return s._pos(lambda b, d: W_bd(s.T1, b, d), B)
    def t_md(s, B): return s._pos(lambda m, d: W_md(s.T1, m, d), B)
    def t_kx(s, B): return s._pos(lambda k, x: V_kx(s.T2, k, x), B)
    def t_outer_tiny(s, B, j):
        Jet.second = False; q = NU1 / NNU; V = V_tiny(s.T1, col(B, 0), col(B, 1), con(B, dn(q * j) if j else 0.0, up(q * (j + 1))), D1).c[0].lo
        return (V > 0, *size(B, 0.5), V)
    def t_kx_tiny(s, B):
        Jet.second = False; V = V_kx_tiny(s.T2, col(B, 0), con(B, 0, X0), col(B, 1)).c[0].lo; return (V > 0, *size(B), V)
    def t_fold(s, B):
        """W_b has no zero in the box, or W_d > 0 there"""
        Jet.second = True; b, d = col(B, 0), col(B, 1); J = W_bd(s.T1, b, d); bc = 0.5 * (b.lo + b.hi)
        rb = up(np.maximum(b.hi - bc, bc - b.lo)); C = W_bd(s.T1, IV(bc), d).c[1].pad(up(J.c[3].mag() * rb)); wb = J.c[1].meet(C); sep = (wb.lo > 0) | (wb.hi < 0)
        return (sep | (J.c[2].lo > 0), *size(B, 20), np.where(sep, INF, J.c[2].lo))
    def t_tail(s, B):
        S, De = tail_det(s.T2, col(B, 0), col(B, 1))
        if S is None: return (np.zeros(len(B), bool), *size(B, 0), np.full(len(B), -INF))
        return (S.lo > 0, *size(B, 0.3), S.lo)
    def t_inf(s, B):                                       # every x >= XF, second variable is a dummy
        S, De = tail_det(s.T2, col(B, 0), iv(np.full(len(B), XF)), far=True)
        if S is None: return (np.zeros(len(B), bool), *size(B, 0), np.full(len(B), -INF))
        return (S.lo > 0, *size(B, 0), S.lo)

# ---------- replay of the certificate ----------
def replay(root, test, drop, tree, chunk=4000):
    """True if the leaves of the tree all pass and every dropped box is outside the region"""
    leaf, out = expand(root, tree); ok = True; low = INF
    if len(out) and (drop is None or not np.all(drop(out))): ok = False
    for i in range(0, len(leaf), chunk):
        c, _, _, v = test(leaf[i:i + chunk]); ok &= bool(np.all(c)); low = min(low, float(np.min(v)))
    return ok, len(leaf), low
def grid(lo, hi, n):
    e = lo * (hi / lo) ** (np.arange(n + 1) / n) if lo > 0 else hi * np.arange(n + 1) / n
    e[0], e[-1] = lo, hi; return IV(e[:-1], e[1:])
def dec(*a):
    """intervals that contain the exact decimal numbers"""
    return [IV(np.atleast_1d(rat(Fr(q)).lo), np.atleast_1d(rat(Fr(q)).hi)) for q in a]
def pt(*a): return [iv(np.array([float(q)])) for q in a]

def identities():
    """exact polynomial identities behind the determinant and its cancelled form"""
    import sympy as sp
    A, B, p, q, r, c, k, u, v = sp.symbols('A B p q r c k u v'); S, Co, C = 2 * u * v, u ** 2 - v ** 2, k * c
    M = sp.Matrix([[A, C, p - c * S, -q + C * Co], [C, B, -q + C * Co, r + k ** 2 * c * S], [p + c * S, q + C * Co, A, C], [q + C * Co, r - k ** 2 * c * S, C, B]])
    Rp = (A + p) * (r - B) - q ** 2; Rm = (A - p) * (-B - r) - q ** 2
    Lp = (r - B) * u ** 2 + 2 * k * q * u * v + k ** 2 * (A + p) * v ** 2; Lm = (-B - r) * v ** 2 + 2 * k * q * u * v + k ** 2 * (A - p) * u ** 2
    d = sp.expand(M.det(method='berkowitz') - (Rp * Rm + 4 * c ** 2 * Lp * Lm)); one = sp.rem(d, u ** 2 + v ** 2 - 1, u) == 0
    x, N, F0, F1, F2, V = sp.symbols('x N F0 F1 F2 V'); s = k ** 2 * x ** 2; rho = x / N; dN = x * N
    sb = {p: A + B * x ** 2 / 2 + x ** 3 * N * F0, q: B * x + x ** 2 * N * F1, r: B + x * N * F2, v: k * x * V}
    U2, V2, UV, T = (u ** 2 - 1) / s, (V ** 2 - sp.Rational(1, 4)) / s, (u * V - sp.Rational(1, 2)) / s, (2 * V - u) / s
    Sg = 2 * (F0 - F1) + F2 / 2; App = 2 * A + B * x ** 2 / 2 + x ** 2 * dN * F0; Q = B + dN * F1
    n = [App * F2 - rho * Q ** 2, B * Sg + dN * (F0 * F2 - F1 ** 2), F2 * u ** 2 + rho * k ** 2 * (2 * Q * u * V + k ** 2 * App * V ** 2),
         -Sg / 2 + s * (2 * F1 * UV - F2 * V2 - F0 * U2) - rho * B * k ** 4 * x ** 2 * T ** 2 / 2]
    w = [x * N, x ** 3 * N, x * N, k ** 2 * x ** 3 * N]
    two = all(sp.simplify(sp.expand(f.subs(sb) - g * h)) == 0 for f, g, h in zip((Rp, Rm, Lp, Lm), n, w))
    bad = sp.simplify(sp.expand(Rm.subs(sb) - n[0] * w[1])) != 0            # negative control: a wrong pairing must fail
    return one, two, bad

# ---------- independent evaluation with mpmath at 50 and 100 digits (exponential integrals, full 4x4 determinant) ----------
def mp_kernel(m, d):
    import mpmath as mp
    z = mp.polyroots([1, 0, 0, 0, m, -1 - m], maxsteps=200, extraprec=200); g = [mp.mpf(0)] * 3
    for y in z:
        w = y ** 5 / (5 * y ** 4 + m); real = abs(y - 1) < mp.mpf(10) ** -30
        if real: y = mp.mpf(1)
        e = mp.exp(1j * y * d) * mp.e1(1j * y * d) / mp.pi
        if not real and y.real > 0 and y.imag > 0: e += 2j * mp.exp(1j * y * d)
        for i in range(3): g[i] += (w * (1j * y) ** i * e).real
    c = 1 / (5 + m)                                        # g is the kernel G, which has the sine term already
    L0 = sum(y ** 5 / (5 * y ** 4 + m) * mp.log(-y) for y in z if abs(y - 1) > mp.mpf(10) ** -30).real
    L2 = sum(y ** 7 / (5 * y ** 4 + m) * mp.log(-y) for y in z if abs(y - 1) > mp.mpf(10) ** -30).real
    return [g[0] - c * mp.sin(d), g[1] - c * mp.cos(d), g[2] + c * mp.sin(d)], -L0 / mp.pi, L2 / mp.pi, c
def mp_Z(m, d):
    import mpmath as mp
    m, d = mp.mpf(m), mp.mpf(d); (p, q, r), A, B, c = mp_kernel(m, d); j, k = c * mp.sin(d), c * mp.cos(d)
    return mp.det(mp.matrix([[A, c, p - j, -q + k], [c, B, -q + k, r + j], [p + j, q + k, A, c], [q + k, r - j, c, B]]))
def mp_quad(m, x):
    """K, K', K'' straight from the principal value integral of the problem"""
    import mpmath as mp
    f = lambda s: (1 + m - m * s) / (s ** 5 + m * s - 1 - m); out = []
    for w in (lambda s: mp.cos(s * x), lambda s: -s * mp.sin(s * x), lambda s: -s * s * mp.cos(s * x)):
        g = lambda s: f(s) * w(s); h = lambda t: g(1 - t) + g(1 + t)
        a = mp.quad(h, [mp.mpf(10) ** -12, 0.25, 0.5, 1]); b = mp.quadosc(g, [2, mp.inf], omega=x); out.append((a + b) / mp.pi)
    return out
def mp_tail(ch, p, x, n0):
    """omitted terms n >= n0 of F_0, F_1, F_2, S (forms with N = 1) from the roots, summed to n = n0 + 80"""
    import mpmath as mp
    a, kap = (p, 1 + p) if ch == 1 else (1 - p ** 4, p); re = mp.mpf(1) if ch == 1 else p
    z = mp.polyroots([1, 0, 0, 0, a, -kap], maxsteps=300, extraprec=300); W = [y ** 5 / (5 * y ** 4 + a) for y in z]
    ell = [mp.log(re) if abs(y - re) < mp.mpf(10) ** -30 else mp.log(-y) for y in z]; F = [mp.mpf(0)] * 3
    for n in range(n0, n0 + 80):
        P = mp.fsum(w * y ** n for w, y in zip(W, z)).real; L = mp.fsum(w * y ** n * l for w, y, l in zip(W, z, ell)).real
        for i in range(3):
            j = n - i; e = (-1) ** ((n + 1) // 2) * P / 2 if n % 2 else (-1) ** (n // 2) / mp.pi * ((mp.harmonic(j) - mp.euler - mp.log(x)) * P - L)
            F[i] += x ** (n - 3) * e / mp.factorial(j)
    return F + [2 * (F[0] - F[1]) + F[2] / 2]
def audit_tail():
    """Lemma 6 tested: omitted terms and their first derivatives against the padding; Lemmas 3 and 4 against each other at the seam"""
    import mpmath as mp
    mp.mp.dps = 60; worst = mp.mpf(0); count = 0; seam = mp.mpf(0); h = mp.mpf(10) ** -20
    for ch, ps, xs in ((1, ('0.001', '0.4', '1.2'), ('0.0012', '0.11')), (2, ('0.05', '0.5', '0.841', '0.999'), ('0.1', '1.5', '4'))):
        for p in map(mp.mpf, ps):
            for x in map(mp.mpf, xs):
                n0 = terms_needed(float(x)); f = mp_tail(ch, p, x, n0); g = mp_tail(ch, p + h, x, n0); e = mp_tail(ch, p, x + h, n0); count += 12
                worst = max([worst] + [abs(q) for q in f] + [abs(q - r) / h for q, r in zip(g, f)] + [abs(q - r) / h for q, r in zip(e, f)])
    for k in map(mp.mpf, ('0.3', '0.7', '1')):              # chart 2, x = 4: whole series against the contour kernel
        F = mp_tail(2, k, mp.mpf(4), 3); K, A, B, c = mp_kernel(k ** -4 - 1, 4 * k); A, B = A * k, B * k ** 3; count += 3
        for i, (y, t) in enumerate(((A + 8 * B, 64), (4 * B, 16), (B, 4))): seam = max(seam, abs(y + t * F[i] - K[i] * k ** (i + 1)))
    return count, float(worst), float(seam)
def audit(T1, T2, R, cert):
    import mpmath as mp
    mp.mp.dps = 50; rng = np.random.default_rng(20261228); bad = []; count = 0; sharp = 0.0
    inside = lambda I, y, i=0: mp.mpf(float(I.lo[i])) <= y <= mp.mpf(float(I.hi[i]))
    # constants and elementary functions
    for I, y in ((PI, mp.pi), (IPI, 1 / mp.pi), (GAM, mp.euler), (rat(Fr(1, 3)), mp.mpf(1) / 3)):
        count += 1
        if not mp.mpf(float(I.lo)) <= y <= mp.mpf(float(I.hi)): bad.append(('constant', y))
    for f, g, xs in [(iexp, mp.exp, np.r_[rng.uniform(-60, 5, 300), -590, 0, 1e-300]), (ilog, mp.log, np.r_[10 ** rng.uniform(-9, 2, 300), 1, 1e-250, 1e250]),
                     (lambda x: icossin(x)[0], mp.cos, np.r_[rng.uniform(-10, 10, 300), 0, 10]), (lambda x: icossin(x)[1], mp.sin, np.r_[rng.uniform(-10, 10, 300), 0, -10])]:
        for x in xs:
            I = f(iv(np.array([x]))); count += 1
            if not inside(I, g(mp.mpf(float(x)))) or I.hi[0] - I.lo[0] > 1e-9 * max(1, abs(I.hi[0])): bad.append(('elementary', x))
    for t in rng.uniform(-3.1, 3.1, 300):
        X, Y = float(np.cos(t)), float(np.sin(t)); I = iarg(*pt(X, Y)); count += 1
        if not inside(I, mp.atan2(mp.mpf(Y), mp.mpf(X))): bad.append(('arg', t))
    # the defining integral against the exponential integral formula
    mp.mp.dps = 20
    for m, x in [(0.0, 1.0), (0.4, 0.7), (3.0, 2.0)]:
        a = mp_quad(mp.mpf(m), mp.mpf(x)); b = mp_kernel(mp.mpf(m), mp.mpf(x))[0]; count += 3
        if max(abs(s - t) for s, t in zip(a, b)) > 1e-9: bad.append(('integral', m, x))
    mp.mp.dps = 100; one = lambda B, i: B[i:i + 1]         # Z is of size d^6, so 50 digits are not enough at d = 1e-12
    # enclosures over leaf boxes against the 4x4 determinant at random points of the boxes
    for name in R:
        if name in ('infinity',): continue
        leaf, _ = expand(R[name][0], cert[name]); Jet.second = False
        for i in rng.integers(0, len(leaf), 6 if name.startswith(('strip ', 'outer ')) else 25):
            B = one(leaf, i); s, t = rng.random(2); y0 = float(B[0, 0] + s * (B[0, 1] - B[0, 0])); y1 = float(B[0, 2] + t * (B[0, 3] - B[0, 2])); q0, q1 = mp.mpf(y0), mp.mpf(y1)
            if name == 'strip tiny' or name.startswith('outer tiny'):
                d = mp.mpf(10) ** rng.uniform(-12, -3.01); H = -mp.log(d) + 3
                if name == 'strip tiny': m = q0 * d * H; I = W_tiny(T1, col(B, 0), pt(1)[0] * IV([0.0], [NU1]), con(B, 0, ETA1)).c[0]; val = mp_Z(m, d) / d ** 6 / H ** 2
                else:
                    j = int(name[-1]); m = q0
                    ze = d * H / m if m > 0 else mp.inf
                    if not (B[0, 2] <= ze <= B[0, 3]) or not (NU1 * j / 4 <= 1 / H <= NU1 * (j + 1) / 4): continue
                    I = V_tiny(T1, col(B, 0), col(B, 1), con(B, NU1 * j / 4 * 0.9999, NU1 * (j + 1) / 4 * 1.0001), D1).c[0]; val = mp_Z(m, d) / d ** 4 / m ** 2
            elif name.startswith(('strip', 'outer', 'fold')): I = W_bd(T1, col(B, 0), col(B, 1)).c[0]; val = mp_Z(q0 * q1, q1) / q1 ** 6
            elif name == 'large m': I = W_md(T1, col(B, 0), col(B, 1)).c[0]; val = mp_Z(q0, q1) / q1 ** 4
            else:
                if y0 < 1e-3: continue
                m = q0 ** -4 - 1
                if name == 'scaled tiny': q1 = X0 * mp.mpf(10) ** (-5 * float(t)); ta = -q1 * mp.log(q1); I = V_kx_tiny(T2, col(B, 0), con(B, 0, X0), con(B, 0, TAU0)).c[0]
                elif name.startswith('scaled'): I = V_kx(T2, col(B, 0), col(B, 1)).c[0]
                else: S, De = tail_det(T2, col(B, 0), col(B, 1)); I = S * De
                val = mp_Z(m, q0 * q1) * q0 ** 8 / (1 if name.startswith('far') else q1 ** 4)
            count += 1
            if not inside(I, val): bad.append((name, y0, y1))
            if name.startswith(('strip', 'outer', 'fold')) and 'tiny' not in name: I = W_bd(T1, *pt(y0, y1)).c[0]
            elif name == 'large m': I = W_md(T1, *pt(y0, y1)).c[0]
            elif name.startswith('scaled') and name != 'scaled tiny': I = V_kx(T2, *pt(y0, y1)).c[0]
            elif name == 'strip tiny': H = float(H); I = W_tiny(T1, *pt(y0, 1 / H, float(d) * H)).c[0].pad(1e-13)
            elif name == 'scaled tiny': I = V_kx_tiny(T2, *pt(y0, float(q1), float(ta))).c[0].pad(1e-13)
            else: continue
            count += 1; sharp = max(sharp, float(I.hi[0] - I.lo[0]))         # the same at a point, where the enclosure is narrow
            if not inside(I, val): bad.append((name + ' point', y0, y1))
    # derivatives W_b, W_d, W_bb against 100 digit differences, and the infinity region at sample points
    Jet.second = True; e = mp.mpf(10) ** -12
    for _ in range(20):
        d = float(10 ** rng.uniform(-3, -0.96)); b = float(rng.uniform(0, 3)); f = lambda b, d: mp_Z(b * d, d) / d ** 6; b0, d0 = mp.mpf(b), mp.mpf(d)
        J = W_bd(T1, *[I.pad(1e-9) for I in pt(b, d)]); f0, f1, f2 = f(b0, d0), f(b0 + e, d0), f(b0 - e, d0); count += 3
        for i, y in ((1, (f1 - f2) / (2 * e)), (3, (f1 + f2 - 2 * f0) / e ** 2), (2, (f(b0, d0 + e * d0) - f(b0, d0 - e * d0)) / (2 * e * d0))):
            if not inside(J.c[i].pad(1e-15), y): bad.append(('derivative', i, b, d))
    for _ in range(20):
        k = float(rng.uniform(0.3, 1)); x = float(rng.uniform(10, 40)); S, De = tail_det(T2, *pt(k, 10.0), far=True); count += 1
        if not inside(S * De, mp_Z(mp.mpf(k) ** -4 - 1, mp.mpf(k) * x) * mp.mpf(k) ** 8): bad.append(('infinity', k, x))
    # the two thin margins of the fold bracket: signs and containment
    fine = {}
    for t in ('0.10827090577', '0.10827090580'):
        I = W_bd(T1, *pt(0.33227967), *dec(t)).c[0]; y = mp_Z(mp.mpf(0.33227967) * mp.mpf(t), mp.mpf(t)) / mp.mpf(t) ** 6; fine[t] = mp.nstr(y, 5); count += 1
        if not inside(I, y) or (y > 0) != (t[-1] == '0'): bad.append(('fold margin', t))
    print('W(b_c,d) with 100 digits:', fine)
    # published sample roots of the proposers' note must be sign changes
    for d, m in [(0.108, 0.03496509), (0.108, 0.03687218), (0.05, 0.01248652), (0.05, 0.03030708), (0.001, 0.0002388), (0.001, 0.00175552)]:
        count += 1
        if mp_Z(m - 2e-8, d) * mp_Z(m + 2e-8, d) >= 0: bad.append(('note root', d, m))
    return count, bad, sharp

def main():
    import json, os
    t0 = time.time(); cert = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'certificate.json')); res = {}
    T1, T2 = Table(1, 1.3, NT1), Table(2, 1.0, NT2); reg = Regions(T1, T2); R = reg.R
    assert max(T1.M, T2.M, 1.25) <= MBOUND and max(SL[j + 1] * BMAX[j] for j in range(len(BMAX))) < 0.41 and SL[0] == D1
    assert BT * ETA1 < MMAX and max(SL[j + 1] / SL[j] for j in range(len(BMAX))) < 1.29
    one, two, bad = identities(); res[1] = one and two and bad
    print('determinant = R+R- + 4c^2 L+L-:', one, '| cancelled forms:', two, '| wrong identity rejected:', bad)
    ok, low = {}, {}
    for name, (root, test, drop) in R.items():
        ok[name], n, low[name] = replay(root, test, drop, cert[name])
        if not name.startswith(('strip ', 'outer ')) or 'tiny' in name or not ok[name]: print('region %-14s leaves %6d  smallest certified value %.3g  %s' % (name, n, low[name], ok[name]))
    strips = [n for n in R if n.startswith('strip')]; outers = [n for n in R if n.startswith('outer')]
    print('%d strips: smallest W_bb %.4g, dark tests nonzero, %s' % (len(strips), min(low[n] for n in strips), all(ok[n] for n in strips)))
    # ---- signs on the strip
    Jet.second = False; f = lambda b, d: W_bd(T1, b, d); d = grid(D1, DF1, 300); z = iv(np.zeros(300)); end0 = mean_low(f, z, d)[0]
    nu = grid(0, NU1, 60); eta = IV(np.zeros(60), np.full(60, ETA1)); w0 = W0_tiny(T1, nu, eta).lo; wm = W_tiny(T1, iv(np.full(60, 0.15)), nu, eta).c[0].hi
    neg = np.array(cert['negative']); e = IV(neg[:, 0], np.r_[neg[1:, 0], DF0]); shape = neg[0, 0] == D1 and np.all(e.lo < e.hi) and np.all((neg[:, 1] > 0) & (neg[:, 1] < min(BMAX)))
    nmax = -mean_low(f, IV(neg[:, 1]), e, -1.0)[0]
    print('W(0,d) >= %.3g, W(0,d)/H >= %.3g (tiny d), W(test,d) <= %.3g, W(0.15H,d)/H^2 <= %.3g (tiny d)' % (end0.min(), w0.min(), nmax.max(), wm.max()))
    ends = bool(end0.min() > 0 and w0.min() > 0); negative = bool(shape and nmax.max() < 0 and wm.max() < 0)
    res[2] = all(ok[n] for n in strips + outers) and ends and negative and min(low[n] for n in strips) > up(0.0019)
    # ---- fold
    Jet.second = True; dd = grid(DF0, DF1, 40); o = np.ones(40); bL = W_bd(T1, iv(0 * o), dd).c[1].hi.max(); bR = W_bd(T1, iv(BMAX[-1] * o), dd).c[1].lo.min()
    (dlo, dhi), bc = dec('0.10827090577', '0.10827090580'), 0.33227967; mu = low['strip %d' % (len(BMAX) - 1)]
    a = W_bd(T1, *pt(bc), dlo); b = W_bd(T1, *pt(bc), dhi); gl = float(a.c[0].hi[0]); gh = float(dn(dn(b.c[0].lo - up(up(b.c[1].mag() ** 2) / dn(2 * mu))))[0])
    # thin margins: they must exceed the width of the enclosures, and the audit confirms both signs with 100 digits
    wide = max(float(q.c[0].hi[0] - q.c[0].lo[0]) for q in (a, b)); clear = min(-gl, gh) > wide
    # position of the double root: b = m/d with m = 0.03597625 and 0.03597627 for every d between the two decimals
    D = IV(dlo.lo, dhi.hi); ml, mh = dec('0.03597625', '0.03597627'); s1 = W_bd(T1, ml / D, D).c[1].hi[0]; s2 = W_bd(T1, mh / D, D).c[1].lo[0]
    print('fold: W_b(0,d) <= %.3g, W_b(end,d) >= %.3g, W_d >= %.4g where W_b may vanish' % (bL, bR, low['fold']))
    print('fold: W(b_c,0.10827090577) <= %.3g, min_b W(b,0.10827090580) >= %.3g (enclosure width %.2g), W_b at m = 0.03597625: <= %.3g, at m = 0.03597627: >= %.3g' % (gl, gh, wide, s1, s2))
    last = 'strip %d' % (len(BMAX) - 1)
    res[3] = bool(ok['fold'] and low['fold'] > up(4.3e-5) and ok[last] and ok[last.replace('strip', 'outer')] and bL < 0 and bR > 0 and gl < 0 and gh > 0 and clear and s1 < 0 and s2 > 0 and ends)
    res[4] = all(ok[n] for n in outers + ['scaled tiny', 'large m', 'infinity'] + [n for n in R if n.startswith(('scaled', 'far'))])
    # ---- audit and negative controls
    count, bad, sharp = audit(T1, T2, R, cert); print('audit against mpmath (50 to 100 digits): %d comparisons, %d failures %s, widest point enclosure %.2g' % (count, len(bad), bad[:3], sharp))
    ct, worst, seam = audit_tail(); print('omitted series terms and first derivatives: %d values, largest %.2g (padding %.0e). Series against contour formula at x = 4: %.2g' % (ct, worst, SERPAD, seam))
    if worst > SERPAD / 2 or seam > 1e-25: bad.append('tail')
    ctl = {}; root, test, drop = R['outer 26']; ctl['region with zeros'] = not replay((0.1,) + root[1:], test, drop, cert['outer 26'])[0]
    t = list(cert['scaled 2']); j = max(i for i, q in enumerate(t) if '0' in q); i = t[j].index('0'); t[j] = t[j][:i] + '3' + t[j][i + 1:]; ctl['box dropped inside'] = not replay(*R['scaled 2'], t)[0]
    t = list(cert['scaled 2']); t[-1] = t[-1][1:]; 
    try: replay(*R['scaled 2'], t); ctl['truncated tree'] = False
    except ValueError: ctl['truncated tree'] = True
    t = list(cert['scaled 2']); j = max(i for i, q in enumerate(t) if '0' in q); t[j] = t[j].replace('0', '7', 1)
    try: replay(*R['scaled 2'], t); ctl['unknown digit'] = False
    except ValueError: ctl['unknown digit'] = True
    ctl['negative value past the fold'] = not b.c[0].hi[0] < 0
    ctl['convexity in d'] = not np.all(W_bd(T1, IV(np.zeros(1), np.full(1, 3.0)), *pt(0.108)).c[2].lo > 0)
    print('negative controls (all must be rejected):', ctl); res[5] = not bad and all(ctl.values())
    text = {1: 'the determinant identity and the cancelled forms hold as polynomial identities',
            2: 'for 0 < d <= 0.107: W_bb > 0.0019 and both dark tests nonzero on the strip, W > 0 at both ends and outside, W < 0 inside (gives N = 2)',
            3: 'on [0.107, 0.11] the minimum of W over b increases through zero once, d_* in [0.10827090577, 0.10827090580], double root m in [0.03597625, 0.03597627]',
            4: 'Z > 0 for d >= 0.11 and all m >= 0, and for d <= 0.11 when m >= 0.0394 or m is right of the strip',
            5: 'enclosures contain independent high precision values, and all negative controls are rejected'}
    for n in range(1, 6): print('CLAIM %d: %s  %s' % (n, 'PASS' if res[n] else 'FAIL', text[n]))
    print('time %.0f s' % (time.time() - t0)); return 0 if all(res.values()) else 1
if __name__ == '__main__': sys.exit(main())
