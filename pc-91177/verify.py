#!/usr/bin/env python3
"""Checker for: P >= P_* + 0.04 min(sqrt(r-1),1) for every stable spherical timelike Kerr geodesic.

Run from this folder:  python3 -I verify.py
Needs numpy and mpmath (mpmath only for testing the enclosures). The notation is that of proof.md.
Box parameters: sigma=sqrt(r-1), z, s, zeta in [0,1] with
  z^2 = 2r^2/W^2-1,  kappa = sigma^3 z s,  zeta = cos(theta)^2.
"""
import math, os, sys, time, zlib
from fractions import Fraction as Fr
import numpy as np

np.seterr(all='ignore')
INF = math.inf
C0 = 0.04                      # the constant of the theorem
HERE = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(HERE, 'cover.bin')
SIGMA_END = 4.8                # 4.8^2 = 23.04 > 23

# ------------------------------------------------------------------ interval arithmetic
# IEEE +,-,*,/ and sqrt are correctly rounded, so one step outward gives an enclosure.
def dn(a): return np.nextafter(a, -INF)
def up(a): return np.nextafter(a, INF)

def prod(a, b):
    p = a * b
    if np.isnan(p).any():      # a bound 0 times an infinite bound counts as 0. Other NaN stay NaN.
        p = np.where(((a == 0) & np.isinf(b)) | ((b == 0) & np.isinf(a)), 0., p)
    return p

class I:
    """closed interval [lo,hi] with array ends"""
    __slots__ = ('lo', 'hi')
    __array_priority__ = 1000
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, float); s.hi = s.lo if hi is None else np.asarray(hi, float)
    def __add__(s, o):
        o = mk(o); l = dn(s.lo + o.lo)
        return I(np.where((s.lo >= 0) & (o.lo >= 0), np.maximum(l, 0.), l), up(s.hi + o.hi))
    __radd__ = __add__
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o):
        o = mk(o); return I(dn(s.lo - o.hi), up(s.hi - o.lo))
    def __rsub__(s, o): return mk(o) - s
    def __mul__(s, o):
        o = mk(o)
        a, b, c, d = prod(s.lo, o.lo), prod(s.lo, o.hi), prod(s.hi, o.lo), prod(s.hi, o.hi)
        l = dn(np.minimum(np.minimum(a, b), np.minimum(c, d)))
        return I(np.where((s.lo >= 0) & (o.lo >= 0), np.maximum(l, 0.), l),
                 up(np.maximum(np.maximum(a, b), np.maximum(c, d))))
    __rmul__ = __mul__
    def __truediv__(s, o):
        """the divisor must be >= 0. If it can be 0 the affected end becomes infinite."""
        o = mk(o)
        if not np.all((o.lo >= 0) & (o.hi > 0)): raise ValueError('divisor interval not >= 0')
        z = o.lo > 0; ol = np.where(z, o.lo, 1.)
        lo = np.where(s.lo >= 0, s.lo / o.hi, np.where(z, s.lo / ol, -INF))
        hi = np.where(s.hi <= 0, s.hi / o.hi, np.where(z, s.hi / ol, INF))
        lo = np.where(np.isnan(s.lo), np.nan, lo); hi = np.where(np.isnan(s.hi), np.nan, hi)
        l = dn(lo); return I(np.where(s.lo >= 0, np.maximum(l, 0.), l), up(hi))
    def __rtruediv__(s, o): return mk(o) / s
    def sq(s):
        a, b = np.abs(s.lo), np.abs(s.hi)
        m = np.where((s.lo <= 0) & (s.hi >= 0), 0., np.minimum(a, b)); M = np.maximum(a, b)
        return I(np.maximum(dn(m * m), 0.), up(M * M))
    def sqrt(s):
        """square root of the nonnegative part (used only for quantities known to be >= 0)"""
        return I(np.maximum(dn(np.sqrt(np.maximum(s.lo, 0.))), 0.), up(np.sqrt(np.maximum(s.hi, 0.))))
    def cap(s, lo, hi):
        """intersection with [lo,hi], used only when the true value is known to lie there"""
        return I(np.clip(s.lo, lo, hi), np.clip(s.hi, lo, hi))
    def ex(s): return I(s.lo[..., None], s.hi[..., None])

def mk(o): return o if isinstance(o, I) else I(o)
def pt(a): return I(a, a)

