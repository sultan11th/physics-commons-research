#!/usr/bin/env python3
"""Checker for: m(a) = M(a) for every 4/5 < c < 1 (c = -cos a).   Run: python3 -I verify.py
Notation follows proof.md.  Needs numpy, sympy, mpmath.  One core, well under a minute."""
import sys, time
from math import factorial
import numpy as np, mpmath as mp, sympy as sp

RHO, GAM, Y0 = 1.0, 4.0, 2.5          # exact binary numbers
T0 = time.time()

# ---------------------------------------------------------------- interval arithmetic (vectors)
def dn(x): return np.nextafter(x, -np.inf)
def up(x): return np.nextafter(x, np.inf)
def w(o): return o if isinstance(o, I) else I(o)
class I:
    """interval vectors [l,h], every operation is rounded outward by one ulp"""
    __slots__ = ('l', 'h')
    def __init__(s, l, h=None):
        s.l = np.asarray(l, float); s.h = s.l if h is None else np.asarray(h, float)
    def __neg__(s): return I(-s.h, -s.l)
    def __add__(s, o): o = w(o); return I(dn(s.l + o.l), up(s.h + o.h))
    __radd__ = __add__
    def __sub__(s, o): o = w(o); return I(dn(s.l - o.h), up(s.h - o.l))
    def __rsub__(s, o): return w(o) - s
    def __mul__(s, o):
        o = w(o); a = s.l*o.l; b = s.l*o.h; c = s.h*o.l; d = s.h*o.h
        return I(dn(np.minimum(np.minimum(a, b), np.minimum(c, d))), up(np.maximum(np.maximum(a, b), np.maximum(c, d))))
    __rmul__ = __mul__
    def inv(s):
        if not np.all(s.l > 0): raise ZeroDivisionError('interval not positive')
        return I(dn(1/s.h), up(1/s.l))
    def __truediv__(s, o): return s*w(o).inv()
    def __rtruediv__(s, o): return w(o)*s.inv()
    def sqrt(s): return I(np.maximum(dn(np.sqrt(np.maximum(s.l, 0))), 0), up(np.sqrt(np.maximum(s.h, 0))))
    def pos(s): return I(np.maximum(s.l, 0), np.maximum(s.h, 0))
def sq(x):
    if not isinstance(x, I): return x*x
    a = np.abs(x.l); b = np.abs(x.h); mn = np.where((x.l <= 0) & (x.h >= 0), 0, np.minimum(a, b)); mx = np.maximum(a, b)
    return I(np.maximum(dn(mn*mn), 0), up(mx*mx))
PI = I(3.141592653589793, 3.1415926535897936)     # consecutive doubles around pi
def series(x, k0, n=14):
    """Taylor polynomial of sin (k0=1) or cos (k0=0) at points |x| <= 3.3 plus the remainder bound
    3.3^(2n+2+k0)/(2n+2+k0)! < 3.3^30/30! < 1.4e-17 < 1e-16"""
    if np.any(np.abs(x) > 3.3): raise ValueError('range')
    X = I(x); z = sq(X); r = I(np.zeros_like(x))
    for j in range(n, -1, -1):
        q = float(factorial(k0 + 2*j)); f = I(dn(q), up(q)).inv()
        r = r*z + (f if j % 2 == 0 else -f)
    if k0: r = r*X
    return I(dn(r.l - 1e-16), up(r.h + 1e-16))
def nonneg(x):
    if np.any(x.l < 0): raise ValueError('cosI and sinI need a nonnegative lower end')
def cosI(x):      # 0 <= x <= 3.3 (checked): decreasing on [0,pi], minimum -1 at pi
    nonneg(x)
    a = series(x.l, 0); b = series(x.h, 0)
    return I(np.maximum(np.where(x.h >= PI.l, -1.0, np.minimum(a.l, b.l)), -1), np.minimum(np.maximum(a.h, b.h), 1))
