#!/usr/bin/env python3
"""Checker for: exact return of the critical state in every elliptic Bean film.

Run as  python3 -I verify.py  (needs numpy, sympy, mpmath).  Exit code 0 only if every claim passes.
CLAIM 1  the y direction: the comparison function is superharmonic for every a > 1 (exact algebra)
CLAIM 2  the x direction: the corrected comparison function is superharmonic for every a > 1 (exact algebra)
CLAIM 3  the bound on the half spheroid for every a^2 >= 1.94 (outward rounded interval arithmetic)
CLAIM 4  the numbers of the two hand lemmas used by claim 3 (interval arithmetic)
CLAIM 5  independent floating point tests of the order of F = (-Delta)^{1/2} d (evidence, the proof is in proof.md)
CLAIM 6  lattice test of the gap order and of the return criterion (evidence, the proof is in proof.md)
The words "exact" and "interval" are used only for tests that are part of the proof.
"""
import sys, time, random
from fractions import Fraction as Fr
from math import comb
import numpy as np
import sympy as sp
import mpmath as mp

T0 = time.time()
RESULT = {}


def report(n, ok, text):
    RESULT[n] = bool(ok)
    print("CLAIM %d: %s  %s  [%.1f s]" % (n, "PASS" if ok else "FAIL", text, time.time() - T0), flush=True)


# ---------------------------------------------------------------------------------------------------
# exact algebra. sn = sin psi, cs = cos psi, h = support function, C2 = a^2-1, s = signed distance.
# d/dpsi acts by  sn' = cs, cs' = -sn, h' = -C2 sn cs / h  (from h^2 = a^2 cs^2 + sn^2).
# ---------------------------------------------------------------------------------------------------
sn, cs, h, so, co, A, s_ = sp.symbols('sn cs h so co A s', positive=True)      # A = a^2, so = sin om
k, rho, w, B, c_, d_ = sp.symbols('k rho w B c d', positive=True)
C2 = A - 1


def Dp(e): return sp.diff(e, sn) * cs - sp.diff(e, cs) * sn + sp.diff(e, h) * (-C2 * sn * cs / h)
def Ds(e): return sp.diff(e, s_)
def Do(e): return sp.diff(e, so) * co - sp.diff(e, co) * so