def atan_(p):
    """arctan of an interval with 0 <= p <= 1e7: three half-angle steps, then the alternating series"""
    for _ in range(3): p = p / (1 + (1 + p.sq()).sqrt())
    y = p.sq(); s = I(np.zeros_like(p.lo))
    for j in range(12, -1, -1): s = I((-1.) ** j) / (2 * j + 1) + y * s
    s = p * s                                         # now 0 <= p < 0.2
    rem = 0.2 ** 27 / 27 * 1.01
    return 8 * I(dn(s.lo - rem), up(s.hi + rem))
PI = I(dn(math.pi), up(math.pi))

def F(c, w2):
    """F(c,w^2) of Lemma 3 in closed form, 0<=c<=0.7072, 0<=w2<=0.9"""
    w = w2.sqrt(); s = (1 - c.sq()).sqrt(); tot = -atan_(c / s)
    for B in ((1 + w) / (1 - w), (1 - w) / (1 + w)):
        g = (B + c.sq()).sqrt(); tot = tot + c * atan_(g / s) / g
    return tot / (2 * PI)

def p_star():
    s3 = I(3.).sqrt(); t = I(5.) / 12
    for b2 in (9 + 4 * s3, 9 - 4 * s3):
        b = b2.sqrt(); t = t + atan_(b / s3) / b / (2 * PI)
    return t
PS = p_star()
FS = PS - .5                                          # F(1/2,1/3)

def sum_dn(m):
    s = np.zeros(m.shape[0])
    for j in range(m.shape[1]): s = dn(s + m[:, j])
    return s
def sum_up(m):
    s = np.zeros(m.shape[0])
    for j in range(m.shape[1]): s = up(s + m[:, j])
    return s

# ------------------------------------------------------------------ source quantities on a box
SQH = 0.70711                                         # > 1/sqrt(2)
def source(B):
    """B: rows (sigma0,sigma1,z0,z1,s0,s1,zeta0,zeta1). Returns enclosures and the flag 'no source in the box'."""
    sg, z, s, ze = (I(B[:, 2 * i], B[:, 2 * i + 1]) for i in range(4))
    x = sg.sq(); r = 1 + x; Z = z.sq(); Q = ((1 + Z) / 2).cap(.5, 1.)
    kh = z * s; k = sg * kh                           # k = kappa/(r-1), kh = k/sigma
    dead = k.lo > SQH; k = k.cap(0., SQH)
    kap = k * x; dead |= kap.lo > 1
    e2 = 1 - k.sq(); e = e2.sqrt(); a2 = (1 - kap.sq()).cap(0., 1.)
    dead |= (Z - kh.sq() * r / e2 - x * e2 * Q.sq() / r).hi < 0           # stability (4)
    b = (a2 * (1 - ze)).sqrt(); az = a2 * ze; Sig = r.sq() + az
    g = Q * (1 + az / r.sq()); dead |= g.lo > 1; g = g.cap(.5, 1.)
    cp = Sig / (2 * r * b * e)
    v1 = (Sig / (2 * r * e) - x * e * (1 - g / 2)) / b
    dead |= v1.lo > SQH
    low = (I(.5) - x * (1 - Z) / 4).lo                # Lemma 2(c)
    vlo = np.maximum(v1.lo, np.where(low >= 0, low, -INF)); vhi = np.maximum(v1.hi, vlo)
    vm = (1 - g).sqrt().hi; dead |= (vlo > vm) | (v1.hi < -vm)            # Lemma 2(a)
    v = I(vlo, vhi).cap(-vm, vm)
    dead |= (1 - g - v.sq()).hi < 0
    return dict(sg=sg, r=r, x=x, k=k, e=e, b=b, Sig=Sig, g=g, v=v, Q=Q, Z=Z, kh=kh, cp=cp), dead

def pick(small, c, nmax):
    """plain floating point choice of the inner test radius. Any choice is valid, a bad one only weakens the bound."""
    m = lambda i: (.5 * (i.lo + i.hi))[:, None, None]
    k, x, r, e = c['k'].hi[:, None, None], m(c['x']), m(c['r']), m(c['e'])
    L = np.concatenate([[0], np.geomspace(.02, 60, 24)]) if small else np.linspace(0, .985, 40) ** 2
    L = L[None, None]; lam = np.minimum(k * L, 5) if small else L
    ro = np.sqrt(1 - nmax ** 2)[..., None]
    E1 = ((k + lam) - ro * np.sqrt(1 + k) * np.sqrt(np.maximum(lam * (2 * k + lam * (1 - k)), 0))) / (e * (1 - lam))
    d = x * (1 - lam) * (1 - k); BD = E1 / (1 - d / (2 * r)) + d / ((2 * r - d) * e)
    if small: BD = np.where(lam > .97, INF, BD)
    return L[0, 0][BD.argmin(-1)]

