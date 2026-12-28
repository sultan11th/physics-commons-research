#!/usr/bin/env python3
"""Checker for: lim log R / T(R) = B (two harmonic modes, frequency ratio 1:2, common intensity in [0,1]).
Run: python3 -I verify.py       (needs numpy and mpmath, one core, a few minutes)
All proof steps use outward rounded interval arithmetic. Names follow proof.md."""
import json, os, sys, time
from fractions import Fraction
import numpy as np
import mpmath
from mpmath import mp, iv
T0 = time.time(); HERE = os.path.dirname(os.path.abspath(__file__))
INF = np.inf
def dn(x): return np.nextafter(x, -INF)
def up(x): return np.nextafter(x, INF)

# ---------------------------------------------------------------- interval arithmetic
class I:
    """array of closed intervals with double end points, every operation rounded outward"""
    __slots__ = ('lo', 'hi')
    __array_priority__ = 100
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, float); s.hi = s.lo if hi is None else np.asarray(hi, float)
    def __add__(a, b): b = asI(b); return I(dn(a.lo + b.lo), up(a.hi + b.hi))
    __radd__ = __add__
    def __neg__(a): return I(-a.hi, -a.lo)
    def __sub__(a, b): b = asI(b); return I(dn(a.lo - b.hi), up(a.hi - b.lo))
    def __rsub__(a, b): return asI(b) - a
    def __mul__(a, b):
        b = asI(b); p, q, r, t = a.lo*b.lo, a.lo*b.hi, a.hi*b.lo, a.hi*b.hi
        return I(dn(np.minimum(np.minimum(p, q), np.minimum(r, t))), up(np.maximum(np.maximum(p, q), np.maximum(r, t))))
    __rmul__ = __mul__
    def inv(a):
        if np.any((a.lo <= 0) & (a.hi >= 0)): raise ZeroDivisionError('interval contains 0')
        return I(dn(1.0/a.hi), up(1.0/a.lo))
    def __truediv__(a, b): return a*asI(b).inv()
    def __rtruediv__(a, b): return asI(b)*a.inv()
    def sq(a):
        l, h = np.abs(a.lo), np.abs(a.hi); m = np.where((a.lo <= 0) & (a.hi >= 0), 0.0, np.minimum(l, h)); M = np.maximum(l, h)
        return I(np.maximum(dn(m*m), 0.0), up(M*M))
    def mag(a): return np.maximum(np.abs(a.lo), np.abs(a.hi))
    def mid(a): return 0.5*(a.lo + a.hi)
    def rad(a): m = a.mid(); return up(np.maximum(up(a.hi - m), up(m - a.lo)))
    def __getitem__(a, k): return I(a.lo[k], a.hi[k])
    def cap(a, b): return I(np.maximum(a.lo, b.lo), np.minimum(a.hi, b.hi))
def asI(x): return x if isinstance(x, I) else I(x)
def hull(a, b): return I(np.minimum(a.lo, b.lo), np.maximum(a.hi, b.hi))
def pm(r): return I(-r, r)
def _nest(x2, first):
    # nested alternating series. The innermost factor (k = 25) lies in [0,1] because x2 <= 64 < 49*50
    P = I(np.zeros_like(x2.lo), np.ones_like(x2.lo))
    for k in range(24, 0, -1):
        n = 2*k + first
        P = 1.0 - x2*P/float(n*(n + 1))
    return P
def sincos(a):
    m = a.mid(); r = a.rad()
    if np.any(np.abs(m) > 8): raise ValueError('sincos range')
    X = I(m); x2 = X.sq(); s = X*_nest(x2, 0); c = _nest(x2, -1); one = I(-1.0, 1.0)
    return (s + pm(r)).cap(one), (c + pm(r)).cap(one)
def ivI(x):
    """mpmath interval -> outward double interval"""
    a, b = float(mp.mpf(x.a.a if hasattr(x.a, 'a') else x.a)), float(mp.mpf(x.b.b if hasattr(x.b, 'b') else x.b)); return I(dn(dn(a)), up(up(b)))
iv.dps = 60; mp.dps = 60
PI = ivI(iv.pi); LN2 = ivI(iv.log(iv.mpf(2)))
def _logpt(x):
    m, e = np.frexp(x); s = m < 0.7071; m = np.where(s, 2*m, m); e = e - s
    t = (I(m) - 1.0)/(I(m) + 1.0); t2 = t.sq(); P = I(np.zeros_like(m), np.full_like(m, 0.04))      # tail sum_{k>=15} t^(2k-30)/(2k+1) <= 1/(31(1-t^2)) < 0.04, |t| < 0.1716
    for k in range(14, -1, -1): P = P*t2 + 1.0/I(float(2*k + 1))
    return 2.0*t*P + I(e.astype(float))*LN2
def log(a):
    if np.any(a.lo <= 0): raise ValueError('log range')
    return I(_logpt(a.lo).lo, _logpt(a.hi).hi)
def _atanpt(x):
    y = np.arctan(x); s, c = sincos(I(y)); q = c + I(x)*s      # q > 0 and |y| <= 2 give |atan(x) - y| < pi/2
    if not (np.all(np.abs(y) <= 2) and np.all(q.lo > 0)): raise ValueError('atan: library value too far off')
    t = (I(x)*c - s)/q; return I(y) + pm(t.mag())
def atan(a): return I(_atanpt(a.lo).lo, _atanpt(a.hi).hi)
def arccot(z): return 0.5*PI - atan(z)      # value in (0, pi)
def cot(t): s, c = sincos(t); return c/s

# ---------------------------------------------------------------- constants of the candidate cycle
def iv_acos(x):
    lo, hi = mp.acos(mp.mpf(x.b.b)) - mp.mpf(10)**-50, mp.acos(mp.mpf(x.a.a)) + mp.mpf(10)**-50
    assert iv.cos(iv.mpf(lo)).a >= x.b and iv.cos(iv.mpf(hi)).b <= x.a
    return iv.mpf([lo, hi])