def sinI(x):      # 0 <= x <= 3.3 (checked): rises to 1 at pi/2, then falls
    nonneg(x)
    a = series(x.l, 1); b = series(x.h, 1); inside = (x.l <= PI.h/2) & (x.h >= PI.l/2)
    return I(np.maximum(np.minimum(a.l, b.l), -1), np.where(inside, 1.0, np.minimum(np.maximum(a.h, b.h), 1)))

# ---------------------------------------------------------------- the quadratic forms of proof.md, Section 7
def params(t, c, a, third):           # M-2 and lambda-2
    return sq(t)*(1 - 2*third*t/(a + t)), 2*a*t/c + 2*third*(sq(t)*t)/(c*(a + t))
def form_P(b, th, C, S, u, ep, E):    # K1 >= xi^2+eta^2+2 bx xi+2 by eta+k   (th1 <= 1.8, no rho term)
    return 1, 1, S - b*C, b*S - u, 2*u + 2*th*S - ep + C*E
def form_A(steep, tau, v):            # A_low - L2 - [gam*(Y0-Y)] + tau*K_low
    T1, TH, b, C, S, u, s1, c1, ep, E, z, m, d1, dd, k0, st, third = v
    g = GAM if steep else 0.0
    return (T1 - RHO - 2*TH + tau, T1 - 2*TH + tau,
            (tau - 2*TH)*S - T1*z - RHO*m + 0.5*g*s1 + tau*(C*RHO - b*C),
            (2*TH - tau)*u + 0.5*g*c1 + tau*(b*S),
            d1 - RHO*sq(m) - 4*TH*u - 2*dd - g*k0 + tau*(2*u + 2*TH*S - ep + C*E + C*(RHO*RHO)))
def form_B(steep, right, p, v):       # L2 + [gam*(Y0-Y)] - A_up + tau*(Sm + [gam sin th]) -/+ sig*(Y0-Y) - om*(xi-m)
    T1, TH, b, C, S, u, s1, c1, ep, E, z, m, d1, dd, k0, st, third = v
    tau, sig, q, om = p; g = GAM - sig if steep else sig
    bx = 2*TH*S + T1*z + tau*(S - TH*C) - 0.5*g*s1
    k = 4*TH*u + 2*dd - 2*third*(sq(z)*z) - d1 + tau*(2*u - 2*TH*S - ep + (GAM*st if steep else 0.0)) + g*k0
    if right: bx = bx + RHO*m - 0.5*om; k = k - RHO*sq(m) + om*m
    else: bx = bx - RHO*q; k = k - RHO*(2*q*m + q*q)
    return (2*TH - T1 + (tau - (RHO if right else 0.0)), 2*TH - T1 + tau, bx,
            (-2*TH - tau)*u + tau*(TH*S) - 0.5*g*c1, k)

MULT_A = [0.9, 1.45, 1.8, 2.2, 2.6, 3.0, 3.6, 4.5, 5.6]                                # tau
MULT_B = {('flat', 'left'):  [(1.5, 5., .5, 0.), (3.5, 13., 1.5, 0.)],                 # (tau, sig, q, omega)
          ('flat', 'right'): [(3.5, 14., 0., 0.), (2.5, 2., 0., 10.), (1.5, 4., 0., 0.)],
          ('steep', 'left'): [(1.25, 0., 0., 0.), (3.75, 0., 0., 0.)],
          ('steep', 'right'): [(1.25, 0., 0., 0.), (3.75, 0., 0., 0.)]}