def zero(e):
    """True if e vanishes identically on sn^2+cs^2=1, h^2=A cs^2+sn^2, so^2+co^2=1."""
    num = sp.numer(sp.together(e))
    P = sp.Poly(sp.expand(num), h, sn, so)
    out = 0
    for (i, j, m), cf in P.terms():
        out += cf * h**(i % 2) * (A * cs**2 + 1 - cs**2)**(i // 2) * sn**(j % 2) * (1 - cs**2)**(j // 2) * so**(m % 2) * (1 - co**2)**(m // 2)
    return sp.expand(out) == 0


hp = -C2 * sn * cs / h
rc = A / h**3                      # radius of curvature
r = 1 / h - s_                     # distance to the ridge point along the normal
mu = 1 / (rc - s_)
sigma = C2 * sn**2 / h**3
gx, gy = h * cs - hp * sn, h * sn + hp * cs           # foot point
X, ETA = gx - s_ * cs, gy - s_ * sn                   # the point at signed distance s


def lap(F):
    """Laplacian in R^3 in the orthogonal coordinates (s, psi, om), scale factors 1, rc-s, eta."""
    L, v = rc - s_, r * sn
    return (Ds(L * v * Ds(F)) + Dp(v / L * Dp(F)) + Do(L / v * Do(F))) / (L * v)


def claim1():
    ok = []
    ok.append(zero(ETA - r * sn) and zero(X - (r + C2 / h) * cs))                      # normal form of the point
    ok.append(zero(Dp(X) + (rc - s_) * sn) and zero(Dp(ETA) - (rc - s_) * cs))         # dX/dpsi = (rc-s) tau
    ok.append(zero(Ds(X) + cs) and zero(Ds(ETA) + sn))                                 # dX/ds = -n
    ok.append(zero(rc - s_ - (r + sigma)))
    geom = all(ok)
    # d/deta = -sn d/ds + cs mu d/dpsi
    De = lambda F: -sn * Ds(F) + cs * mu * Dp(F)
    reta = De(r)
    muinv = De(1 / mu)
    kap = A / h**2
    a1 = zero(reta - (sn + C2 * sn * cs**2 * mu / h**3))                                # sum of nonnegative terms
    a2 = zero(muinv - (sn + 3 * kap * C2 * sn * cs**2 * mu / h**3))                    # sum of nonnegative terms
    a3 = zero(lap(sn * co) - co * De(mu + 1 / r))                                      # Lap S_y = d_y (mu + 1/r)
    print("   geometry %s, r_eta %s, (1/mu)_eta %s, Laplacian of S_y %s" % (geom, a1, a2, a3))
    # numerical cross-check with a closest point routine that shares nothing with the algebra
    worst = numeric_laplacian('y')
    print("   closest point cross-check: largest normalised Laplacian of S_y on 150 random points %s" % mp.nstr(worst, 4))
    report(1, geom and a1 and a2 and a3 and worst < 0,
           "Lap S_y = d_y(mu+1/r) with mu and 1/r decreasing in y, exact identities for every a>1")


# --- closest point map by bisection, 40 digits
def foot(a, x, e):
    f = lambda m: (x / (a * (1 - m)))**2 + (e / (1 - a * a * m))**2 - 1
    lo, hi = -mp.mpf(10)**6, 1 / a**2
    for _ in range(170):
        m = (lo + hi) / 2
        if f(m) > 0: hi = m
        else: lo = m
    ct, st = x / (a * (1 - lo)), e / (1 - a * a * lo)
    J = mp.sqrt(ct**2 + a * a * st**2)
    return ct / J, a * st / J, lo * a * J                 # cos psi, sin psi, signed distance


CC, DD = Fr(1, 5), Fr(3, 10)


def Sfun(which, a, x, y, z):
    e = mp.sqrt(y * y + z * z)
    c, s, dist = foot(a, x, e)
    if which == 'y': return s * y / e
    if which == 'x': return c
    hh = mp.sqrt(a * a * c * c + s * s)
    rh, kk = 1 - dist * hh, a * a / hh**2 - 1
    return c * (1 - z * z * hh * hh * (mp.mpf(CC.numerator) / CC.denominator - mp.mpf(DD.numerator) / DD.denominator * (1 - rh) / (1 + kk)))


def numeric_laplacian(which, n=150):
    random.seed(7)
    worst = mp.mpf(-10)**9
    with mp.workdps(40):
        while n:
            a = mp.mpf(1 + 10**random.uniform(-2, 1.5))
            if which == 'x': a = mp.sqrt(mp.mpf(random.uniform(1.001, 1.94)))
            x = a * mp.mpf(random.uniform(0.001, 1.6 if which != 'f' else 1))
            e = mp.mpf(10**random.uniform(-2, .5 if which != 'f' else 0)); o = mp.mpf(random.uniform(.01, 1.55))
            if which == 'f' and x * x / a**2 + e * e >= 1: continue
            y, z = e * mp.cos(o), e * mp.sin(o)
            t = mp.mpf(10)**-9 * min(e, x)
            S = lambda *p: Sfun(which, a, *p)
            v0 = S(x, y, z)
            L = (S(x + t, y, z) + S(x - t, y, z) + S(x, y + t, z) + S(x, y - t, z) + S(x, y, z + t) + S(x, y, z - t) - 6 * v0) / t**2
            worst = max(worst, L / v0 * e * e); n -= 1
    return worst


# the polynomials of proof.md (section 4), c_ = gamma = 1/5 and d_ = theta = 3/10, -Lap(S f)/(S h^2) = (P0 + w P1)/(rho (1+k)^2 (k+rho)^3)
P0 = (k + 1) * (2*c_*k**4*rho + 6*c_*k**3*rho**2 + 2*c_*k**3*rho + 6*c_*k**2*rho**3 + 6*c_*k**2*rho**2 + 2*c_*k*rho**4 + 6*c_*k*rho**3
     + 2*c_*rho**4 + 2*d_*k**3*rho**2 - 2*d_*k**3*rho + 6*d_*k**2*rho**3 - 6*d_*k**2*rho**2 + 6*d_*k*rho**4 - 6*d_*k*rho**3 + 2*d_*rho**5
     - 2*d_*rho**4 - 3*k**3*rho + k**3 - 3*k**2*rho + k**2 + 2*k*rho**2 + 2*rho**2)
P1 = -k * rho**2 * (6*B*c_*k**4*rho - 10*B*c_*k**4 - 19*B*c_*k**3*rho - 5*B*c_*k**3 - 18*B*c_*k**2*rho**2 - 17*B*c_*k**2*rho + 5*B*c_*k**2
     - 12*B*c_*k*rho**2 + 8*B*c_*k*rho + 6*B*c_*rho**2 + 30*B*d_*k**3*rho**2 - 55*B*d_*k**3*rho + 20*B*d_*k**3 + 15*B*d_*k**2*rho**3
     - 73*B*d_*k**2*rho**2 + 47*B*d_*k**2*rho - 5*B*d_*k**2 - 45*B*d_*k*rho**3 + 36*B*d_*k*rho**2 - 8*B*d_*k*rho - 6*B*d_*rho**2
     - 15*c_*k**3*rho + 15*c_*k**3 - 6*c_*k**2*rho**2 + 9*c_*k**2*rho + 15*c_*k**2 + 12*c_*k*rho**2 + 24*c_*k*rho + 18*c_*rho**2
     - 5*d_*k**3 - 48*d_*k**2*rho**2 + 62*d_*k**2*rho - 30*d_*k**2 - 30*d_*k*rho**3 + 61*d_*k*rho**2 - 48*d_*k*rho + 30*d_*rho**3 - 36*d_*rho**2)


def identity_Sf():
    """Exact check that -Lap(cs f)/(cs h^2) equals the rational function above, for all c, d."""
    kk = A / h**2 - 1
    v = r * sn
    f = 1 - (v * so * h)**2 * (c_ - d_ * (1 - r * h) / (1 + kk))
    lhs = -lap(cs * f) / (cs * h**2)
    lhs = sp.together(lhs.subs(s_, (1 - rho) / h))
    rhs = ((P0 + w * P1) / (rho * (1 + k)**2 * (k + rho)**3)).subs(w, so**2).subs({k: kk, B: 1 / C2}, simultaneous=True)
    num = sp.numer(sp.together(lhs - rhs))
    P = sp.Poly(sp.expand(num), h, sn, so)
    out = 0
    for (i, j, m), cf in P.terms():
        out += cf * h**(i % 2) * (A * cs**2 + 1 - cs**2)**(i // 2) * sn**(j % 2) * (1 - cs**2)**(j // 2) * so**(m % 2) * (1 - co**2)**(m // 2)
    return sp.expand(out) == 0


x_, y_ = sp.symbols('x y')


def bernstein(e):
    p = sp.Poly(sp.expand(e), x_, y_); m, q = p.degree(x_), p.degree(y_)
    M = [[Fr(0)] * (q + 1) for _ in range(m + 1)]
    for (i, j), cf in p.terms(): M[i][j] = Fr(int(cf.p), int(cf.q))
    return [[sum(Fr(comb(i, a) * comb(j, b), comb(m, a) * comb(q, b)) * M[a][b] for a in range(i + 1) for b in range(j + 1))
             for j in range(q + 1)] for i in range(m + 1)]


def halves(C):
    L, R, t = [], [], [v[:] for v in C]
    while t:
        L.append(t[0]); R.append(t[-1])
        t = [[(p + q) / 2 for p, q in zip(t[i], t[i + 1])] for i in range(len(t) - 1)]
    return L, R[::-1]


def nonneg(e, maxdepth=12):
    """Certify e >= 0 on [0,1]^2 by nonnegative Bernstein coefficients with subdivision (exact rationals)."""
    tr = lambda M: [list(v) for v in zip(*M)]
    st, boxes = [(bernstein(e), 0)], 0
    while st:
        C, dep = st.pop(); boxes += 1
        if min(min(v) for v in C) >= 0: continue
        if min(C[0][0], C[0][-1], C[-1][0], C[-1][-1]) < 0 or dep >= maxdepth: return False, boxes
        for H in halves(C):
            for G in halves(tr(H)): st.append((tr(G), dep + 1))
    return True, boxes


def superharmonic(c, d, verbose=False):
    good = True
    q0 = {c_: sp.Rational(c.numerator, c.denominator), d_: sp.Rational(d.numerator, d.denominator)}
    for name, e in (("w=0", P0), ("w=1, B=0", (P0 + P1).subs(B, 0)), ("w=1, B=1/k", (P0 + P1).subs(B, 1 / k))):
        e = sp.expand(sp.together(sp.expand(e.subs(q0)))); K = sp.Poly(e, k).degree()
        for chart, sb, dv in (("rho<=k<=1", {k: x_, rho: x_ * y_}, x_**2), ("k<=rho<=1", {k: x_ * y_, rho: x_}, x_**2),
                              ("k>=1", {k: 1 / x_, rho: y_}, x_**-K)):
            ok, n = nonneg(sp.expand(sp.expand(e.subs(sb, simultaneous=True)) / dv))
            good &= ok
            if verbose: print("   %-11s %-10s nonnegative: %s (%d boxes)" % (name, chart, ok, n))
            if not good and not verbose: return False
    return good


def claim2():
    ident = identity_Sf()
    print("   identity for -Lap(S f):", ident)
    pos = superharmonic(CC, DD, True)
    # f = 1 : -Lap S = S mu^3 (2 r^2 - 3 k sigma r + sigma^2)/r, nonnegative for all r if 9 k^2 <= 8
    kk = A / h**2 - 1
    idS = zero(-lap(cs) - cs * mu**3 * (2 * r**2 - 3 * kk * sigma * r + sigma**2) / r)
    small = 9 * Fr(94, 100)**2 < 8
    wx, wf = numeric_laplacian('x'), numeric_laplacian('f')
    print("   identity for -Lap S: %s, 9*0.94^2 < 8: %s" % (idS, small))
    print("   closest point cross-check: largest normalised Laplacian %s (S, a^2<=1.94), %s (S f)" % (mp.nstr(wx, 4), mp.nstr(wf, 4)))
    neg1 = superharmonic(Fr(1, 10), DD)                        # too small a correction must fail
    neg2 = superharmonic(Fr(0), Fr(0))                         # no correction must fail for large a
    print("   negative controls (must be False): c=1/10 %s, no correction %s" % (neg1, neg2))
    report(2, ident and pos and idS and small and wx < 0 and wf < 0 and not neg1 and not neg2,
           "S (a^2<=1.94) and S f (every a>1, inside the spheroid) are superharmonic, exact")


# ---------------------------------------------------------------------------------------------------
# interval arithmetic on numpy arrays. + - * / sqrt are correctly rounded (IEEE 754), one step outward
# is enough. sin, cos, atan, asinh come from the math library and get a relative padding of 1e-13.
# ---------------------------------------------------------------------------------------------------
dn = lambda v: np.nextafter(v, -np.inf)
up = lambda v: np.nextafter(v, np.inf)
PAD = 1e-13


class I:
    __slots__ = ("lo", "hi")
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, dtype=float); s.hi = s.lo if hi is None else np.asarray(hi, dtype=float)
    def __neg__(s): return I(-s.hi, -s.lo)
    def __add__(s, o): o = iv(o); return I(dn(s.lo + o.lo), up(s.hi + o.hi))
    __radd__ = __add__
    def __sub__(s, o): return s + (-iv(o))
    def __rsub__(s, o): return iv(o) + (-s)
    def __mul__(s, o):
        o = iv(o); p = (s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi)
        return I(dn(np.minimum(np.minimum(p[0], p[1]), np.minimum(p[2], p[3]))), up(np.maximum(np.maximum(p[0], p[1]), np.maximum(p[2], p[3]))))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = iv(o)
        if not np.all(o.lo > 0): raise ValueError("division by an interval that is not positive")
        return s * I(dn(1.0 / o.hi), up(1.0 / o.lo))
    def __rtruediv__(s, o): return iv(o) / s
    def sq(s):
        a, b = np.abs(s.lo), np.abs(s.hi)
        m = np.where((s.lo <= 0) & (s.hi >= 0), 0.0, np.minimum(a, b)); M = np.maximum(a, b)
        return I(np.maximum(dn(m * m), 0.0), up(M * M))
    def sqrt(s): return I(np.maximum(dn(np.sqrt(np.maximum(s.lo, 0.0))), 0.0), up(np.sqrt(np.maximum(s.hi, 0.0))))


def iv(o): return o if isinstance(o, I) else I(o)
def mono(f, v):
    a, b = f(v.lo), f(v.hi)
    return I(dn(a - PAD * np.abs(a)), up(b + PAD * np.abs(b)))
def iatan(v): return mono(np.arctan, v)
def iasinh(v): return mono(np.arcsinh, v)
def isin(t): a = np.sin(t); return I(a * (1 - PAD), a * (1 + PAD))              # t float array in [0, 1.58]
def icos(t): a = np.cos(t); return I(a - PAD, a + PAD)
IPI = I(dn(np.pi), up(np.pi))
HALFPI = float(up(np.pi / 2))


def test_enclosures():
    rng = np.random.default_rng(5); bad = 0
    with mp.workdps(50):
        t = np.concatenate([10**rng.uniform(-8, 9, 400), -10**rng.uniform(-8, 9, 400), [0.0, 1e-300, 1e300, -1e300]])
        for f, g in ((iatan, mp.atan), (iasinh, mp.asinh)):
            E = f(I(t)); bad += sum(not (mp.mpf(float(l)) <= g(mp.mpf(float(v))) <= mp.mpf(float(u))) for l, u, v in zip(E.lo, E.hi, t))
        t = np.concatenate([rng.uniform(0, HALFPI, 400), 10**rng.uniform(-8, 0, 200), [1e-300, HALFPI]])
        for f, g in ((isin, mp.sin), (icos, mp.cos)):
            E = f(t); bad += sum(not (mp.mpf(float(l)) <= g(mp.mpf(float(v))) <= mp.mpf(float(u))) for l, u, v in zip(E.lo, E.hi, t))
        bad += not (mp.mpf(float(IPI.lo)) < mp.pi < mp.mpf(float(IPI.hi))) or not mp.mpf(HALFPI) > mp.pi / 2
        # interval operations against 50 digits, no tolerance
        u, v = rng.normal(size=(2, 300)) * 10**rng.uniform(-6, 6, (2, 300)); du, dv = np.abs(u) * rng.random(300) * (rng.random(300) < .7), np.abs(v) * rng.random(300) * (rng.random(300) < .7)
        U, V, W = I(u, u + du), I(v, v + dv), I(np.abs(v), np.abs(v) + dv)
        ops = [(U + V, lambda x, y, t: x + y), (U - V, lambda x, y, t: x - y), (U * V, lambda x, y, t: x * y), (U / W, lambda x, y, t: x / t),
               (U.sq(), lambda x, y, t: x * x), (W.sqrt(), lambda x, y, t: mp.sqrt(t)), (-U, lambda x, y, t: -x)]
        for i in range(300):
            for a in (U.lo[i], U.hi[i]):
                for b, c in ((V.lo[i], W.lo[i]), (V.hi[i], W.hi[i])):
                    for E, g in ops: bad += not (mp.mpf(float(E.lo[i])) <= g(mp.mpf(float(a)), mp.mpf(float(b)), mp.mpf(float(c))) <= mp.mpf(float(E.hi[i])))
        # rounding of the cell masses: the closed formulas at 50 digits must lie in the enclosures, no tolerance.
        # Cells of the grids of claim 3 and random cells, near and far, om down to 0.04 and small c0
        gridx = np.concatenate([.1 * np.arange(13), 2.55 * 1.2**np.arange(12)]); gridy = np.concatenate([.12 * np.arange(5), .6 + .05 * np.arange(12)])
        F3 = lambda z, x, e: mp.atan(x * e / (z * mp.sqrt(x * x + e * e + z * z)))
        def F5(z, cc, x, e):
            m, p = x - cc, x + cc
            return F3(z, m, e) + F3(z, p, e) - z / cc * (mp.asinh(e / mp.sqrt(m * m + z * z)) - mp.asinh(e / mp.sqrt(p * p + z * z)))
        for j in range(400):
            om, c0 = float(10**rng.uniform(-1.39, .19)), float(10**rng.uniform(-2.5, 0))
            if j % 2: i1, i2 = rng.integers(0, len(gridx) - 1), rng.integers(0, len(gridy) - 1); q, e = gridx[i1:i1 + 2], gridy[i2:i2 + 2]
            else: q, e = np.sort(10**rng.uniform(-3, 2.8, 2)), np.sort(10**rng.uniform(-3, 1.6, 2))
            E1 = mass3(np.array([om]), q[:1], q[1:], e[:1], e[1:]); E2 = mass5(np.array([c0]), np.array([om]), q, e)
            C, Z, cc = mp.cos(mp.mpf(om)), mp.sin(mp.mpf(om)), mp.mpf(c0)
            for G, E in ((lambda x, y: F3(Z, x, y), E1), (lambda x, y: F5(Z, cc, x, y), E2)):
                v = sum(sx * sy * G(mp.mpf(float(q[a])), mp.mpf(float(e[b])) + sg * C) for a, sx in ((0, -1), (1, 1)) for b, sy in ((0, -1), (1, 1)) for sg in (1, -1)) / (2 * mp.pi)
                bad += not (mp.mpf(float(E.lo.ravel()[0])) <= v <= mp.mpf(float(E.hi.ravel()[0])))
        # the closed formulas themselves against numerical quadrature of the kernels, including cells close to the pole
        for _ in range(12):
            om = float(10**rng.uniform(-1.3, .19)); c0 = float(rng.uniform(.01, 1)); q = np.sort(rng.uniform(0, 3, 2)); e = np.sort(rng.uniform(0, 1.2, 2))
            E1 = mass3(np.array([om]), np.array([q[0]]), np.array([q[1]]), np.array([e[0]]), np.array([e[1]]))
            E2 = mass5(np.array([c0]), np.array([om]), q, e)
            C, Z = mp.cos(mp.mpf(om)), mp.sin(mp.mpf(om))
            ker = lambda u, v: Z / (2 * mp.pi) * ((u * u + (v - C)**2 + Z * Z)**-1.5 + (u * u + (v + C)**2 + Z * Z)**-1.5)
            mp.mp.dps = 20
            cut = lambda lo, hi, m: [lo, m, hi] if lo < m < hi else [lo, hi]
            v1 = mp.quad(ker, [q[0], q[1]], cut(e[0], e[1], float(C)))
            v2 = mp.quad(lambda X_, v: X_ * (ker(X_ - c0, v) - ker(X_ + c0, v)) / c0, cut(q[0], q[1], c0), cut(e[0], e[1], float(C)))
            mp.mp.dps = 50
            for v, E in ((v1, E1), (v2, E2)):
                l, u = float(E.lo.ravel()[0]), float(E.hi.ravel()[0])
                bad += not (l - 1e-7 <= v <= u + 1e-7) or u - l > 1e-9
    return bad


# --- cell masses of the Poisson kernel seen from (0, cos om, sin om), both signs of zeta together.
# Scaled coordinates of proof.md, section 5.2: x = x0 + D xi, y = D zeta. (eta in claims 1 and 2 is the rotation radius.)
def mass3(om, x1, x2, y1, y2):
    c, z = icos(om), isin(om)
    c, z = I(c.lo[:, None], c.hi[:, None]), I(z.lo[:, None], z.hi[:, None])
    def F(x, e): return iatan(x * e / (z * (x.sq() + e.sq() + z.sq()).sqrt()))
    tot = I(0.0)
    for a, b in ((I(y1) - c, I(y2) - c), (I(y1) + c, I(y2) + c)):
        tot = tot + (F(I(x2), b) - F(I(x1), b) - F(I(x2), a) + F(I(x1), a))
    return tot / (2 * IPI)


def mass5(c0, om, xe, ye):
    """Integral of X [w(X-c0)-w(X+c0)]/c0 over the cells of the grid xe x ye, both signs of zeta."""
    ex = lambda v: I(v.lo[:, None, None], v.hi[:, None, None])
    c, z, cc = ex(icos(om)), ex(isin(om)), I(c0[:, None, None])
    X_, Y_ = I(xe[None, :, None]), I(ye[None, None, :])
    m, p = X_ - cc, X_ + cc
    def F(e):
        t = iasinh(e / (m.sq() + z.sq()).sqrt()) - iasinh(e / (p.sq() + z.sq()).sqrt())
        return iatan(e * m / (z * (m.sq() + e.sq() + z.sq()).sqrt())) + iatan(e * p / (z * (p.sq() + e.sq() + z.sq()).sqrt())) - (z / cc) * t
    T = F(Y_ - c) + F(Y_ + c)
    g = lambda q, a, b: I(q.lo[:, a, b], q.hi[:, a, b])
    a, b = slice(1, None), slice(None, -1)
    D = (g(T, slice(None), slice(None)))
    D = I(T.lo[:, 1:, 1:], T.hi[:, 1:, 1:]) - I(T.lo[:, :-1, 1:], T.hi[:, :-1, 1:]) - I(T.lo[:, 1:, :-1], T.hi[:, 1:, :-1]) + I(T.lo[:, :-1, :-1], T.hi[:, :-1, :-1])
    D = D / (2 * IPI)
    return I(D.lo.reshape(len(c0), -1), D.hi.reshape(len(c0), -1))


def upsum(M, q):
    """Upper bound of M @ q for nonnegative arrays: n rounding errors of relative size 2^-53 each."""
    n = M.shape[-1]
    return (M @ q) * (1 + 4 * (n + 2) * 2.0**-53)


BMAX = 1.0639                      # >= 1/0.94, that is a^2 >= 1.94
REFINE, LIMIT = 0.995, 0.999       # boxes are split until the quotient is below REFINE, the claim needs only LIMIT
EPS0 = 0.005                       # regions I and II start here. The corner lemma (claim 4) covers B, nu <= 0.0051, so the zones overlap
NUFAC = 1.2886                     # nu >= NUFAC (1+B) is settled by the half plane lemma


def omega_grid(w0, step):
    """Cells [lo,hi] with centre g covering [w0, pi/2], |om-g| <= step*sin(g)."""
    lo, out = w0, []
    while lo < HALFPI:
        g = lo + step * np.sin(lo) * 0.999
        hi = g + step * np.sin(g) * 0.999
        g = min(g, HALFPI)
        assert max(g - lo, min(hi, HALFPI) - g) <= step * np.sin(g) * (1 - 1e-9)
        out.append((lo, g, min(hi, HALFPI))); lo = hi
    return [np.array(v) for v in zip(*out)]


def target(om_hi, C=float(CC)):
    """Lower bound of 1 - (1/5) sin^2(om) for om <= om_hi."""
    return dn(1 - up(C * (1 + 1e-15) * up(isin(om_hi).hi)**2 * (1 + 1e-15)))


class RegionI:
    """nu >= B.  3D Poisson kernel, coordinate xi = (x'-x0)/D."""
    def __init__(s, w0=0.05, step=0.03):
        xp = np.concatenate([np.arange(9) * .05, .5 + .1 * np.arange(16), 2.2 * 1.15**np.arange(40)])
        xe = np.unique(np.concatenate([-xp, xp]))
        ye = np.concatenate([.1 * np.arange(6), .6 + .05 * np.arange(8), [1.0, 1.01, 1.02, 1.04, 1.07], 1.1 * 1.12**np.arange(34)])
        s.XM, s.YM = xe[-1], ye[-1]
        assert s.XM > 500 and s.YM**2 > 1 + 2 * 1.289 * 500
        g = lambda u, v: np.meshgrid(u, v, indexing='ij')
        (a, c), (b, d) = g(xe[:-1], ye[:-1]), g(xe[1:], ye[1:])
        s.x1, s.x2, s.y1, s.y2 = a.ravel(), b.ravel(), c.ravel(), d.ravel()
        s.w0, s.H = w0, float((I(1 + step) / I(1 - step).sq()).hi * (1 + 1e-12))
        s.lo, s.g, s.hi = omega_grid(w0, step)
        s.W = np.maximum(mass3(s.g, s.x1, s.x2, s.y1, s.y2).hi, 0)
        s.tgt = target(s.hi); s.tgt0 = float(target(np.array(w0)))
        s.half = (I(.5) + I(s.hi) / IPI).hi; s.half0 = float((I(.5) + I(w0) / IPI).hi)
        s.near = [(np.maximum(np.abs(s.x1), np.abs(s.x2)) <= t + 1e-6) & (s.y1 >= 1 - t - 1e-6) for t in (.1, .2, .3, .4)]
        s.Wf = [np.where(n, 0, s.W) for n in s.near]
        # om in (0,w0]: kernel <= sin(w0)/(2 pi dist^3), dist from {0} x [cos w0, 1] (and its mirror image)
        dx = np.maximum(0, np.maximum(s.x1, -s.x2)); cw = np.cos(w0) - 1e-12
        dy = np.maximum(0, np.maximum(s.y1 - 1, cw - s.y2)); Ar = (s.x2 - s.x1) * (s.y2 - s.y1)
        with np.errstate(divide='ignore'):
            s.far0 = (1 + 1e-9) * np.sin(w0) / (2 * np.pi) * Ar * ((dx**2 + dy**2)**-1.5 + (dx**2 + (s.y1 + cw)**2)**-1.5)
        s.Wf0 = []
        for n in s.near:
            v = np.where(n, 0, s.far0); assert np.all(np.isfinite(v)); s.Wf0.append(v)

    def q(s, B1, B2, n1, n2):
        """Upper bound of p-bar/p_N on every cell for all (B,nu) in the box with nu >= B."""
        Bi, nu, x, y = I(B1, B2), I(n1, n2), I(s.x1, s.x2), I(s.y1, s.y2)
        be = 1 + Bi; RN = (be.sq() + nu.sq()).sqrt(); pos = s.x1 >= 0
        inc = 2 * nu * x + Bi * x.sq()
        inc_hi = np.where(pos, inc.hi, np.minimum(inc.hi, (nu * x).hi))          # xi<0, u>=0, nu>=B: 2nu+B xi >= nu
        inc_lo = np.where(pos, inc.lo, np.minimum(inc.lo, 0))
        dead = dn(s.y1 * s.y1) > (1 - I(inc_lo, np.maximum(inc_lo, inc_hi)) / be).hi
        d1 = (1 - nu.sq() / be - I(inc_hi)).sqrt() + Bi * y
        u = nu + Bi * x; u = I(np.maximum(u.lo, 0), np.maximum(u.hi, 0))
        d2 = (u.sq() + (be * y).sq()).sqrt()
        ratio = I(dn(B1 / n2), min(1.0, float(up(B2 / n1))) if n1 > 0 else 1.0)
        num = 1 + ratio * x
        den = np.maximum(d1.lo, d2.lo)
        with np.errstate(divide='ignore'):
            v = np.minimum(up(up(np.maximum(num.hi, 0) * RN.hi) / den), up(RN.hi / n1) if n1 > 0 else np.inf)
        return np.where(dead | (num.hi <= 0), 0.0, v), float(RN.hi)

    def bound(s, *box):
        q, RN = s.q(*box); tail = up(RN / 499.0) * (1 + 1e-12)
        v = s.H * (upsum(s.W, q) + tail); v0 = np.inf
        for n, wf, wf0 in zip(s.near, s.Wf, s.Wf0):
            m = q[n].max()
            v = np.minimum(v, m * s.half + s.H * (upsum(wf, q) + tail))
            v0 = min(v0, m * s.half0 + upsum(wf0, q) + tail)
        return max(float((v / s.tgt).max()), float(v0 / s.tgt0)) * (1 + 1e-12)

    def run(s, limit=1.0, maxbox=20000, cap=None):
        cap = limit if cap is None else cap
        st = [(a, b, c, d) for a, b in ((0, .005), (.005, .02), (.02, .1), (.1, .3), (.3, .6), (.6, BMAX))
              for c, d in ((EPS0, .02), (.02, .1), (.1, .4), (.4, .9), (.9, 1.5), (1.5, 2.66))]
        assert 2.66 > NUFAC * (1 + BMAX)
        n, worst = 0, 0.0
        while st:
            B1, B2, n1, n2 = st.pop()
            if n2 < B1 or n1 > NUFAC * (1 + B2) + 1e-9: continue
            n += 1; b = s.bound(B1, B2, n1, n2)
            if b < limit: worst = max(worst, b); continue
            if n > maxbox: return False, n, b
            if b < cap and max((B2 - B1) / (.05 + B1), (n2 - n1) / (.05 + n1)) < 2e-3: worst = max(worst, b); continue
            r1, r2 = (B2 - B1) / (.05 + B1), (n2 - n1) / (.05 + n1)
            if max(r1, r2) < 1e-3: return False, n, b
            if r1 > r2: m = (B1 + B2) / 2; st += [(B1, m, n1, n2), (m, B2, n1, n2)]
            else: m = (n1 + n2) / 2; st += [(B1, B2, n1, m), (B1, B2, m, n2)]
        return True, n, worst


class RegionII:
    """nu = c0 B with 0 < c0 <= 1.  Odd kernel, coordinate X = x'/D."""
    def __init__(s, ca, cz, w0=0.04, step=0.03):
        s.ca, s.cz, s.w0 = ca, cz, w0
        xe = np.concatenate([.1 * np.arange(13), 1.35 + .15 * np.arange(8), 2.55 * 1.2**np.arange(12)])
        ye = np.concatenate([.12 * np.arange(5), .6 + .05 * np.arange(8), [1.0, 1.03, 1.07, 1.12, 1.18, 1.25]])
        # inside Omega X^2 <= beta/B + c0^2 = 1 + 1/B + c0^2 and zeta^2 <= 1 + c0^2 B/beta
        assert xe[-1]**2 > 1 / EPS0 + 2.001 and 1.25**2 > 1 + BMAX / (1 + BMAX)
        (a, c), (b, d) = np.meshgrid(xe[:-1], ye[:-1], indexing='ij'), np.meshgrid(xe[1:], ye[1:], indexing='ij')
        s.x1, s.x2, s.y1, s.y2 = a.ravel(), b.ravel(), c.ravel(), d.ravel()
        s.H = float((I(1 + step) / I(1 - step).sq().sq()).hi * (1 + 1e-12)); q = step / np.sqrt(2) * (1 - 1e-9)
        lo, g, hi = omega_grid(w0, q); C, G, HI = [], [], []
        for gg, hh in zip(g, hi):
            n = int(np.ceil((cz - ca) / (2 * q * np.sin(gg) * .999)))
            assert (cz - ca) / (2 * n) <= q * np.sin(gg)
            C.append(ca + (np.arange(n) + .5) * (cz - ca) / n); G.append(np.full(n, gg)); HI.append(np.full(n, hh))
        s.C, s.G, s.hi = map(np.concatenate, (C, G, HI))
        s.W = np.vstack([np.maximum(mass5(s.C[i:i + 300], s.G[i:i + 300], xe, ye).hi, 0) for i in range(0, len(s.C), 300)])
        s.tgt = target(s.hi); s.tgt0 = float(target(np.array(w0)))
        s.half = (I(.5) + I(s.hi) / IPI).hi; s.half0 = float((I(.5) + I(w0) / IPI).hi)
        s.near = [(s.x1 >= ca - t - 1e-6) & (s.x2 <= cz + t + 1e-6) & (s.y1 >= 1 - t - 1e-6) for t in (.1, .2, .3)]
        s.Wf = [np.where(n, 0, s.W) for n in s.near]
        dx = np.maximum(0, np.maximum(s.x1 - cz, ca - s.x2)); cw = np.cos(w0) - 1e-12
        dy = np.maximum(0, np.maximum(s.y1 - 1, cw - s.y2)); Ar = (s.x2 - s.x1) * (s.y2 - s.y1)
        with np.errstate(divide='ignore', invalid='ignore'):
            ker = lambda D2: np.minimum(6 * s.x2**2 * D2**-2.5, (s.x2 / ca if ca > 0 else np.inf) * D2**-1.5)
            far = (1 + 1e-9) * np.sin(w0) / (2 * np.pi) * Ar * (ker(dx**2 + dy**2) + ker(dx**2 + (s.y1 + cw)**2))
        s.Wf0 = []
        for n in s.near:
            v = np.where(n, 0, far); assert np.all(np.isfinite(v)); s.Wf0.append(v)

    def q(s, B1, B2):
        Bi, c, x, y = I(B1, B2), I(s.ca, s.cz), I(s.x1, s.x2), I(s.y1, s.y2)
        be = 1 + Bi; bb = I(dn(dn(B1) / up(1 + B1)), up(up(B2) / dn(1 + B2)))     # B/(1+B) is increasing
        RN = (be.sq() + (Bi * c).sq()).sqrt()
        dead = dn(s.y1 * s.y1) > (1 + bb * (c.sq() - x.sq())).hi
        d1 = (1 + c.sq() * bb - Bi * x.sq()).sqrt() + Bi * y
        d2 = ((Bi * x).sq() + (be * y).sq()).sqrt()
        with np.errstate(divide='ignore'):
            return np.where(dead, 0.0, up(RN.hi / np.maximum(d1.lo, d2.lo)))

    def bound(s, B1, B2):
        q = s.q(B1, B2); assert np.all(np.isfinite(q))
        v = s.H * upsum(s.W, q); v0 = np.inf
        for n, wf, wf0 in zip(s.near, s.Wf, s.Wf0):
            m = q[n].max(); v = np.minimum(v, m * s.half + s.H * upsum(wf, q)); v0 = min(v0, m * s.half0 + upsum(wf0, q))
        return max(float((v / s.tgt).max()), float(v0 / s.tgt0)) * (1 + 1e-12)

    def run(s, limit=1.0, cap=None):
        cap = limit if cap is None else cap
        st, n, worst = [(EPS0, .03), (.03, .1), (.1, .3), (.3, .6), (.6, BMAX)], 0, 0.0
        while st:
            B1, B2 = st.pop(); n += 1; b = s.bound(B1, B2)
            if b < limit: worst = max(worst, b); continue
            if B2 - B1 < 2e-4:
                if b < cap: worst = max(worst, b); continue
                return False, n, b
            st += [(B1, (B1 + B2) / 2), ((B1 + B2) / 2, B2)]
        return True, n, worst


def majorant_test(R, n=60, m=400):
    """Floating point guard against transcription errors: the cell values of q dominate the true p(Y)/p_N."""
    rng = np.random.default_rng(3); viol, best = 0, 0.0
    for _ in range(n):
        B0 = float(10**rng.uniform(-2.2, np.log10(BMAX))); a = np.sqrt((1 + B0) / B0)
        nu = float(rng.uniform(max(B0, EPS0), NUFAC * (1 + B0)) if rng.random() < .7 else 10**rng.uniform(np.log10(max(B0, .0051)), .1))
        if nu < B0: continue
        D = 1 / np.sqrt(1 + nu**2 / (B0 * (1 + B0))); x0 = nu * D / B0; pN = nu / np.hypot(1 + B0, nu)
        q, _ = R.q(B0, B0 * (1 + 1e-9), nu, nu * (1 + 1e-9))
        i = rng.integers(0, len(q), m); xi = R.x1[i] + rng.random(m) * (R.x2[i] - R.x1[i]); et = R.y1[i] + rng.random(m) * (R.y2[i] - R.y1[i])
        X_, Y_ = x0 + D * xi, D * et; ins = (X_ > 0) & ((X_ / a)**2 + Y_**2 < 1)
        if not ins.any(): continue
        p = normal_np(a, X_[ins], np.maximum(Y_[ins], 1e-12))[0] / pN
        viol += int((p > q[i][ins] * (1 + 1e-9)).sum()); best = max(best, float((p / q[i][ins]).max()))
    return viol, best


def majorant_test2(S, n=40, m=400):
    rng = np.random.default_rng(4); viol, best = 0, 0.0
    for _ in range(n):
        B0 = float(10**rng.uniform(np.log10(EPS0), np.log10(BMAX))); a = np.sqrt((1 + B0) / B0); c0 = rng.uniform(S.ca + 1e-6, S.cz); nu = c0 * B0
        D = 1 / np.sqrt(1 + nu**2 / (B0 * (1 + B0))); pN = nu / np.hypot(1 + B0, nu); q = S.q(B0, B0 * (1 + 1e-9))
        i = rng.integers(0, len(q), m); X_ = S.x1[i] + rng.random(m) * (S.x2[i] - S.x1[i]); et = S.y1[i] + rng.random(m) * (S.y2[i] - S.y1[i])
        ins = ((D * X_ / a)**2 + (D * et)**2 < 1) & (X_ > 1e-9)
        if not ins.any(): continue
        p = normal_np(a, D * X_[ins], np.maximum(D * et[ins], 1e-12))[0] / pN * c0 / X_[ins]
        viol += int((p > q[i][ins] * (1 + 1e-9)).sum()); best = max(best, float((p / q[i][ins]).max()))
    return viol, best


def claim3():
    bad = test_enclosures()
    print("   interval operations, library functions and cell masses against 50 digit arithmetic without tolerance, mass formulas against quadrature: %d failures" % bad)
    R = RegionI(); okI, n, wI = R.run(REFINE, cap=LIMIT)
    print("   region I  (nu>=B): %s, %d parameter boxes, %d angles, %d cells, largest ratio %.4f" % (okI, n, len(R.g), len(R.x1), wI))
    maj = [majorant_test(R)]
    okII = True; wII = 0; tot = 0; pts = 0
    for i in range(8):
        S = RegionII(i / 8, (i + 1) / 8); o, n, b = S.run(REFINE, cap=LIMIT); okII &= o; wII = max(wII, b); tot += n; pts += len(S.C); maj.append(majorant_test2(S))
    print("   region II (nu<=B): %s, %d parameter boxes, %d kernel points, largest ratio %.4f" % (okII, tot, pts, wII))
    nv = sum(v for v, _ in maj); print("   guard: cell majorant against the true gradient at random points, violations %d, largest quotient %.4f" % (nv, max(b for _, b in maj)))
    # negative control: P = 0.5 cos psi nearly everywhere, so the demand P <= 0.45 cos psi must fail
    v = R.tgt.copy(), R.tgt0; R.tgt = R.tgt * 0 + .45; R.tgt0 = .45
    neg = R.run(1.0, 300)[0]; R.tgt, R.tgt0 = v
    print("   negative control, demand P <= 0.45 cos psi certified (must be False): %s" % neg)
    report(3, bad == 0 and nv == 0 and okI and okII and max(wI, wII) < LIMIT and not neg,
           "P <= cos(psi)(1-(1/5)sin^2(om)) on the half spheroid, a^2>=1.94, outside corner and half plane zones, quotient of bound and target below 0.999, interval arithmetic")


def claim4():
    mp.iv.dps = 30; J = mp.iv.mpf
    pi = mp.iv.pi
    # half plane lemma at cos psi = 0.79: 1/2 + psi/pi <= cos psi (1 - sin^2 psi/5)
    c = J('0.79'); psi = J([mp.mpf('0.6599'), mp.mpf('0.6600')])
    inside = mp.iv.cos(J('0.6599')).a > c.b and mp.iv.cos(J('0.6600')).b < c.a          # arccos 0.79 in [0.6599,0.6600]
    lhs, rhs = J('0.5') + psi / pi, c * (1 - (1 - c**2) / 5)
    hp_ok = inside and lhs.b < mp.mpf('0.7101') and rhs.a > mp.mpf('0.7306')
    nf = J(repr(NUFAC)); thr = nf / mp.iv.sqrt(1 + nf**2); thr_ok = thr.a >= mp.mpf('0.79')
    print("   half plane lemma: %.5f < %.5f: %s, threshold cos psi >= 0.79: %s" % (lhs.b, rhs.a, hp_ok, thr_ok))
    # corner lemma, e = 0.0051, larger than the float EPS0 where the boxes of claim 3 start
    e = J('0.0051'); overlap = mp.mpf(EPS0) < e.a; RN = mp.iv.sqrt((1 + e)**2 + e**2)
    qn = RN / mp.iv.sqrt(1 - 10 * e - 25 * e - e**2)
    m = mp.iv.sqrt(1 + 10 * e)
    om = J('0.16'); m1 = J('0.5') + om / pi                                              # om <= 0.16
    tt = 2 * m * mp.iv.sin(om) / (10 * e)
    at = J([mp.atan(tt.a) - mp.mpf(10)**-12, mp.atan(tt.b) + mp.mpf(10)**-12])
    m2 = 1 - at / pi                                                                      # om >= 0.16
    near = qn * max(m1.b, m2.b)
    farA = RN / mp.iv.sqrt(J('0.5') - e**2) * 6 / pi * (J(1) / 50 + e / 5)
    fB1 = 4 * e * (1 + mp.iv.log(2 / e) / 2); fB2 = 64 * e**2 * (1 + mp.iv.log(1 / e))
    farB = RN * 3 / pi * max(fB1.b, fB2.b)
    tot = near + farA + farB
    print("   corner lemma: near %.4f, far A %.4f, far B %.4f, total %.4f < 0.8, overlap with the boxes of claim 3: %s" % (near.b, farA.b, farB.b, tot.b, overlap))
    ok = overlap and near.b <= mp.mpf('0.6110') and farA.b <= mp.mpf('0.0571') and farB.b <= mp.mpf('0.0781') and tot.b < mp.mpf('0.747')
    report(4, hp_ok and thr_ok and ok, "half plane lemma (cos psi>=0.79) and corner lemma (B,nu<=0.0051): total below 0.747 < 0.8, interval arithmetic")


# ---------------------------------------------------------------------------------------------------
# independent floating point evidence
# ---------------------------------------------------------------------------------------------------
GX, GW = np.polynomial.legendre.leggauss(12)


def dist_np(a, x, y):
    x, y = np.abs(x) + 1e-300, np.abs(y) + 1e-300
    out = (x / a)**2 + y**2 >= 1
    lo, hi = np.zeros_like(x), np.full_like(x, 1 / a**2)
    for _ in range(60):
        m = (lo + hi) / 2; f = (x / (a * (1 - m)))**2 + (y / np.maximum(1 - a * a * m, 1e-300))**2 > 1
        hi = np.where(f, m, hi); lo = np.where(f, lo, m)
    ct = np.minimum(x / (a * (1 - lo)), 1); st = np.sqrt(1 - ct**2)
    return np.where(out, 0, np.hypot(x - a * ct, y - st))


def F_polar(a, x, y, nt=240):
    """F = (1/2pi) int dtheta int_0^inf (d(X)-d(X+r e))/r^2 dr by symmetric second differences."""
    th = (np.arange(nt) + .5) * np.pi / nt; c, s = np.cos(th)[:, None], np.sin(th)[:, None]
    d0 = float(dist_np(a, np.array([x]), np.array([y]))[0])
    def edge(sg):
        A_ = (c / a)**2 + s**2; B_ = sg * (x * c / a**2 + y * s); C_ = (x / a)**2 + y * y - 1
        return (-B_ + np.sqrt(B_ * B_ - A_ * C_)) / A_
    e1, e2 = edge(1), edge(-1); rid1 = np.where(s != 0, -y / s, 0); rid = np.clip(np.abs(rid1), 0, np.maximum(e1, e2))
    br = np.sort(np.concatenate([np.zeros_like(e1), np.minimum(e1, e2), np.maximum(e1, e2), rid], axis=1), axis=1)
    tot = 2 * d0 / br[:, -1:]
    I_ = tot.sum()
    for i in range(3):
        l, r_ = br[:, i:i + 1], br[:, i + 1:i + 2]
        for j in range(5):
            p, q = l + (r_ - l) * (j / 5)**2, l + (r_ - l) * ((j + 1) / 5)**2
            t = (p + q) / 2 + (q - p) / 2 * GX; wt = (q - p) / 2 * GW
            g = 2 * d0 - dist_np(a, x + t * c, y + t * s) - dist_np(a, x - t * c, y - t * s)
            I_ += (g / np.maximum(t, 1e-12)**2 * wt).sum()
    return I_ * np.pi / nt / (2 * np.pi)


def extension(a, x0, y0, z, comp, n=720, panels=12):
    """Harmonic extension of -d_x (comp 0) or -d_y (comp 1) at (x0,y0,z), polar coordinates about (x0,y0), rho = z tan(phi)."""
    th = (np.arange(n) + .5) * 2 * np.pi / n; c, s = np.cos(th)[:, None], np.sin(th)[:, None]
    A_, B_, C_ = (c / a)**2 + s**2, x0 * c / a**2 + y0 * s, min((x0 / a)**2 + y0 * y0 - 1, 0)
    R = np.maximum((-B_ + np.sqrt(np.maximum(B_ * B_ - A_ * C_, 0))) / A_, 0)
    end, rid = np.arctan(R / z), np.arctan(np.clip(-y0 / s, 0, R) / z); tot = 0
    for l, q in ((0 * end, rid), (rid, end)):
        for j in range(panels):
            u, v = l + (q - l) * j / panels, l + (q - l) * (j + 1) / panels
            ph = (u + v) / 2 + (v - u) / 2 * GX; wt = (v - u) / 2 * GW; X_, Y_ = x0 + z * np.tan(ph) * c, y0 + z * np.tan(ph) * s
            tot += (np.sin(ph) * normal_np(a, X_, Y_)[comp] * wt).sum()
    return tot / n


def normal_np(a, x, y):
    """(-d_x, -d_y) by the closest point, floating point."""
    ax, ay = np.abs(x) + 1e-300, np.abs(y) + 1e-300; lo, hi = np.zeros_like(ax), np.full_like(ax, 1 / a**2)
    for _ in range(55):
        m = (lo + hi) / 2; f = (ax / (a * (1 - m)))**2 + (ay / np.maximum(1 - a * a * m, 1e-300))**2 > 1
        hi = np.where(f, m, hi); lo = np.where(f, lo, m)
    ct = np.minimum(ax / (a * (1 - lo)), 1); st = np.sqrt(1 - ct**2); J_ = np.hypot(ct, a * st)
    return np.sign(x) * ct / J_, np.sign(y) * a * st / J_


def claim5():
    rng = np.random.default_rng(11); bad = 0; n = 0; mx = my = -9.0
    for a in (1.05, 1.3, 1.7, 2.5, 5.0, 12.0):
        for _ in range(9):
            x, y = a * rng.uniform(.03, .95), rng.uniform(.04, .95)
            if (x / a)**2 + y * y > .9: continue
            f0, fx, fy = F_polar(a, x, y), F_polar(a, .8 * x, y), F_polar(a, x, .8 * y)
            sx, sy = (f0 - fx) / (.2 * x) / x * a * a, (f0 - fy) / (.2 * y) / y
            mx, my = max(mx, sx), max(my, sy); bad += (sx >= 0) + (sy >= 0); n += 1
    print("   F by polar second differences: %d points, violations %d, largest a^2 dF/dx/x %.3f, largest dF/dy/y %.3f" % (n, bad, mx, my))
    ww = [0.0, 0.0]; m = 0
    while m < 160:
        a = 1 + 10**rng.uniform(-1.5, 1.5); x, y, z = a * rng.uniform(.01, .99), rng.uniform(.01, .99), rng.uniform(.02, .99)
        if (x / a)**2 + y * y + z * z >= 1: continue
        m += 1
        P, Q = extension(a, x, y, z, 0), extension(a, x, y, z, 1)
        Sx = float(Sfun('f' if a * a > 1.94 else 'x', mp.mpf(a), mp.mpf(x), mp.mpf(y), mp.mpf(z))); Sy = float(Sfun('y', mp.mpf(a), mp.mpf(x), mp.mpf(y), mp.mpf(z)))
        ww = [max(ww[0], P / Sx), max(ww[1], Q / Sy)]
    conv = max(abs(extension(a, .5 * a, .3, z, i) - extension(a, .5 * a, .3, z, i, 1440, 24)) for a in (1.3, 4.0, 20.0) for z in (.05, .5) for i in (0, 1))
    sf = 0.0
    for a in (1.4, 2, 5, 50):
        for t in (.02, .2, .7, 1.2, 1.5):
            for o in (.1, .5, 1.5):
                J_ = np.hypot(a * np.sin(t), np.cos(t)); sf = max(sf, extension(a, a * np.cos(t), np.sin(t) * np.cos(o), np.sin(t) * np.sin(o), 0) * J_ / np.cos(t))
    print("   extensions at %d random points inside the spheroid: largest P/(S f) %.4f, largest P~/S_y %.4f, on the surface P/S %.4f, step halving error %.0e" % (m, ww[0], ww[1], sf, conv))
    report(5, bad == 0 and max(ww) < 1 and sf < .51 and conv < 1e-3, "sampled values of F do not increase in |x| and |y|, sampled extensions stay below the comparison functions (floating point)")


def lattice(a, n):
    """Obstacle problems on the lattice (1/n)Z^2 (shifted by half a step) with the kernel 1/(2 pi |X-Y|^3)."""
    hh = 1.0 / n; nx, ny = int(np.ceil(a * n)), n
    gx_, gy_ = (np.arange(-nx, nx) + .5) * hh, (np.arange(-ny, ny) + .5) * hh
    XX, YY = [v.ravel() for v in np.meshgrid(gx_, gy_, indexing='ij')]; ins = (XX / a)**2 + YY**2 < 1; XX, YY = XX[ins], YY[ins]
    R2 = (XX[:, None] - XX)**2 + (YY[:, None] - YY)**2; np.fill_diagonal(R2, 1); M = -hh**2 / (2 * np.pi) * R2**-1.5
    np.fill_diagonal(M, 9.0336216831 / (2 * np.pi * hh))
    return XX, YY, dist_np(a, XX, YY), M, hh


def solve(M, d, s):
    """min |v|^2/2 - s sum v over v<=d by the primal-dual active set method (M is an M-matrix)."""
    act = np.zeros(len(d), bool); v = d.copy()
    for _ in range(100):
        v = d.copy(); f = ~act
        if f.any(): v[f] = np.linalg.solve(M[np.ix_(f, f)], s - M[np.ix_(f, act)] @ d[act])
        lam = s - M @ v; new = np.where(act, lam > 0, v > d)
        if (new == act).all(): return v
        act = new
    raise RuntimeError("active set did not settle")


def claim6():
    worst_o, worst_s = -9.0, -9.0
    for a, n in ((1.3, 10), (2.0, 9), (3.0, 8)):
        XX, YY, d, M, hh = lattice(a, n); key = {(round(x / hh - .5), round(y / hh - .5)): i for i, (x, y) in enumerate(zip(XX, YY))}
        loads = (0.0, .3, .7, 1.2, 2.0); U = [solve(M, d, s) for s in loads]
        pr = [(i, key.get((p + dx, q + dy))) for (p, q), i in key.items() for dx, dy in ((1, 0), (0, 1)) if (dx and p >= 0) or (dy and q >= 0)]
        i0 = np.array([i for i, j in pr]); j0 = np.array([-1 if j is None else j for i, j in pr])
        ext = lambda v: np.append(v, 0.0)
        for u in U: worst_o = max(worst_o, (ext(d - u)[j0] - ext(d - u)[i0]).max())
        for i in range(len(U)):
            for j in range(i):
                for top in (d, U[-1]):
                    g = ext(top - 2 * (U[i] - U[j])); worst_s = max(worst_s, (np.abs(g[i0] - g[j0]) / hh).max() - 1)
    # negative control: a non monotone right side must break the order
    XX, YY, d, M, hh = lattice(2.0, 8); v = np.linalg.solve(M, 1 + 3 * XX**2); o = np.argsort(np.where(np.abs(YY - hh / 2) < 1e-9, XX, 99))[:32]
    v = v[o][16:]; neg = bool(np.all(np.diff(v) <= 0))
    print("   largest increase of a gap along +x or +y in the quadrant %.1e, largest axis slope minus 1 of the return criterion %.1e" % (worst_o, worst_s))
    print("   negative control, order for a load that grows with |x| (must be False): %s" % neg)
    report(6, worst_o < 1e-10 and worst_s < 1e-10 and not neg, "lattice gaps are ordered and d-2(U_b-U_c), U_H-2(U_b-U_c) have axis slopes at most 1 (floating point)")


if __name__ == "__main__":
    sel = [int(v) for v in sys.argv[1:]] or [1, 2, 3, 4, 5, 6]
    for i in sel: globals()["claim%d" % i]()
    good = all(RESULT.get(i, False) for i in sel)
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILS")
    sys.exit(0 if good else 1)