# ------------------------------------------------------------------ first bound (Theorem A): (P-P_*)/sigma
NC, NP, MZ = 20, 10, 3
_n = np.arange(NC + 1) / NC
n_ = I(_n[:-1], _n[1:]); dN = I(_n[1:]) - I(_n[:-1])
rhoA = (1 - n_.sq()).sqrt().cap(0., 1.)
tauA = pt((pt(n_.lo).sq() / (pt(rhoA.hi) * (1 + pt(rhoA.hi)))).lo)        # lower end of 1/rho-1
_t = np.arange(NP + 1) / NP
T0, T1 = pt(_t[:-1]), pt(_t[1:])
dPsi = 2 * (atan_(T1) - atan_(T0))
cosPsi = np.minimum(((1 - T0.sq()) / (1 + T0.sq())).hi, 1.)               # largest cos(psi) on the cell
sin2Psi = np.minimum((2 * T1 / (1 + T1.sq())).sq().hi, 1.)                # largest sin(psi)^2 on the cell

def bound_A(c, small):
    sg, x, g, v = c['sg'], c['x'], c['g'], c['v']
    # --- F(v,w^2)-F(1/2,1/3), Lemma 3 and Lemma 4
    pos = v.lo >= 0
    w2hi = np.clip((1 - pt(g.lo) / (1 - pt(np.maximum(v.lo, 0)).sq())).hi, 0., .9)
    w2 = (1 - g / (1 - v.sq())).cap(0., .5)
    f = F(pt(np.minimum(np.abs(v.lo), .7072)), pt(np.where(pos, w2hi, w2.lo)))
    num = dn(np.where(pos, f.lo, -f.hi) - FS.hi); z = sg.lo > 0
    fa = dn(np.where(num >= 0, num / sg.hi, np.where(z, num / np.where(z, sg.lo, 1), -INF)))
    ph = F(pt(np.full_like(sg.lo, .5)),
           pt(np.clip((1 - (I(2.) / 3) * (1 + pt(np.minimum(c['Z'].lo, .5)))).hi, 0, .5)))
    fb = dn(dn(np.maximum(dn(ph.lo - FS.hi), 0.) / sg.hi) - up(sg.hi / 12))
    fa = np.maximum(fa, np.where(x.hi < 1, fb, -INF))
    # --- outward gain, Lemma 5
    sg_, r_, x_, k_, e_, b_, Sig_, Q_, g_, v_, cp_, kh_ = \
        (c[i].ex() for i in ('sg', 'r', 'x', 'k', 'e', 'b', 'Sig', 'Q', 'g', 'v', 'cp', 'kh'))
    h2 = (1 - g_ - v_.sq()).cap(0., .5)
    q = e_.sq() * tauA
    ds = q * sg_ + (q * (q * sg_.sq() + 2 * r_)).sqrt()                   # d*/sigma
    diff = (cp_ * ds / (r_ + sg_ * ds) + sg_ * e_ * (tauA + g_ / 2) / b_).lo       # (v-z1)/sigma
    room = dn(v_.lo + .95)
    dl = np.where(up(sg_.hi * diff) > room, np.maximum(dn(room / sg_.hi), 0), diff)
    X = I(np.zeros(1))
    for j in range(MZ):
        zz = v_ - pt(dl) * sg_ * I(j / MZ, (j + 1) / MZ).cap(0., 1.) if MZ in (1, 2, 4) else \
             v_ - pt(dl) * sg_ * (I(float(j), float(j + 1)) / MZ)
        A2 = pt((1 - v_ * rhoA * zz).sq().hi); B2 = pt((h2 * rhoA.sq() * (1 - zz.sq())).lo)
        X = X + 2 * g_ * (A2 + B2) / (A2 - B2).sq() / (1 - zz.sq()).sqrt()
    Xs = sum_dn(np.maximum((X * pt(dl) / MZ * dN / (4 * PI)).lo, 0))
    # --- inward loss, Lemma 6
    vm = np.maximum(v.lo, 0.)
    nmax = np.minimum(((1 - pt(vm).sq()).sqrt().ex() * pt(cosPsi)).hi, 1.)
    ro = pt((1 - pt(nmax).sq()).sqrt().lo); L = pt(pick(small, c, nmax))
    if small:                                         # lambda = k L
        lam = k_ * L
        if not np.all(lam.hi < 1): raise ValueError('lambda')
        E1s = kh_ * ((1 + L) - ro * (1 + k_).sqrt() * (L * (2 + L * (1 - k_))).sqrt()) / (e_ * (1 - lam))
        d1 = (1 - lam) * (1 - k_); d = x_ * d1
        BD = E1s / (1 - d / (2 * r_)) + sg_ * (d1 / ((2 * r_ - d) * e_) - e_ * Q_ / r_)     # (B-D)/sigma
        La = cp_ * e_ * BD
    else:                                             # lambda = L
        E1 = ((k_ + L) - ro * (1 + k_).sqrt() * (L * (2 * k_ + L * (1 - k_))).sqrt()) / (e_ * (1 - L))
        d = x_ * (1 - L) * (1 - k_)
        BD = E1 / (1 - d / (2 * r_)) + d / ((2 * r_ - d) * e_) - x_ * e_ * Q_ / r_          # B-D
        La = cp_ * e_ * BD / sg_
    La = pt(np.maximum(La.hi, 0)); vL = v_ + La * sg_; den = 1 - v_ * vL                     # Lambda/sigma
    ok = (vL.hi < 1) & (den.lo > 0)
    T = np.where(ok, (La / pt(np.where(ok, den.lo, 1))).hi, INF)                             # T/sigma
    T = np.minimum(T, np.where(sg_.lo > 0, up(1 / np.where(sg_.lo > 0, sg_.lo, 1)), INF))
    q1 = (g_ / (1 - v_.sq())).cap(.5, 1.); xi = w2.ex() * pt(sin2Psi)
    Y = 2 * q1 * (1 + xi) / (1 - xi).sq() * pt(np.where(np.isinf(T), 1e300, T)) * dPsi / (4 * PI)
    return dn(dn(fa + Xs) - sum_up(Y.hi))