def cell(c):
    y = iv.sqrt(1 - c*c); T = iv_acos(-c); d = (2*c*c + 1)/(4*c - 1); S = 2*(d - c)/y; h = iv.sqrt(d*d - 1)
    B = iv.log(d + h)/(S + T); p = y/(2*h); q = 2*c*y/h; a = (y - S*c/2)/h; b = (4*c*y - 2*S*(2*c*c - 1))/h
    w = (q - B)/(q - p); return dict(c=c, y=y, T=T, d=d, S=S, h=h, B=B, w=w, G=w*a + (1 - w)*b - B)
def constants():
    lo, hi = mp.mpf('0.39'), mp.mpf('0.41')
    for _ in range(130):
        m = (lo + hi)/2
        if cell(iv.mpf(m))['G'].a > 0: lo = m
        elif cell(iv.mpf(m))['G'].b < 0: hi = m
        else: break
    okG = bool(cell(iv.mpf(lo))['G'].a > 0 and cell(iv.mpf(hi))['G'].b < 0)
    K = cell(iv.mpf([lo, hi])); c, y, L, w, B = K['c'], K['y'], K['d'] + K['h'], K['w'], K['B']
    z1b = (L - c)/y; z2b = (L + 1 - 2*c*c)/(2*c*y); z1a = z1b - K['S']; z2a = z2b - 2*K['S']
    hp = -(B*z1b**2 - w*z1b - 2*(1 - w)*z2b)/(2*(z2b**2 - z1b**2))
    def acot(z):
        m = mp.acot(mp.mpf(z.mid.a) if hasattr(z.mid, 'a') else mp.mpf(z.mid)); e = mp.mpf(10)**-30
        g = lambda t: iv.cos(iv.mpf(t))/iv.sin(iv.mpf(t)); assert g(m - e).a > z.b and g(m + e).b < z.a; return iv.mpf([m - e, m + e])
    t1b, t2b = acot(z1b), acot(z2b); t1a, t2a = t1b - K['T'], t2b - 2*K['T']
    S1 = lambda t1, t2, k: w/2*iv.sin(2*t1) + (1 - w)*iv.sin(2*t2) - B*iv.cos(t1)**2 + 2*k*(iv.sin(t1)**2 - iv.sin(t2)**2)
    S0 = lambda z1, z2: B*z1**2 - w*z1 - 2*(1 - w)*z2 + 2*hp*(z2**2 - z1**2)
    kp = -S1(t1b, t2b, iv.mpf(0))/(2*(iv.sin(t1b)**2 - iv.sin(t2b)**2))
    Lg = lambda t1, t2: w*iv.log(abs(iv.sin(t1))) + (1 - w)*iv.log(abs(iv.sin(t2)))
    K.update(L=L, z1a=z1a, z2a=z2a, z1b=z1b, z2b=z2b, hp=hp, kp=kp, t1a=t1a, t2a=t2a, t1b=t1b, t2b=t2b, c0=z2b - 2*z1b, e0=t2b - 2*t1b, Lgb=Lg(t1b, t2b))
    K['resid'] = [S0(z1a, z2a), S1(t1a, t2a, kp), Lg(t1a, t2a) - Lg(t1b, t2b) - B*(K['S'] + K['T']), iv.cos(t1a)/iv.sin(t1a) - z1a, iv.cos(t2a)/iv.sin(t2a) - z2a]
    return K, okG
KIV, OKG = constants()
class P: pass
C = P()
for _k in ('B', 'w', 'S', 'T', 'hp', 'kp', 'c0', 'e0', 'z1a', 'z2a', 'z1b', 'z2b', 't1a', 't2a', 't1b', 't2b', 'Lgb'): setattr(C, _k, ivI(KIV[_k]))
C.w2 = 1.0 - C.w

# ---------------------------------------------------------------- local potentials
def S0(z1, z2, hd): return C.B*z1.sq() - C.w*z1 - 2.0*C.w2*z2 + 2.0*hd*(z2.sq() - z1.sq())
def S0_z1(z1, z2, hd): return 2.0*C.B*z1 - C.w - 4.0*C.w2 + 2.0*hd*(4.0*z2 - 2.0*z1)      # at fixed c = z2-2 z1
def S0_c(z1, z2, hd): return 4.0*hd*z2 - 2.0*C.w2
def trig(t1, t2):
    s1, c1 = sincos(t1); s2, c2 = sincos(t2); return s1, c1, s2, c2
def S1(tr, k):
    s1, c1, s2, c2 = tr; return C.w*s1*c1 + 2.0*C.w2*s2*c2 - C.B*c1.sq() + 2.0*k*(s1.sq() - s2.sq())
def S1_t(tr, k):      # d/dtheta1 at fixed e = theta2 - 2 theta1
    s1, c1, s2, c2 = tr; S, Cc, S_, C_ = 2.0*s1*c1, 1.0 - 2.0*s1.sq(), 2.0*s2*c2, 1.0 - 2.0*s2.sq()
    return C.w*Cc + 4.0*C.w2*C_ + C.B*S + 2.0*k*(S - 2.0*S_)
def S1_e(tr, k): s1, c1, s2, c2 = tr; return 2.0*C.w2*(1.0 - 2.0*s2.sq()) - 4.0*k*s2*c2
def V0h(t1, t2, z1=None, z2=None):      # angles in (0,pi)
    s1, c1 = sincos(t1); s2, c2 = sincos(t2); z1 = c1/s1 if z1 is None else z1; z2 = c2/s2 if z2 is None else z2
    return (C.B - 2.0*C.hp)*z1 + C.hp*z2 + C.w*log(s1) + C.w2*log(s2) - (C.B*C.z1b + C.hp*C.c0 + C.Lgb)
def V1k(t1, e): return C.B*(C.t1b - t1) + C.kp*(e - C.e0)      # lifted angle t1, e = t2-2 t1
def boxes(a, b, n):
    g = np.linspace(a, b, n + 1); return I(g[:-1], g[1:])