def cell_ok(kind, B):
    """True for cells (delta, th1, th) that lie outside the domain or on which the strict inequality is certified"""
    d, T1, TH = I(B[0], B[1]), I(B[2], B[3]), I(B[4], B[5]); third = 1/I(3.0)
    s, c = sinI(d), cosI(d); a = PI - d; M2, l2 = params(s/c, c, a, third)
    b = T1 - TH; ok = (T1.l > a.h) | (b.h < 0)
    if kind[0] in 'PA': ok = ok | (b.h < PI.l/2)
    b = b.pos(); C, S = cosI(b), sinI(b); u = 1 - C
    s1, c1, st, ct = sinI(T1), cosI(T1), sinI(TH), cosI(TH)
    E = (M2 - l2*c1).pos(); ep = M2 - l2*ct
    if kind == 'P': forms = [form_P(b, TH, C, S, u, ep, E)]
    else:
        z = E/(T1 + (sq(T1) + E).sqrt()); m = (RHO*RHO + sq(z))/(2*RHO)
        v = (T1, TH, b, C, S, u, s1, c1, ep, E, z, m, l2*s1 - M2*T1, l2*st - M2*TH, Y0 - 2*ct + c1, st, third)
        if kind[0] == 'A': forms = [form_A(kind[1] == 'steep', tau, v) for tau in MULT_A]
        else:
            rad = sq(TH) + ep                                   # Sm >= -rad
            ok = ok | (rad.h < 0)
            if kind[1] == 'steep': ok = ok | ((GAM*st - rad).l > 0)
            else: ok = ok | ((TH*st + rad.pos().sqrt() + ct).h < Y0)
            forms = [form_B(kind[1] == 'steep', kind[2] == 'right', p, v) for p in MULT_B[kind[1:]]]
    for ax, ay, bx, by, k in forms:
        ax, ay = w(ax), w(ay); good = (ax.l > 0) & (ay.l > 0)
        ax = I(np.where(good, ax.l, 1.), np.where(good, ax.h, 2.)); ay = I(np.where(good, ay.l, 1.), np.where(good, ay.h, 2.))
        ok = ok | (good & ((k - sq(bx)/ax - sq(by)/ay).l > 0))
    return ok

def cover(kind, lo, hi, n0, maxcells=400000):
    """bisection of the closed box, returns (certified?, number of cells tested)"""
    g = [np.linspace(l, h, n + 1) for l, h, n in zip(lo, hi, n0)]
    ix = [q.ravel() for q in np.meshgrid(*[np.arange(n) for n in n0], indexing='ij')]
    B = np.array([g[j][ix[j] + e] for j in range(3) for e in (0, 1)]); tot = 0
    while B.shape[1]:
        tot += B.shape[1]
        if tot > maxcells: return False, tot
        B = B[:, ~cell_ok(kind, B)]
        if B.shape[1] == 0: break
        j = np.array([B[1] - B[0], B[3] - B[2], B[5] - B[4]]).argmax(0); r = np.arange(B.shape[1])
        L, R = B.copy(), B.copy(); mid = 0.5*(B[2*j, r] + B[2*j + 1, r]); L[2*j + 1, r] = mid; R[2*j, r] = mid
        B = np.concatenate([L, R], 1)
    return True, tot
DEL = 0.6436      # > arccos(4/5) = 0.643501...

# ---------------------------------------------------------------- independent pointwise definitions (generic arithmetic)
class Raw:
    """A, L2, K1, Sm, G straight from the definitions, in the real frame, number type of the module fn (numpy or mpmath)"""
    def __init__(s, fn, delta, th1, gam=GAM):
        s.f = fn; s.gam = gam; sn, c = fn.sin(delta), fn.cos(delta); t = sn/c; s.t = t; s.c = c; s.a = fn.pi - delta
        a = s.a; s.M = 2 + t*t*(a + t/3)/(a + t); s.lam = 2 + 2*a*t/c + 2*t**3/(3*c*(a + t)); s.th1 = th1
        s.E = max(s.eps(th1), 0*t); s.z = -th1 + fn.sqrt(th1*th1 + s.E); s.rho = RHO if th1 >= 1.8 else None
        s.m = (s.rho**2 + s.z**2)/(2*s.rho) if s.rho else None
    def eps(s, x): return (s.M - 2) - (s.lam - 2)*s.f.cos(x)
    def d(s, x): return (s.lam - 2)*s.f.sin(x) - (s.M - 2)*x
    def dX(s, x):
        x = abs(x)
        return (x*x if x <= s.z else s.z**2 if s.rho is None else max(s.z**2, 2*s.rho*x - s.rho**2)) - s.E
    def X(s, x):
        b = abs(x); v = b**3/3 if b <= s.z else s.z**3/3 + s.z**2*(b - s.z)
        if s.rho and b > s.m: v += s.rho*(b - s.m)**2
        return (v - s.E*b)*(1 if x >= 0 else -1)
    def e(s, x, y, th):              # e = r - rhat(th), rhat = i(e^{i th}-e^{i th1})
        f = s.f; return x + f.sin(th) - f.sin(s.th1), y - f.cos(th) + f.cos(s.th1)
    def xi(s, ex, ey): return ex*s.f.cos(s.th1) + ey*s.f.sin(s.th1)
    def A(s, ex, ey): return s.th1*(ex*ex + ey*ey) + s.X(s.xi(ex, ey)) + s.d(s.th1)
    def L2(s, x, y, th): return 2*th*(x*x + y*y) + 2*s.d(th)
    def S(s, x, y, th): return x*x + y*y + 2*th*(x*s.f.cos(th) + y*s.f.sin(th)) - s.eps(th)
    def K1(s, x, y, th):
        ex, ey = s.e(x, y, th); f = s.f
        return s.S(x, y, th) - 2*s.th1*(ex*f.cos(th) + ey*f.sin(th)) - s.dX(s.xi(ex, ey))*f.cos(s.th1 - th)
    def G(s, y, th): return s.gam*max(Y0 - y - s.f.cos(th), 0)
    def Smg(s, x, y, th): return s.S(-x, -y, th) + (s.gam*s.f.sin(th) if y + s.f.cos(th) < Y0 else 0)