# ------------------------------------------------------------------ second bound (Theorem B): P-P_*
NB = 32                                               # a power of two, so the cell ends are exact
_m = np.arange(NB + 1) / NB
mB = I(_m[:-1], _m[1:]); mBH = pt(_m[1:])
rhoB = (1 - mB.sq()).sqrt().cap(0., 1.)
tauB = pt((pt(mB.lo).sq() / (pt(rhoB.hi) * (1 + pt(rhoB.hi)))).lo)

def asin_pi_up(z):
    """upper bound of arcsin(z)/pi for floats -1<=z<=1"""
    m = pt(np.abs(z)); p = m / (1 - m.sq()).cap(0., 1.).sqrt()
    t = atan_(I(np.minimum(p.lo, 1e6), np.minimum(p.hi, 1e6))) / PI
    return np.where(z >= 0, np.where(p.hi >= 1e6, .5, np.minimum(t.hi, .5)), -t.lo)

def bound_B(c):
    r_, x_, k_, e_, b_, Sig_, g_, v_ = (c[i].ex() for i in ('r', 'x', 'k', 'e', 'b', 'Sig', 'g', 'v'))
    S_ = x_ * e_; q = e_.sq() * x_ * tauB; ds = q + (q * (q + 2 * r_)).sqrt()
    To = rhoB / e_ * r_ / (r_ + ds)                                       # bound for the outer cut
    L = pt(pick(False, c, np.broadcast_to(_m[1:], (len(c['x'].lo), NB)))); ro = pt(rhoB.lo)
    E1 = ((k_ + L) - ro * (1 + k_).sqrt() * (L * (2 * k_ + L * (1 - k_))).sqrt()) / (e_ * (1 - L))
    Ti = (E1 + 1 / e_) / (1 - x_ * (1 - L) * (1 - k_) / (2 * r_))         # bound for the inner cut
    A2 = (rhoB.sq() * (1 - g_)).cap(0., .5)
    c1 = (1 - A2) * (1 - A2).sqrt(); c2 = (1 + A2.sqrt()).sq() / (1 - A2).sqrt()
    dens = lambda G: (G / ((G + (1 - G) * mBH.sq()) * (G + (1 - G) * mBH.sq()).sqrt())).lo
    w = pt(np.minimum(dens(pt(g_.lo)), dens(pt(g_.hi))) / NB)
    vn = np.maximum(-v_.lo, 0.); h = (1 - g_).sqrt()
    rat = 1 / (1 - rhoB * pt(vn) / (1 - rhoB * h)).cap(0., 1.).sq()
    tot = 0.
    for T in (To, Ti):
        z = np.clip(((T * Sig_ / (2 * r_) - S_) / (b_ * rhoB)).hi, -1., 1.)
        a = pt(asin_pi_up(z)); th = pt(np.maximum((I(.5) - a).lo, 0.)); no = (I(.5) + a).hi
        lost0 = np.where(z <= 0, no, (1 - th * c1).hi)                    # lost fraction for v>=0
        lost = np.where(vn == 0, lost0, np.minimum((pt(lost0) * rat).hi, (pt(no) * c2).hi))
        tot = dn(tot + sum_dn(np.maximum((pt(np.maximum((1 - pt(lost)).lo, 0.)) * w / 2).lo, 0.)))
    return dn(tot - PS.hi)