# ---------------------------------------------------------------- parameters of the tube (exact doubles)
RHO = 0.1; LOFF = 0.6; LON = 0.14; BTOP = 0.34          # strips: |t1 - t1a| <= RHO, LON <= t1 <= BTOP
EA = (-0.55, 0.45); CB = (-2.5, 3.0)                    # ranges of e-e0 on Gamma_a and of c-c0 on Gamma_b
A_LO, A_HI = C.t1a - RHO, C.t1a + RHO
def clip01(x): return I(np.clip(x.lo, 0, 1), np.clip(x.hi, 0, 1))
def lin(a, b, s): return a + (I(b) - a)*s
class Cert:
    def __init__(s, d):
        s.kn1 = np.array(d['knots1'], float)/4096.0; s.kn2 = np.array(d['knots2'], float)/4096.0
        s.cf = np.array(d['coef'], float).reshape(len(s.kn1), len(s.kn2))/2.0**d['coef_bits']; s.off = d['off']; s.on = d['on']
        s.prep()
    def prep(s):
        n1, n2 = len(s.kn1), len(s.kn2)
        s.K1 = np.concatenate([s.kn1 - 1, s.kn1, s.kn1 + 1]); s.K2 = np.concatenate([s.kn2 - 1, s.kn2, s.kn2 + 1])      # exact, dyadic
        # derivative coefficient arrays, u-derivatives; index i <-> basis function supported on [k_i, k_{i+4}] (degree 3)
        def diff(c, K, n, deg, ax):      # d/du of sum c_i N_{i,deg}: coefficient of N_{i,deg-1} is deg (c_i - c_{i-1})/(k_{i+deg}-k_i)
            i = np.arange(n) + n; h = K[i + deg] - K[i]; sh = (n, 1) if ax == 0 else (1, n)
            return float(deg)*(c - I(np.roll(c.lo, 1, ax), np.roll(c.hi, 1, ax)))/I(h.reshape(sh))
        s.D = {}
        for a in range(4):
            for b in range(4 - a):
                c = I(s.cf)
                for k in range(a): c = diff(c, s.K1, n1, 3 - k, 0)
                for k in range(b): c = diff(c, s.K2, n2, 3 - k, 1)
                s.D[a, b] = c
        # sup of |D^{ab} W| on each knot rectangle, theta derivatives (convex hull property)
        s.sup = {}
        for (a, b), c in s.D.items():
            m = c.mag(); M = np.zeros_like(m)
            for p in range(4 - a):
                for q in range(4 - b): M = np.maximum(M, np.roll(np.roll(m, p, 0), q, 1))
            for k in range(a + b): M = up(M/PI.lo)
            s.sup[a, b] = M
        s.L10 = s._dil(s.sup[1, 0]); s.L01 = s._dil(s.sup[0, 1]); s.hmin = min(np.diff(s.K1).min(), np.diff(s.K2).min())
        s.cache = {}
    @staticmethod
    def _dil(M):
        R = M.copy()
        for p in (-1, 0, 1):
            for q in (-1, 0, 1): R = np.maximum(R, np.roll(np.roll(M, p, 0), q, 1))
        return R
    @staticmethod
    def basis(K, n, u, deg):
        """values of N_{j-deg..j,deg}(u), u in [0,1), intervals; j = knot index"""
        j = np.searchsorted(K[n:2*n], u, side='right') - 1 + n; X = I(u); N = [I(np.ones_like(u))]
        for d in range(1, deg + 1):
            M = [None]*(d + 1)
            for r in range(d):
                a, b = K[j + r + 1 - d], K[j + r + 1]; t = N[r]/I(b - a); L, R = (I(b) - X)*t, (X - a)*t
                M[r] = L if M[r] is None else M[r] + L; M[r + 1] = R
            N = M
        return j - n, N
    def ev(s, u1, u2, ders):
        """theta derivatives of W at points (doubles u=theta/pi in [0,1))"""
        n1, n2 = len(s.kn1), len(s.kn2); U1, i1 = np.unique(u1, return_inverse=True); U2, i2 = np.unique(u2, return_inverse=True)
        B1 = {a: s.basis(s.K1, n1, U1, 3 - a) for a in {d[0] for d in ders}}; B2 = {b: s.basis(s.K2, n2, U2, 3 - b) for b in {d[1] for d in ders}}
        out = {}
        for a, b in ders:
            j1, N1 = B1[a]; j2, N2 = B2[b]; j1 = j1[i1]; j2 = j2[i2]; tot = I(np.zeros(len(u1))); c = s.D[a, b]; dg1, dg2 = 3 - a, 3 - b
            for p in range(dg1 + 1):
                row = I(np.zeros(len(u1))); jj = (j1 - dg1 + p) % n1
                for q in range(dg2 + 1): row = row + N2[q][i2]*c[jj, (j2 - dg2 + q) % n2]
                tot = tot + N1[p][i1]*row
            for k in range(a + b): tot = tot/PI
            out[a, b] = tot
        return j1, j2, out
    def Wbox(s, t1, t2):
        """enclosure of W on small boxes of angles (any lift)"""
        u1, u2 = t1/PI, t2/PI; m1, m2 = u1.mid(), u2.mid(); r1, r2 = up(u1.rad()*PI.hi), up(u2.rad()*PI.hi)
        if max(u1.rad().max(), u2.rad().max()) >= s.hmin: raise ValueError('box too large')
        f1, f2 = np.floor(m1), np.floor(m2); v1, v2 = m1 - f1, m2 - f2      # m - floor(m): rounding error below 2^-52
        j1, j2, o = s.ev(v1, v2, [(0, 0)]); e = 1e-15
        return o[0, 0] + pm(up(up(s.L10[j1, j2]*(r1 + e)) + up(s.L01[j1, j2]*(r2 + e))))
    # slab half widths
    def offr(s, z1): t = clip01((z1 - C.z1a)/C.S); q = s.off; return -lin(q[0], q[1], t), lin(q[2], q[3], t)
    def onr(s, t1): return lin(s.on[0], s.on[1], clip01((C.t1b - t1)/C.T))

def gamma_a(e):
    """enclosure of theta1 on Gamma_a for boxes e (absolute)"""
    lo = np.full(e.lo.shape, A_LO.lo); hi = np.full(e.lo.shape, A_HI.hi); X = I(lo, hi); em = I(e.mid())
    x = X.mid()
    for _ in range(12):      # plain Newton for a good centre
        tr = trig(I(x), em + 2.0*I(x)); x = np.clip(x - S1(tr, C.kp).mid()/S1_t(tr, C.kp).mid(), A_LO.lo, A_HI.hi)
    for _ in range(3):
        f = S1(trig(I(x), e + 2.0*I(x)), C.kp); Y = hull(X, I(x)); D = S1_t(trig(Y, e + 2.0*Y), C.kp); X = X.cap(I(x) - f/D)
    return X