# ---------------------------------------------------------------- claims
res = {}
def report(n, ok, text): res[n] = bool(ok); print('CLAIM %d: %s  %s' % (n, 'PASS' if ok else 'FAIL', text), flush=True)

def claim1():
    """symbolic identities used in proof.md"""
    x, y, th, thp, th1, M, lam, a, t, c, gp, dXs, b = sp.symbols('x y theta thetap theta1 M lambda a t c gp dX beta', real=True)
    zero = lambda q: sp.simplify(sp.expand(sp.expand_trig(sp.expand(q)))) == 0
    cs, sn = sp.cos(th), sp.sin(th); eps = (M - 2) - (lam - 2)*cs; dth = lambda q: (lam - 2)*sp.sin(q) - (M - 2)*q
    bx = cs - 1 + th*sn; by = sn - th*cs                                   # e^{i th}-1-i th e^{i th}
    along = lambda F: sp.diff(F, x)*cs + sp.diff(F, y)*sn + sp.diff(F, th)*thp
    S = x*x + y*y + 2*th*(x*cs + y*sn) - eps; Sm = x*x + y*y - 2*th*(x*cs + y*sn) - eps
    D = th*(x*x + y*y) + 2*(bx*x + by*y) + dth(th); L = x*x + y*y - M + lam*cs
    out = [zero(L + along(D) - (1 + thp)*S)]
    ex = x + sn - sp.sin(th1); ey = y - cs + sp.cos(th1)
    out += [zero(along(ex) - (1 + thp)*cs), zero(along(ey) - (1 + thp)*sn)]
    L2 = 2*th*(x*x + y*y) + 2*dth(th)
    out.append(zero((1 + thp)*S - along(L2) - (1 - thp)*Sm))
    out.append(zero(along(y + cs) - sn*(1 - thp)))
    M_ = 2 + t**2*(a + t/3)/(a + t); l_ = 2 + 2*a*t/c + 2*t**3/(3*c*(a + t))
    out.append(sp.simplify((M_ - 2) + c*(l_ - 2) - t**2 - 2*a*t) == 0)     # zeta(a) = t
    m0 = (l_ - 2)*c*t - (M_ - 2)*a + t**3/3 + a*t**2 - (t**2 + 2*a*t)*t    # s = c t
    out.append(sp.simplify(m0) == 0)
    p, q, u = sp.sin(b) - b*sp.cos(b), b*sp.sin(b) - (1 - sp.cos(b)), 1 - sp.cos(b)
    xi, eta = sp.symbols('xi eta', real=True); E1 = (M - 2) - (lam - 2)*sp.cos(th1); T = th1 - b
    rx, ry = xi + sp.sin(b), eta - u; Sg = rx**2 + ry**2 + 2*T*(rx*sp.cos(b) - ry*sp.sin(b)) - ((M - 2) - (lam - 2)*sp.cos(T))
    K = Sg - 2*th1*(xi*sp.cos(b) - eta*sp.sin(b)) - (xi**2 - E1)*sp.cos(b)
    out.append(zero(K - (u*xi**2 + eta**2 + 2*p*xi + 2*q*eta + (4 - M)*u + 2*T*sp.sin(b) + (lam - 2)*sp.sin(th1)*sp.sin(b))))
    return out