def leaf_ok(B, mode, c0=C0):
    """mode 0,1: first bound, 2: second bound, 3: the box contains no source"""
    c, dead = source(B)
    if mode == 3: return dead
    if mode == 2: return bound_B(c) >= c0
    return (bound_A(c, mode == 0) >= c0) & (c['b'].lo > 0)

# ------------------------------------------------------------------ the certificate
# Header: number of pieces, piece ends in sigma. Then the subdivision tree, breadth first, one byte per box:
# 0..3 = halve that side, 4..7 = leaf with mode 0..3. The cover property holds by construction.
def read_cert(path):
    raw = zlib.decompress(open(path, 'rb').read()); m = int.from_bytes(raw[:4], 'little')
    ends = np.frombuffer(raw[4:4 + 8 * (m + 1)], '<f8'); return ends, np.frombuffer(raw[4 + 8 * (m + 1):], np.uint8)
def check_cover(ends, sym, c0=C0, every=1, batch=1500):
    """expands the tree and tests every leaf (or every 'every'-th leaf). Returns (complete, tested, failed)."""
    if ends[0] != 0 or ends[-1] < SIGMA_END or not np.all(np.diff(ends) > 0): return False, 0, 0
    m = len(ends) - 1; B = np.zeros((m, 8)); B[:, 0] = ends[:-1]; B[:, 1] = ends[1:]; B[:, [3, 5, 7]] = 1.
    p = tested = failed = 0; count = np.zeros(4, int)
    while len(B):
        s = sym[p:p + len(B)]; p += len(B)
        if len(s) < len(B) or s.max() > 7: return False, tested, failed
        for mode in range(4):
            L = B[s == 4 + mode][::every]; count[mode] += len(L)
            for i in range(0, len(L), batch):
                failed += int((~leaf_ok(L[i:i + batch], mode, c0)).sum()); tested += len(L[i:i + batch])
        R = B[s < 4]; ax = s[s < 4].astype(int); i = np.arange(len(R))
        mid = .5 * (R[i, 2 * ax] + R[i, 2 * ax + 1])
        N = np.repeat(R, 2, axis=0); N[2 * i, 2 * ax + 1] = mid; N[2 * i + 1, 2 * ax] = mid; B = N
    check_cover.count = count
    return p == len(sym), tested, failed