def gamma_b(c):
    """enclosure of z1 on Gamma_b for boxes c (absolute), upper root of the parabola S0(.,c;h')"""
    cm = I(c.mid()); x = np.full(c.lo.shape, 4.1)
    for _ in range(12):
        X_ = I(x); x = x - S0(X_, cm + 2.0*X_, C.hp).mid()/S0_z1(X_, cm + 2.0*X_, C.hp).mid()
    l, h = I(x - 0.05), I(x + 0.05); X = I(l.lo, h.hi)      # the root is isolated by signs (convex parabola, S0(LOFF)<0)
    if not (np.all(S0(l, c + 2.0*l, C.hp).hi < 0) and np.all(S0(h, c + 2.0*h, C.hp).lo > 0)): raise ValueError('gamma_b')
    for _ in range(3):
        X_ = I(x); f = S0(X_, c + 2.0*X_, C.hp); Y = hull(X, X_); D = S0_z1(Y, c + 2.0*Y, C.hp); X = X.cap(X_ - f/D)
    return X

def local_checks():
    """Lemmas L1-L7 of proof.md. returns dict name -> bool"""
    R = {}
    # L1: Gamma_a
    e = C.e0 + boxes(EA[0], EA[1], 1000); strip = [A_LO + (2*RHO)*I(k/40.0, (k + 1)/40.0) for k in range(40)]
    R['L1 dS1/dt1<0 on strip a'] = all(np.all(S1_t(trig(X, e + 2.0*X), C.kp).hi < 0) for X in strip)
    R['L1 signs at strip ends'] = bool(np.all(S1(trig(A_LO, e + 2.0*A_LO), C.kp).lo > 0) and np.all(S1(trig(A_HI, e + 2.0*A_HI), C.kp).hi < 0))
    # L2: S1<0 on P1 beyond the strip
    e2 = C.e0 + boxes(-0.4, 0.4, 400); ok = True; g = np.linspace(0, 1, 801); W_ = LON - A_HI
    for k in range(800):
        X = A_HI + W_*I(g[k], g[k + 1]); ok &= bool(np.all(S1(trig(X, e2 + 2.0*X), C.kp).hi < 0))
    R['L2 S1<0 on P1 away from Gamma_a'] = ok
    # L3: Gamma_b
    c = C.c0 + boxes(CB[0], CB[1], 2000); zt, zb_ = cot(I(LON)), cot(I(BTOP))
    R['L3 leading coefficient'] = bool((C.B + 6.0*C.hp).lo > 0)
    R['L3 S0<0 at LOFF'] = bool(np.all(S0(I(LOFF), c + 2.0*LOFF, C.hp).hi < 0))
    R['L3 Gamma_b inside strip b'] = bool(np.all(S0(zb_, c + 2.0*zb_, C.hp).hi < 0) and np.all(S0(zt, c + 2.0*zt, C.hp).lo > 0) and zb_.lo > LOFF and zb_.lo > 2.5 and zt.hi < 7.5)
    # Gamma_a, fine
    e = C.e0 + boxes(EA[0], EA[1], 40000); X = gamma_a(e); t2 = e + 2.0*X; tr = trig(X, t2); s1, c1, s2, c2 = tr; z1, z2 = c1/s1, c2/s2; cc = z2 - 2.0*z1
    al = -S1_e(tr, C.kp)/S1_t(tr, C.kp); dz1 = -al/s1.sq(); dz2 = -(1.0 + 2.0*al)/s2.sq(); dc = dz2 - 2.0*dz1; dd = z2.sq() - z1.sq()
    R['L4 z2^2>z1^2 on Gamma_a'] = bool(np.all(dd.lo > 0))
    hh = -S0(z1, z2, I(0.0))/(2.0*dd)
    R['L4 hhat parabola convex'] = bool(np.all((C.B + 6.0*hh).lo > 0))
    R['L4 S0(hhat)<0 at LOFF'] = bool(np.all(S0(I(LOFF), cc + 2.0*LOFF, hh).hi < 0) and np.all(z1.hi < LOFF))
    R['L5 dc/de<0 on Gamma_a'] = bool(np.all(dc.hi < 0))
    dsig = S0_z1(z1, z2, C.hp)*dz1 + S0_c(z1, z2, C.hp)*dc
    sig = S0(z1, z2, C.hp); d = e - C.e0; near = (d.lo > -0.21) & (d.hi < 0.21); R['L5 sign S0(h\') = sign(e-e0) on Gamma_a'] = bool(np.all(dsig.lo[near] > 0) and np.all((sig.lo > 0) | (d.lo < 0.2)) and np.all((sig.hi < 0) | (d.hi > -0.2)))
    C.ca = (cc[-1] - C.c0, cc[0] - C.c0); C.Ga = (e, X, t2, cc)
    # Gamma_b, fine
    c = C.c0 + boxes(CB[0], CB[1], 40000); z1 = gamma_b(c); z2 = c + 2.0*z1; t1, t2 = arccot(z1), arccot(z2); tr = trig(t1, t2); s1, c1, s2, c2 = tr
    be = -S0_c(z1, z2, C.hp)/S0_z1(z1, z2, C.hp); dt1 = -be*s1.sq(); dt2 = -(1.0 + 2.0*be)*s2.sq(); de = dt2 - 2.0*dt1; dd = s1.sq() - s2.sq()
    R['L6 sin^2 t1>sin^2 t2 on Gamma_b'] = bool(np.all(dd.lo > 0)); kh = -S1(tr, I(0.0))/(2.0*dd); ee = t2 - 2.0*t1
    R['L6 de/dc<0 on Gamma_b'] = bool(np.all(de.hi < 0))
    dtau = S1_t(tr, C.kp)*dt1 + S1_e(tr, C.kp)*de
    tau = S1(tr, C.kp); d = c - C.c0; near = (d.lo > -1.01) & (d.hi < 1.01); R['L6 sign S1(k\') = sign(c-c0) on Gamma_b'] = bool(np.all(dtau.lo[near] > 0) and np.all((tau.lo > 0) | (d.lo < 1.0)) and np.all((tau.hi < 0) | (d.hi > -1.0)))
    C.eb = (ee[-1] - C.e0, ee[0] - C.e0); C.Gb = (c, z1, t1, t2, ee)
    # L7: S1(khat) increasing in t1 on [LON, Gamma_b]
    n = 40000//400; ok = True; g = np.linspace(0, 1, 101); fl = lambda v: I(np.minimum.reduceat(v.lo, np.arange(0, 40000, n)), np.maximum.reduceat(v.hi, np.arange(0, 40000, n)))
    E_, K_, T_ = fl(ee), fl(kh), fl(t1)
    for k in range(100):
        X = LON + (T_ - LON)*I(g[k], g[k + 1]); ok &= bool(np.all(S1_t(trig(X, E_ + 2.0*X), K_).lo > 0))
    R['L7 S1(khat) increasing on P4'] = ok and bool(np.all(T_.lo > LON))
    return R