def interval_selftest(rng):
    mp.mp.dps = 50; bad = 0
    for lo, hi in [(0, 3.3), (0, 1e-6), (1.5707, 1.5709), (3.1415, 3.1417)]:
        x = rng.uniform(lo, hi, 300); x[0] = lo; h = np.minimum(x + rng.uniform(0, .05, 300)*rng.integers(0, 2, 300), 3.3)
        X = I(x, h); cI, sI = cosI(X), sinI(X)
        for i in range(300):
            y = mp.mpf(float(x[i])) + (mp.mpf(float(h[i])) - mp.mpf(float(x[i])))*mp.rand()
            bad += not (mp.mpf(float(cI.l[i])) <= mp.cos(y) <= mp.mpf(float(cI.h[i]))) + 0
            bad += not (mp.mpf(float(sI.l[i])) <= mp.sin(y) <= mp.mpf(float(sI.h[i]))) + 0
    bad += not (mp.mpf(float(PI.l)) < mp.pi < mp.mpf(float(PI.h)))
    for fn in (cosI, sinI):                          # a negative lower end must be refused
        try: fn(I(np.array([-1e-3]), np.array([1e-3]))); bad += 1
        except ValueError: pass
    bad += not (mp.mpf('3.3')**30/mp.factorial(30) < mp.mpf('1e-16')) or not (mp.acos(mp.mpf(4)/5) < DEL)
    return bad

def forms_selftest(rng, n=250):
    """the quadratic forms equal the combinations of the raw definitions (50 digits), and the X bounds hold"""
    mp.mp.dps = 50; bad = 0; R = lambda l, h: mp.mpf(float(rng.uniform(l, h)))
    for _ in range(n):
        de = R(0, .6435); th1 = R(1.8, float(mp.pi - de)); b = R(0, float(th1)); TH = th1 - b; q = Raw(mp, de, th1)
        xi, eta = R(-5, 5), R(-5, 5); v = mp.expj(th1)*mp.mpc(xi, eta); ex, ey = v.real, v.imag
        x = ex - mp.sin(TH) + mp.sin(th1); y = ey + mp.cos(TH) - mp.cos(th1); C, S = mp.cos(b), mp.sin(b)
        V = (th1, TH, b, C, S, 1 - C, mp.sin(th1), mp.cos(th1), q.eps(TH), q.E, q.z, q.m, q.d(th1), q.d(TH),
             Y0 - 2*mp.cos(TH) + mp.cos(th1), mp.sin(TH), mp.mpf(1)/3)
        ev = lambda F: F[0]*xi**2 + F[1]*eta**2 + 2*F[2]*xi + 2*F[3]*eta + F[4]
        base = th1*(xi**2 + eta**2) + q.d(th1); lin = -2*th1*q.z*xi; D = Y0 - y - mp.cos(TH); Xx = q.X(xi)
        Klow = q.S(x, y, TH) - 2*th1*(ex*mp.cos(TH) + ey*mp.sin(TH)) + C*(q.E + 2*RHO*xi + RHO**2)
        Alow = base + lin - RHO*(xi + q.m)**2; L2 = q.L2(x, y, TH); Sm = q.S(-x, -y, TH); tiny = mp.mpf(10)**-40
        bad += Alow > base + Xx + tiny
        if C <= 0: bad += Klow > q.K1(x, y, TH) + tiny
        for steep in (0, 1):
            tau = R(0, 5); bad += abs(ev(form_A(steep, tau, V)) - (Alow - L2 - steep*GAM*D + tau*Klow)) > tiny
            for right in (0, 1):
                p = [R(0, 5) for _ in range(4)]; tau, sig, qq, om = p
                Aup = base + lin + 2*q.z**3/3 + (RHO*(xi - q.m)**2 if right else RHO*(2*qq*xi + 2*qq*q.m + qq**2))
                if (xi >= q.m) == bool(right): bad += Aup < base + Xx - tiny
                rhs = L2 - Aup + tau*(Sm + steep*GAM*mp.sin(TH)) + (steep*(GAM - sig) + (1 - steep)*sig)*D - right*om*(xi - q.m)
                bad += abs(ev(form_B(steep, right, p, V)) - rhs) > tiny
        th1 = R(1.58, 1.79); b = R(float(mp.pi/2), float(th1)); TH = th1 - b; q = Raw(mp, de, th1); C, S = mp.cos(b), mp.sin(b)
        v = mp.expj(th1)*mp.mpc(xi, eta); x = v.real - mp.sin(TH) + mp.sin(th1); y = v.imag + mp.cos(TH) - mp.cos(th1)
        k1 = ev(form_P(b, TH, C, S, 1 - C, q.eps(TH), q.E)); bad += k1 > q.K1(x, y, TH) + tiny
    return bad