# ------------------------------------------------------------------ claims
def claim1(rng):
    """exact rational test of the source identities (1)-(3) and of the photon factorisation (6)"""
    for _ in range(300):
        q = lambda a, b: Fr(int(rng.integers(a, b)), int(rng.integers(50, 99)))
        kap = min(q(1, 60), Fr(1)); t = 1 + q(1, 300)
        x = kap * (t + 1 / t) / 2; S = kap * (t - 1 / t) / 2                # x^2-kappa^2=S^2
        r = 1 + x; a2 = 1 - kap ** 2; W = r * (1 + q(1, 60)); K = W ** 2 - r ** 2
        D = x / S + r * S / W ** 2; E = W * D / (2 * r); aJ = (r ** 2 + a2) * E - S * W
        # R(y) as a coefficient list in y
        def mul(p, q_):
            o = [Fr(0)] * (len(p) + len(q_) - 1)
            for i, u in enumerate(p):
                for j, w in enumerate(q_): o[i + j] += u * w
            return o
        br = [a2 * E - aJ, 0, E]; R = [u - w for u, w in zip(mul(br, br), mul([a2, -2, 1], [K, 0, 1]))]
        ev = lambda p, y: sum(c * y ** i for i, c in enumerate(p)); der = lambda p: [i * c for i, c in enumerate(p)][1:]
        if ev(R, r) != 0 or ev(der(R), r) != 0: return False
        rhs = kap ** 2 * W ** 2 / S ** 2 + x * W ** 2 / r - 2 * r * x + r ** 2 * S ** 2 / W ** 2
        if ev(der(der(R)), r) / 2 != rhs: return False
        # speed identity: with Sigma=r^2+a2*zeta and b v = Sigma E/W - S the momentum p_theta^2 is W^2 h^2
        ze = q(1, 45); Sig = r ** 2 + a2 * ze; b2 = a2 * (1 - ze); bv = Sig * E / W - S
        # b^2 p_theta^2 = b^2(K-a2 zeta)-(aJ-b^2 E)^2
        if b2 * (K - a2 * ze) - (aJ - b2 * E) ** 2 != W ** 2 * (b2 * (1 - Sig / W ** 2) - bv ** 2): return False
        # photon: Sigma-scaled bracket at y equals S+(y^2-r^2)L/(2r)
        bu = q(-60, 60); y = r + q(1, 400); L = 2 * r * (S + bu) / Sig
        eg = (S + bu) / Sig; aj = (r ** 2 + a2) * eg - S                    # energy and a*J divided by sqrt(Sigma)
        if (y ** 2 + a2) * eg - aj != S + (y ** 2 - r ** 2) * L / (2 * r): return False
    return True

def claim2(rng):
    """enclosures against mpmath with 50 digits, and the value of P_*"""
    import mpmath as mp
    mp.mp.dps = 50; m = lambda a: mp.mpf(float(a)); ok = True
    p = np.concatenate([10 ** rng.uniform(-300, 7, 300), rng.uniform(0, 5, 300), [0., 5e-324, 1., 1e7]]); a = atan_(pt(p))
    ok &= all(m(l) <= mp.atan(m(q)) <= m(h) for q, l, h in zip(p, a.lo, a.hi)) and float((a.hi - a.lo).max()) < 1e-13
    z = np.concatenate([rng.uniform(-1, 1, 300), [-1., 1., 0., 1 - 1e-16, -1 + 1e-16, 1 - 1e-13, 1e-300]]); h = asin_pi_up(z)
    ok &= all(mp.asin(m(q)) / mp.pi <= m(u) for q, u in zip(z, h)) and float((h - np.arcsin(z) / np.pi).max()) < 1e-6
    ok &= m(PI.lo) < mp.pi < m(PI.hi)
    A = lambda n: rng.choice([-1, 1], n) * 10. ** rng.uniform(-160, 150, n); n = 400
    u, v = A(n), A(n); u[:9] = 0; v[5:12] = 0; U = I(np.minimum(u, u * .9), np.maximum(u, u * .9)); V = I(np.minimum(v, v * 1.1), np.maximum(v, v * 1.1))
    for f in (lambda s, t: s + t, lambda s, t: s - t, lambda s, t: s * t, lambda s, t: s / (abs(t) if not isinstance(t, I) else I(np.minimum(abs(t.lo), abs(t.hi)), np.maximum(abs(t.lo), abs(t.hi)))),
              lambda s, t: s.sq() if isinstance(s, I) else s * s):
        sel = v != 0; Us, Vs = I(U.lo[sel], U.hi[sel]), I(V.lo[sel], V.hi[sel]); w = f(Us, Vs)
        ok &= all(m(l) <= f(m(s), m(t)) <= m(h) for s, t, l, h in zip(u[sel], v[sel], w.lo, w.hi) if np.isfinite(l) and np.isfinite(h))
    sq = pt(np.abs(u)).sqrt(); ok &= all(m(l) <= mp.sqrt(m(s)) <= m(h) for s, l, h in zip(np.abs(u), sq.lo, sq.hi))
    c = np.concatenate([rng.uniform(0, .7072, 25), [0., .5, .7072]]); w2 = np.concatenate([rng.uniform(0, .9, 25), [.3, 0., .5]]); f = F(pt(c), pt(w2))
    for ci, wi, l, h in zip(c, w2, f.lo, f.hi):         # the defining integral of Lemma 3
        cc, ww = m(ci), m(wi)
        g = lambda y: mp.asin(cc * mp.sqrt((1 - y) / (1 + y))) * (1 - ww) * (1 + ww * y * y) / (1 - ww * y * y) ** 2
        t = mp.quad(g, [0, .5, .9, .99, .9999, 1]) / (2 * mp.pi); ok &= bool(m(l) - 1e-12 <= t <= m(h) + 1e-12)
    s3 = mp.sqrt(3); ex = mp.mpf(5) / 12 + sum(mp.atan(b / s3) / b for b in (mp.sqrt(9 + 4 * s3), mp.sqrt(9 - 4 * s3))) / (2 * mp.pi)
    ok &= bool(m(PS.lo) <= ex <= m(PS.hi)); g = F(pt(np.array([.5])), I(1.) / 3)
    ok &= bool(m(g.lo[0]) <= ex - .5 <= m(g.hi[0])); print('  P_* in [%.16f, %.16f]' % (PS.lo, PS.hi))
    return bool(ok)