def boundary_checks(W, n=60000):
    """V_i < W on every part of the boundary that is not shared, returns dict of (ok, smallest margin)"""
    R = {}
    e, X, t2a, cc = C.Ga; assert np.all(t2a.lo > -(2.0*PI).lo) and np.all(t2a.hi < -PI.hi)      # lift of theta2
    ga = V1k(X, e) - V0h(X + PI, t2a + 2.0*PI)      # hhat - h along Gamma_a
    c, z1b, t1b, t2b, ee = C.Gb; gb = V0h(t1b, t2b, z1b, c + 2.0*z1b) - V1k(t1b, ee)      # khat - k along Gamma_b
    def ext(key, val, lo, hi):      # range of val over the table entries whose key meets [lo,hi]
        k = (key.hi >= lo) & (key.lo <= hi); assert k.any(); return val.lo[k].min(), val.hi[k].max()
    def near(key, lo, hi):      # key is a monotone table. order, first and last+1 index of the entries that can meet [lo,hi]
        o = np.argsort(key.mid()); m = key.mid()[o]; hw = up(key.rad().max()); return o, np.searchsorted(m, dn(lo - hw), 'left'), np.searchsorted(m, up(hi + hw), 'right')
    def ext_loc(key, val, lo, hi):
        o, i0, i1 = near(key, lo, hi); assert np.all(i1 > i0) and np.all(i0 > 0) and np.all(i1 < len(o)); a, b = np.full(len(lo), INF), np.full(len(lo), -INF)
        for r in range(int((i1 - i0).max())): t = o[np.minimum(i0 + r, i1 - 1)]; a = np.minimum(a, val.lo[t]); b = np.maximum(b, val.hi[t])
        return a, b
    def gap_loc(key, val, box, sg):      # the gap grows with the distance from the centre: value at the next table entry beyond the box
        o, i0, i1 = near(key, box.lo, box.hi); t = o[i1] if sg else o[i0 - 1]; assert np.all(key.lo[t] > box.hi) if sg else np.all(key.hi[t] < box.lo); return np.maximum(val.hi[t], 0.0)
    for sg in (0, 1):
        # OFF lateral edge, parameter z1: starts at Gamma_a, ends at Gamma_b
        z1 = boxes(0.0, 7.5, n); c_ = C.c0 + W.offr(z1)[sg]; z2 = c_ + 2.0*z1; t1, t2 = arccot(z1), arccot(z2)
        q = z1.lo <= LOFF; zA, zB = np.full(n, -INF), np.full(n, INF); gap = np.zeros(n); zz = cot(X + PI); iq = np.where(q)[0]; i2 = np.where(z1.hi >= 2.5)[0]
        zA[iq] = ext_loc(cc, zz, c_.lo[iq], c_.hi[iq])[0]; zB[i2] = ext_loc(c, z1b, c_.lo[i2], c_.hi[i2])[1]; gap[iq] = gap_loc(cc, ga, c_[iq], sg)
        k = ~((z1.hi < zA) | (z1.lo > zB)); assert zz.hi.max() < LOFF and z1b.lo.min() > 2.5
        m = (W.Wbox(t1[k], t2[k]) - V0h(t1[k], t2[k], z1[k], z2[k]) - gap[k]).lo; R['OFF lateral %d' % sg] = (bool(m.min() > 0), m.min(), int(k.sum()))
        # ON lateral edge, parameter t1 (lifted): starts at Gamma_b, ends at Gamma_a
        t1 = boxes(-1.9, 0.4, n); E = C.e0 + (2.0*sg - 1.0)*W.onr(t1); t2 = E + 2.0*t1
        q = t1.hi >= LON; tB, tA = np.full(n, INF), np.full(n, -INF); gap = np.zeros(n); iq = np.where(q)[0]; i2 = np.where(t1.lo <= A_HI.hi)[0]
        tB[iq] = ext_loc(ee, t1b, E.lo[iq], E.hi[iq])[1]; tA[i2] = ext_loc(e, X, E.lo[i2], E.hi[i2])[0]; gap[iq] = gap_loc(ee, gb, E[iq], sg)
        k = ~((t1.lo > tB) | (t1.hi < tA))
        m = (W.Wbox(t1[k], t2[k]) - V1k(t1[k], E[k]) - gap[k]).lo; R['ON lateral %d' % sg] = (bool(m.min() > 0), m.min(), int(k.sum()))
    # thresholds: Gamma_a over the ON range / OFF range, Gamma_b over the OFF range / ON range
    ra = float(np.max(W.on)); l, h = W.offr(I(0.0, 0.35)); W.a_on = ext(e, X, C.e0.lo - ra, C.e0.hi + ra)[1]; W.a_off = ext(cc, X, (C.c0 + l).lo.min(), (C.c0 + h).hi.max())[0]
    rb = W.onr(I(LON, BTOP)).hi.max(); l, h = W.offr(I(2.7, 7.2)); W.b_off = ext(c, t1b, (C.c0 + l).lo.min(), (C.c0 + h).hi.max())[1]; W.b_on = ext(ee, t1b, C.e0.lo - rb, C.e0.hi + rb)[0]
    # end curves
    def member(c_, z1, E, t1):
        l, h = W.offr(z1); d = c_ - C.c0; o_in = (d.lo > l.hi) & (d.hi < h.lo); o_out = (d.hi < l.lo) | (d.lo > h.hi)
        r = W.onr(t1); d = E - C.e0; n_in = (d.lo > -r.lo) & (d.hi < r.lo); n_out = (d.hi < -r.hi) | (d.lo > r.hi); return (o_in & n_in) | (o_out & n_out), o_out & n_out
    good, out = member(cc, cot(X + PI), e, X); k = ~good; m = (W.Wbox(X[k], t2a[k]) - V1k(X[k], e[k])).lo
    R['Gamma_a unshared'] = (bool(m.min() > 0) and bool(out[0] and out[-1]), m.min(), int(k.sum()))
    good, out = member(c, z1b, ee, t1b); k = ~good; m = (W.Wbox(t1b[k], t2b[k]) - V0h(t1b[k], t2b[k], z1b[k], c[k] + 2.0*z1b[k])).lo
    R['Gamma_b unshared'] = (bool(m.min() > 0) and bool(out[0] and out[-1]), m.min(), int(k.sum()))
    # L8: transversality of the off flow on Gamma_a and of the on flow on Gamma_b, monotone coordinates in the two overlap zones
    tr = trig(X, t2a); s1, c1, s2, c2 = tr; D = 2.0*(s1.sq() - s2.sq())*S1_e(tr, C.kp) - s1.sq()*S1_t(tr, C.kp); R['L8 off flow crosses Gamma_a'] = (bool(np.all(D.lo > 0)), D.lo.min(), n)
    z2b = c + 2.0*z1b
    D = (2.0*C.B*z1b - C.w - 4.0*C.hp*z1b)*(1.0 + z1b.sq()) + (4.0*C.hp*z2b - 2.0*C.w2)*2.0*(1.0 + z2b.sq()); R['L8 on flow crosses Gamma_b'] = (bool(np.all(D.lo > 0)), D.lo.min(), n)
    zz = cot(I(W.a_off, W.a_on) + PI); l, h = W.offr(zz); y = C.c0 + I(l.lo, h.hi) + 2.0*zz; m = -y.hi - zz.mag()      # -z2 > |z1| in zone a
    R['L8 zone a: |z2|>|z1|'] = (bool(m > 0), float(m), 0)
    Y = boxes(W.b_on, W.b_off, 400); t = C.e0 + I(-rb, rb) + 2.0*Y; m = min(t.lo.min(), (Y - t).lo.min())                 # 0 < theta2 < theta1 in zone b
    R['L8 zone b: 0<t2<t1'] = (bool(m > 0), float(m), 0)
    R['L8 zones inside the strips'] = (bool(W.a_off > A_LO.hi and W.a_on < A_HI.lo and W.b_on > LON and W.b_off < BTOP and zz.lo > 0), 0.0, 0)
    # slabs stay in the parameter ranges of the lemmas
    a, b = W.offr(I(LOFF)), W.offr(C.z1b + 1.0)
    R['slab ranges'] = (bool(W.off[0] <= W.off[1] and W.off[2] <= W.off[3] and W.on[0] <= W.on[1] and C.eb[0].hi < -W.onr(I(LON)).hi and C.eb[1].lo > W.onr(I(LON)).hi and max(W.on) < 0.4 and min(W.off) > 0 and -max(W.off[:2]) > CB[0] and max(W.off[2:]) < CB[1] and C.ca[0].hi < a[0].lo and C.ca[1].lo > a[1].hi), 0.0, 0)
    return R