def pointwise(rng, n, gam=GAM):
    """floating-point sampling of the two pointwise conditions, returns the number of violations"""
    bad = 0; mn = 9e9
    for _ in range(n):
        de = rng.choice([0., rng.uniform(0, .05), rng.uniform(0, .6435)]); th1 = rng.uniform(.05, np.pi - de); q = Raw(np, de, th1, gam)
        th = th1*rng.random(); k = rng.choice([1., 2.5, 5.]); x, y = rng.uniform(-k, k, 2); A = q.A(*q.e(x, y, th)); mn = min(mn, A)
        L = q.L2(x, y, th) + q.G(y, th) if th1 >= 1.8 else np.inf
        if A <= L: bad += q.K1(x, y, th) < -1e-9
        if L <= A: bad += q.Smg(x, y, th) < -1e-9
    return bad + (mn < -1e-9)

def words(rng, n, lift=0.0, eight=False):
    """random excursions 0 -> ... -> 0 built from unit-rate turns and holds.  Returns min of I at the best translation"""
    gx, gw = np.polynomial.legendre.leggauss(24); best = 9e9
    for _ in range(n):
        de = rng.choice([1e-3, .05, rng.uniform(0, .6435)]); q = Raw(np, de, 2.0); a = q.a; k = int(rng.integers(1, 6))
        if eight: H = [0, a, 0]; h = [0, 2*q.t, 0]
        else:
            H = [0] + [a*min(1, 1.3*rng.random()) for _ in range(k)] + [0]; h = [0] + list(rng.exponential(.3, k)*rng.integers(0, 2, k)) + [0]
        p = 0j; T = 0; m1 = 0j; m2 = 0; mc = 0
        for i in range(len(H)):
            v = np.exp(1j*H[i]); l = h[i]; pts = p + v*l*(gx + 1)/2; W = gw*l/2
            m1 += (W*pts).sum(); m2 += (W*abs(pts)**2).sum(); mc += l*v.real; T += l; p += l*v
            if i + 1 < len(H):
                g = 1 if H[i+1] > H[i] else -1; l = abs(H[i+1] - H[i]); ph = H[i] + g*l*(gx + 1)/2; W = gw*l/2
                pts = p - 1j*g*(np.exp(1j*ph) - v); m1 += (W*pts).sum(); m2 += (W*abs(pts)**2).sum()
                mc += (W*np.cos(ph)).sum(); T += l; p += -1j*g*(np.exp(1j*H[i+1]) - v)
        best = min(best, m2 - abs(m1)**2/T - (q.M + lift)*T + q.lam*mc)
    return best