def claim3():
    """r>=24: the two inequalities at r=24 in exact arithmetic (both sides are monotone in r, proof.md section 8)"""
    r = Fr(24); L = 2 * r * (r - 3) / (r ** 2 + 1); one = L ** 2 > 2
    A = 1 - Fr(3, 8) * L; two = 0 < A and A ** 2 < Fr(4, 25) * (1 - 4 / r)
    return one and two and Fr(4, 5) > Fr(float(PS.hi)) + Fr(1, 25)

def random_sources(rng, n, lo, hi):
    out = []
    while len(out) < n:
        sg = math.sqrt(10 ** rng.uniform(math.log10(lo), math.log10(hi))); z, s, ze = rng.uniform(0, 1, 3)
        x = sg * sg; r = 1 + x; kap = sg ** 3 * z * s
        if not 1e-3 * x < kap < min(1, x): continue
        S = math.sqrt(x * x - kap * kap); a = math.sqrt(1 - kap * kap); W2 = 2 * r * r / (1 + z * z); W = math.sqrt(W2)
        E = (x / S + r * S / W2) * W / (2 * r); J = ((r * r + a * a) * E - S * W) / a; K = W2 - r * r; th = math.acos(math.sqrt(ze))
        pt2 = K - a * a * ze - (J / math.sin(th) - a * E * math.sin(th)) ** 2
        R2 = kap ** 2 * W2 / S ** 2 + x * W2 / r - 2 * r * x + r * r * S * S / W2
        if pt2 < 0 or R2 > 0 or not 0 < E < 1: continue
        out.append((sg, z, s, ze, x, r, kap, S, a, W, E, J, K, th, math.sqrt(pt2)))
    return out