def oscillation(W):
    """upper bound of sup Vbar - inf Vbar"""
    cmax = W.D[0, 0].hi.max(); cmin = W.D[0, 0].lo.min(); e, X, t2a, cc = C.Ga; c, z1b, t1b, t2b, ee = C.Gb
    ga = (V1k(X, e) - V0h(X + PI, t2a + 2.0*PI)).hi.max(); gb = (V0h(t1b, t2b, z1b, c + 2.0*z1b) - V1k(t1b, ee)).hi.max(); r = float(np.max(W.on))
    v1 = (V1k(I(A_LO.lo, BTOP), C.e0 + I(-r, r))).hi + gb; z = boxes(0.0, 7.5, 3000); v0 = -INF; l, h = W.offr(z)
    for k in range(40):
        y = C.c0 + l + (h - l)*I(k/40.0, (k + 1)/40.0) + 2.0*z; v0 = max(v0, V0h(arccot(z), arccot(y), z, y).hi.max())
    return float(up(max(cmax, v1, up(v0 + ga)) - cmin))
DERS = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
def cells_ok(W, i, j, u1, u2, r1, r2, stats):
    """cells: knot rectangle (i,j), centre (u1,u2), half widths (r1,r2), in units of pi. returns mask"""
    _, _, d = W.ev(u1, u2, DERS); t1, t2 = I(u1)*PI, I(u2)*PI; R1, R2 = up(r1*PI.hi), up(r2*PI.hi)
    s1, c1, s2, c2 = trig(t1, t2); q1, q2 = s1.sq(), s2.sq(); S_1, S_2, C_1, C_2 = 2.0*s1*c1, 2.0*s2*c2, 1.0 - 2.0*q1, 1.0 - 2.0*q2
    w10, w01, w20, w11, w02 = (d[k] for k in DERS[1:]); M = {k: v[i, j] for k, v in W.sup.items()}
    def bound(h, g1, g2, k11, k12, k22):
        a, b = I(R1), I(R2); return (h + I(g1.mag())*a + I(g2.mag())*b + 0.5*(I(k11)*a*a + 2.0*I(k12)*a*b + I(k22)*b*b)).hi
    m = lambda *p: sum((float(c)*I(M[k]) for c, k in p), I(0.0))
    h1 = bound(-w10 - 2.0*w01 - C.B, w20 + 2.0*w11, w11 + 2.0*w02, m((1, (3, 0)), (2, (2, 1))).hi, m((1, (2, 1)), (2, (1, 2))).hi, m((1, (1, 2)), (2, (0, 3))).hi)
    h0 = 0.5*C.w*S_1 + C.w2*S_2 - q1*w10 - 2.0*q2*w01 - C.B
    g1 = C.w*C_1 - S_1*w10 - q1*w20 - 2.0*q2*w11; g2 = 2.0*C.w2*C_2 - q1*w11 - 2.0*S_2*w01 - 2.0*q2*w02
    k11 = (2.0*C.w + m((2, (1, 0)), (2, (2, 0)), (1, (3, 0)), (2, (2, 1)))).hi; k12 = m((3, (1, 1)), (1, (2, 1)), (2, (1, 2))).hi
    k22 = (4.0*C.w2 + m((4, (0, 1)), (4, (0, 2)), (1, (1, 2)), (2, (0, 3)))).hi
    ok = (h1 < 0) & (bound(h0, g1, g2, k11, k12, k22) < 0); stats['sub'] += int(ok.sum()); rest = np.where(~ok)[0]
    if len(rest) == 0: return ok
    # tube test on the remaining cells
    t1c, t2c, a, b = t1[rest], t2[rest], I(R1[rest]), I(R2[rest]); X1, X2 = t1c + pm(a.hi), t2c + pm(b.hi)
    w0, w10, w01, w20, w11, w02 = (d[k][rest] for k in DERS)
    def rng(g, p, q): return g + pm((I(M[p][rest])*a + I(M[q][rest])*b).hi)      # range of a first derivative of W
    W1, W2 = rng(w10, (2, 0), (1, 1)), rng(w01, (1, 1), (0, 2)); res = np.zeros(len(rest), bool)
    inside = (X1.lo > 0.05) & (X1.hi < 3.09) & (X2.lo > 0.02) & (X2.hi < 3.12); z1, z2 = I(np.zeros(len(rest))), I(np.zeros(len(rest)))
    k = np.where(inside)[0]; offin = np.zeros(len(rest), bool); offv = np.zeros(len(rest), bool); offmid = np.zeros(len(rest), bool)
    if len(k):
        x1, x2 = X1[k], X2[k]; z1, z2 = cot(x1), cot(x2); dd = z2 - 2.0*z1 - C.c0; l, h = W.offr(z1); offin[k] = (dd.lo > l.hi) & (dd.hi < h.lo)
        offmid[k] = ((x1 - PI).hi < W.a_off) & (x1.lo > W.b_off)
        D = V0h(t1c[k], t2c[k]) - w0[k]; g1 = C.w*z1 - (C.B - 2.0*C.hp)*(1.0 + z1.sq()) - W1[k]; g2 = C.w2*z2 - C.hp*(1.0 + z2.sq()) - W2[k]
        offv[k] = (D - I(g1.mag())*a[k] - I(g2.mag())*b[k]).lo > 0
    # OFF slab strictly between the strips: strip a is t1-pi in [A_LO, A_HI], strip b is [LON, BTOP]
    res |= offin & offmid & offv
    for p in (0, 1):
        for q in (0, 1, 2):
            y1, y2 = X1 - float(p)*PI, X2 - float(q)*PI; ee = y2 - 2.0*y1 - C.e0; r = W.onr(y1); onin = (ee.hi < r.lo) & (ee.lo > -r.lo)
            if not onin.any(): continue
            yc = t1c - float(p)*PI; ec = t2c - float(q)*PI - 2.0*yc
            D = V1k(yc, ec) - w0; g1 = -C.B - 2.0*C.kp - W1; g2 = C.kp - W2; onv = (D - I(g1.mag())*a - I(g2.mag())*b).lo > 0
            res |= onin & onv & (y1.lo > W.a_on) & (y1.hi < W.b_on)                                         # ON slab between the strips
            both = onin & onv & offin & offv
            if p == 1: res |= both & (y1.lo > A_LO.hi) & (y1.hi < A_HI.lo)                                   # inside strip a
            if p == 0: res |= both & (y1.lo > LON) & (y1.hi < BTOP)                                          # inside strip b
    stats['tube'] += int(res.sum()); ok[rest] = res; return ok