def eight_exact(cv):
    """the feasible eight at 40+ digits: closure defect and |cost - M|, by quadrature of the definition"""
    mp.mp.dps = 50; c = mp.mpf(cv); a = mp.acos(-c); s = mp.sin(a); t = s/c; M = 2 + t**2*(a + t/3)/(a + t)
    up_ = lambda th: mp.mpc(mp.sin(th), -1/c - mp.cos(th)); v = mp.expj(a); r0 = up_(a); r1 = r0 + 2*t*v
    defect = abs(r1 + up_(a)) + abs(-up_(-a) + 2*t*mp.expj(-a) - up_(-a))
    cost = 2*mp.quad(lambda th: abs(up_(th))**2, [-a, 0, a]) + 2*mp.quad(lambda u: abs(r0 + u*v)**2, [0, 2*t])
    return defect, abs(cost/(4*(a + t)) - M)

def main():
    rng = np.random.default_rng(20261229); mp.mp.dps = 50
    ids = claim1()
    report(1, all(ids), 'exact identities of the reduction (symbolic): %d of %d hold' % (sum(ids), len(ids)))
    b1 = interval_selftest(rng); b2 = forms_selftest(rng)
    print('  self-test: %d interval failures against 50-digit values, %d mismatches of the quadratic forms' % (b1, b2)); base = b1 == 0 and b2 == 0
    mult = min(MULT_A) >= 0 and all(min(p) >= 0 for L in MULT_B.values() for p in L)
    ok, n = cover('P', (0, 1.57, 0), (DEL, 1.8, .2293), (4, 2, 2))
    report(2, ok and base, 'K1 > 0 for th1 <= 1.8 and th1-th >= pi/2, all positions (interval cover, %d cells)' % n)
    r = [cover(('A', g), (0, 1.8, 0), (DEL, 3.1416, 1.5709), (8, 16, 16)) for g in ('flat', 'steep')]
    report(3, all(q[0] for q in r) and base and mult, 'K1 <= 0 implies A > L2+G for th1 >= 1.8 and th1-th >= pi/2 (interval cover, cells %s)' % [q[1] for q in r])
    r = [cover(('B', g, h), (0, 1.8, lo), (DEL, 3.1416, 3.1416), (8, 16, 24)) for g, lo in (('flat', 1.0), ('steep', 1.4)) for h in ('left', 'right')]
    report(4, all(q[0] for q in r) and base and mult, 'Sm+g <= 0 implies A < L2+G for th1 >= 1.8, with th >= 1 if Y >= Y0 and th >= 1.4 if Y < Y0 (interval cover, cells %s)' % [q[1] for q in r])
    # independent tests
    nb = pointwise(rng, 60000); mi = words(rng, 4000); e8 = [eight_exact(c) for c in ('0.8001', '0.9', '0.99', '0.9999')]
    top = words(rng, 20, eight=True); eq = max(max(q) for q in e8) < mp.mpf(10)**-40
    report(5, nb == 0 and mi > -1e-9 and eq and abs(top) < 1e-9,
           'tests from the definitions: %d violations in 60000 points, min I over 4000 random excursions %.2e >= -1e-9, the eight closes and costs M to 40 digits' % (nb, mi))
    # negative controls: each wrong input must be rejected
    nc1 = pointwise(np.random.default_rng(1), 60000, gam=0.0) > 0
    nc2 = words(np.random.default_rng(2), 20, lift=0.001, eight=True) < 0
    global Y0; keep = Y0; Y0 = 3.5; nc3 = not cover(('A', 'steep'), (0, 1.8, 0), (DEL, 3.1416, 1.5709), (8, 16, 16), 60000)[0]; Y0 = keep
    print('  negative controls rejected: G removed (violations found) %s, M raised by 0.001 (I < 0) %s, Y0 = 3.5 (cover not completed) %s' % (nc1, nc2, nc3))
    report(6, all(res.values()) and nc1 and nc2 and nc3,
           'inputs of the theorem m(a) = M(a) for 4/5 < c < 1: claims 1 to 5 pass and the wrong inputs are rejected. The deduction itself and the uniqueness rest on the written proof in proof.md')
    print('time %.1f s' % (time.time() - T0)); sys.exit(0 if all(res.values()) else 1)
if __name__ == '__main__': main()