def claim5(rng, n=150, rays=8000):
    """rest-sky sampling with the roots of the unfactored photon quartic, against the bounds used in the proof"""
    i = np.arange(rays) + .5; ct = 1 - 2 * i / rays; ph = math.pi * (1 + 5 ** .5) * i; st = np.sqrt(1 - ct ** 2)
    base = np.stack([st * np.cos(ph), st * np.sin(ph), ct]); bad = amb = 0; worst = INF; over = -INF
    src = random_sources(rng, n // 3, 1e-3, .3) + random_sources(rng, n // 3, .3, 3) + random_sources(rng, n - 2 * (n // 3), 3, 23)
    for (sg, z, s, ze, x, r, kap, S, a, W, E, J, K, th, pth) in src:
        O, _ = np.linalg.qr(rng.normal(size=(3, 3))); nr, nt, nf = O @ base                # rest-frame directions
        Sig = r * r + a * a * ze; b = a * math.sin(th); v = (J / math.sin(th) - b * E) / W; h = pth / W
        gam = W / math.sqrt(Sig); vn = v * nf + h * nt; k0 = gam * (1 + vn)               # boost to the Carter frame
        c = gam + gam * gam / (gam + 1) * vn; kt, kf = nt + c * h, nf + c * v
        Eg = (S * k0 + b * kf) / math.sqrt(Sig); Kg = Sig * (kt ** 2 + kf ** 2); aJ = (r * r + a * a) * Eg - S * math.sqrt(Sig) * k0
        d = a * a * Eg - aJ                                                               # (E y^2+d)^2-(y^2-2y+a^2)K
        co = np.stack([2 * d * Eg - Kg, 2 * Kg, d * d - a * a * Kg], 1) / (Eg ** 2)[:, None]
        C = np.zeros((rays, 4, 4)); C[:, 1, 0] = C[:, 2, 1] = C[:, 3, 2] = 1; C[:, 0, 1:] = -co; ro = np.linalg.eigvals(C)
        near = np.abs(ro.imag) < 1e-6 * (1 + np.abs(ro)); re = ro.real; real = np.abs(ro.imag) < 1e-12 * (1 + np.abs(ro))
        unsure = ((near & ~real) & (re > 1 + kap)).any(1) | (np.abs(Eg) < 1e-9)
        unsure |= (real & (np.abs(re - r) < 1e-9)).any(1)                                 # turning point at the source
        up_ = (real & (re > r)).any(1); dn_ = (real & (re < r) & (re > 1 + kap * (1 + 1e-9))).any(1)
        esc = (Eg > 0) & ~up_ & ((nr > 0) | dn_)
        # sufficient tests of the proof
        rho = np.sqrt((kt ** 2 + kf ** 2)) / k0; L = 2 * r * (S + b * kf / k0) / Sig; mu = x / S; q = S * S / x * (1 / rho - 1)
        o = L > rho * mu * r / (r + q + np.sqrt(q * (q + 2 * r)))
        y = 1 + kap + np.linspace(0, .999, 60) ** 2 * (x - kap)
        Bi = (2 * r * (S - rho[:, None] * np.sqrt((y - 1) ** 2 - kap ** 2)) / (r * r - y * y)).min(1)
        suf = np.where(nr > 0, o, L > Bi); bad += int((suf & ~esc & ~unsure).sum()); amb += int(unsure.sum())
        P = esc.mean(); gap = P - PS.lo; worst = min(worst, (gap - C0 * min(sg, 1)))
        box = np.repeat([[sg, z, s, ze]], 2, 1); c_, dead = source(box)
        if dead[0]: bad += 1; continue
        over = max(over, float((sg * bound_A(c_, False) - gap)[0]), float((bound_B(c_) - gap)[0]))
    print('  %d sources, %d rays: wrongly counted rays %d, unresolved %d' % (len(src), len(src) * rays, bad, amb))
    print('  sampled P-P_*-0.04min(sqrt(r-1),1): smallest %.4f.  proof bound minus sampled value: largest %.4f' % (worst, over))
    return bad == 0 and amb < 1e-3 * len(src) * rays and worst > -.002 and over < .002

def claim6(ends, sym):
    """negative controls: all of these must be rejected"""
    pt4 = lambda *p: np.repeat(np.array([p], float), 2, 1)
    a = not leaf_ok(pt4(1e-3, .0, .0, .0), 0, .08)[0] and leaf_ok(pt4(1e-3, .02, .5, .0), 0)[0]   # constant too large, constant 0.04
    b = not check_cover(ends, sym[:-1], every=10 ** 9)[0] and not check_cover(ends[1:], sym, every=10 ** 9)[0]
    bigger = sym.copy(); i = np.nonzero(bigger < 4)[0][-1]; bigger[i] = 5; c = not check_cover(ends, bigger, every=10 ** 9)[0]
    d = not leaf_ok(np.array([[1.4, 1.5, 0, 1, 0, 1, 0, 1.]]), 3)[0]        # a box with sources is not 'empty'
    e = check_cover(ends, sym, c0=.09, every=997)[2] > 0                    # the certificate does not support 0.09
    return bool(a and b and c and d and e)

def main():
    rng = np.random.default_rng(20261227); res = []; t0 = time.time()
    def say(k, ok, txt): res.append(bool(ok)); print('CLAIM %d: %s  %s  [%.0f s]' % (k, 'PASS' if ok else 'FAIL', txt, time.time() - t0), flush=True)
    say(1, claim1(rng), 'source and photon identities, exact rational arithmetic, 300 random cases')
    say(2, claim2(rng), 'interval enclosures and P_* against 50-digit arithmetic')
    say(3, claim3(), 'r>=24: P>=4/5, exact inequalities at r=24')
    ends, sym = read_cert(CERT); full, tested, failed = check_cover(ends, sym)
    print('  leaves by type (first bound small, first bound, second bound, no source):', check_cover.count.tolist())
    say(4, full and failed == 0, 'r<=24: P>=P_*+0.04min(sqrt(r-1),1), %d leaves tested, %d failed, tree complete: %s' % (tested, failed, full))
    say(5, claim5(rng), 'independent rest-sky sampling with quartic roots (test, not part of the proof)')
    say(6, claim6(ends, sym), 'negative controls are rejected')
    print('ALL PASS' if all(res) else 'SOME CLAIM FAILED'); return 0 if all(res) else 1

if __name__ == '__main__': sys.exit(main())