def torus_check(W, depth=7, J=6, maxcells=6000000, verbose=False):
    k1, k2 = np.append(W.kn1, 1.0), np.append(W.kn2, 1.0); n1, n2 = len(W.kn1), len(W.kn2); assert W.kn1[0] == 0 and W.kn2[0] == 0
    # sub-cells of a knot interval: centre and half width are rounded, the half width is enlarged to cover
    def sub(k):
        h = np.diff(k); c = (k[:-1, None] + h[:, None]*(np.arange(J) + 0.5)/J).ravel(); r = np.repeat(h/(2*J), J); return np.repeat(np.arange(len(h)), J), c, up(r + 4e-16)
    i1, c1, r1 = sub(k1); i2, c2, r2 = sub(k2); n = len(c1)*len(c2); a = np.repeat(np.arange(len(c1)), len(c2)); b = np.tile(np.arange(len(c2)), len(c1))
    cur = (i1[a], i2[b], c1[a], c2[b], r1[a], r2[b]); st = dict(sub=0, tube=0, cells=0, levels=0)
    for lev in range(depth + 1):
        bad = []
        for s in range(0, len(cur[0]), 60000):
            ch = tuple(v[s:s + 60000] for v in cur); ok = cells_ok(W, *ch, st); bad.append(tuple(v[~ok] for v in ch)); st['cells'] += len(ok)
        cur = tuple(np.concatenate(v) for v in zip(*bad)); st['levels'] = lev; st['left'] = len(cur[0])
        if verbose: print('  level', lev, st, round(time.time() - T0, 1), flush=True)
        if len(cur[0]) == 0 or lev == depth or 4*len(cur[0]) + st['cells'] > maxcells: break
        i, j, u, v, p, q = cur; hp_, hq = up(p*0.5 + 4e-16), up(q*0.5 + 4e-16)
        cur = tuple(np.concatenate(z) for z in ([i]*4, [j]*4, [u - p*0.5, u - p*0.5, u + p*0.5, u + p*0.5], [v - q*0.5, v + q*0.5, v - q*0.5, v + q*0.5], [hp_]*4, [hq]*4))
    st['bad'] = cur; return len(cur[0]) == 0, st

# ---------------------------------------------------------------- claims
def rank_of_lie_algebra():
    """exact: dimension of the Lie algebra generated by (E12-u E21, 2(E12-u E21)), u = 1 and 1/4, inside sl2 x sl2"""
    F = Fraction
    def gen(u): return [[[F(0), F(j)], [F(-j)*u, F(0)]] for j in (1, 2)]
    def br(a, b):
        out = []
        for x, y in zip(a, b):
            p = lambda s, t: [[sum(s[i][k]*t[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
            P_, Q_ = p(x, y), p(y, x); out.append([[P_[i][j] - Q_[i][j] for j in range(2)] for i in range(2)])
        return out
    def rank(vs):
        M = [[e for m in v for r in m for e in r] for v in vs]; r = 0
        for col in range(8):
            piv = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
            if piv is None: continue
            M[r], M[piv] = M[piv], M[r]
            for i in range(r + 1, len(M)):
                f = M[i][col]/M[r][col]; M[i] = [a - f*b for a, b in zip(M[i], M[r])]
            r += 1
        return r
    L = [gen(F(1)), gen(F(1, 4))]
    for _ in range(4): L = L + [br(a, b) for a in L[:2] for b in L[-6:]]
    return rank(L)
def random_words(n, rng):
    """floating point sanity test, not part of the proof: largest weighted and largest smaller rate over random off/on words"""
    best = [-1, -1]; w, B = float(C.w.lo), float(C.B.lo); S, T = float(C.S.lo), float(C.T.lo)
    for _ in range(n):
        k = rng.integers(1, 7); s, t = rng.uniform(0.02, 7, k), rng.uniform(0.02, 5, k)
        if rng.random() < 0.5: s, t = S*np.exp(0.1*rng.normal(size=k)), T*np.exp(0.1*rng.normal(size=k))
        L = []
        for j in (1, 2):
            M = np.eye(2)
            for a, b in zip(s, t): M = np.array([[np.cos(j*b), np.sin(j*b)], [-np.sin(j*b), np.cos(j*b)]]) @ np.array([[1, j*a], [0, 1]]) @ M
            L.append(np.arccosh(max(1.0, abs(np.trace(M))/2)))
        h = s.sum() + t.sum(); best = [max(best[0], (w*L[0] + (1 - w)*L[1])/h), max(best[1], min(L)/h)]
    return best
def main():
    allok = True
    def claim(k, ok, text):
        nonlocal allok; allok &= bool(ok); print('CLAIM %d: %s  %s' % (k, 'PASS' if ok else 'FAIL', text), flush=True)
    cert = json.load(open(os.path.join(HERE, 'certificate.json')))
    inside = lambda x, a, b: bool(x.a > iv.mpf(a).b and x.b < iv.mpf(b).a); K = KIV
    ok1 = OKG and inside(K['B'], '0.24117773292012', '0.24117773292013') and inside(K['S'], '3.92539280386', '3.92539280387') and inside(K['T'], '1.98241738417', '1.98241738418') and inside(K['w'], '0.94888344274', '0.94888344275') and all(0 in r for r in K['resid'])
    claim(1, ok1, 'stationary cycle exists: 0.24117773292012 < B* < 0.24117773292013, 3.92539280386 < S < 3.92539280387, 1.98241738417 < T < 1.98241738418, 0.94888344274 < w < 0.94888344275')
    R = local_checks()
    for k, v in R.items(): print('   ', 'ok  ' if v else 'FAIL', k)
    W = Cert(cert); Q = boundary_checks(W)
    for k, v in Q.items():
        if k.startswith('L8'): print('   ', 'ok  ' if v[0] else 'FAIL', k)
    claim(2, all(R.values()) and all(v[0] for k, v in Q.items() if k.startswith('L8')), 'local potential along the candidate cycle: all inequalities of Lemmas 4 to 7 hold (interval arithmetic)')
    for k, v in Q.items():
        if not k.startswith('L8'): print('   ', 'ok  ' if v[0] else 'FAIL', k, '' if k == 'slab ranges' else 'lower bound of W-V: %.2e on %d boxes' % (np.floor(v[1]*1e7)/1e7, v[2]))
    claim(3, all(v[0] for k, v in Q.items() if not k.startswith('L8')), 'the spline W lies strictly above the local potential on the unshared boundary of the tube (Lemma 8)')
    ok, st = torus_check(W, depth=6); osc = oscillation(W)
    print('    cells examined %d, W is a strict subsolution on %d, tube cells %d, uncovered %d, levels %d' % (st['cells'], st['sub'], st['tube'], st['left'], st['levels']))
    claim(4, ok and osc < 0.585, 'every cell of the torus is covered (Lemma 9) and sup Vbar - inf Vbar < 0.585. With claims 1 to 3 and the written proof: log R <= B T + 0.585 for every admissible control')
    d = rank_of_lie_algebra(); claim(5, d == 6, 'the two generators u=1, u=1/4 span the full six dimensional Lie algebra (exact arithmetic, rank %d). With the written proof: T(R) <= (log R)/B + constant' % d)
    # negative controls: each of these wrong inputs must be rejected
    neg = {}; keep = C.B
    C.B = keep - 0.0002; neg['B lowered by 0.0002'] = not torus_check(W, depth=4)[0]; C.B = keep
    def shifted(f): c2 = dict(cert); a = np.array(cert['coef'], dtype=np.int64); c2['coef'] = f(a).tolist(); return Cert(c2)
    unit = 2**cert['coef_bits']; W2 = shifted(lambda a: a + unit//500); boundary_checks(W2); neg['W raised by 0.002'] = not torus_check(W2, depth=4)[0]
    neg['W lowered by 0.002'] = not all(v[0] for v in boundary_checks(shifted(lambda a: a - unit//500)).values())
    def one(a): a = a.copy(); a[len(a)//2 + 7] += unit//50; return a
    W2 = shifted(one); boundary_checks(W2); neg['one coefficient changed by 0.02'] = not torus_check(W2, depth=4)[0]
    for k, v in neg.items(): print('   ', 'rejected' if v else 'NOT REJECTED', k)
    claim(6, all(neg.values()), 'negative controls: four wrong inputs are rejected')
    b = random_words(20000, np.random.default_rng(5)); print('    sanity test in floating point (no proof): 20000 random words, largest weighted rate %.9f, largest smaller rate %.9f' % tuple(b)); allok &= max(b) <= 0.24117773293
    print('time %.0f s' % (time.time() - T0)); print('ALL PASS' if allok else 'SOME CHECK FAILED'); return 0 if allok else 1
if __name__ == '__main__': sys.exit(main())
